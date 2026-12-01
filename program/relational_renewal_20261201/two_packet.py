"""Closed two-packet extension of a single written bond."""

from math import pi

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
from scipy.sparse import coo_matrix, diags, eye, kron

from organization import EMPTY, RATE, WRITTEN, PairRegisters, catalog, generator
from replay import basis, evolve


LEAD = 128
BANK_END = LEAD + 16
MODES = BANK_END + 128
DETUNING = 8
AUDIT = 1 / 16
BARE_ENERGY = 4
END = 68
READOUTS = (0, 8, 28, 60, 68)


def packet_positions():
    rear, front = np.triu_indices(MODES, k=1)
    rear_bank = (rear >= LEAD) & (rear < BANK_END)
    front_bank = (front >= LEAD) & (front < BANK_END)
    allowed = ~(rear_bank & front_bank)
    return rear[allowed], front[allowed]


def packet_hops(rear, front):
    size = rear.size
    source = np.arange(size)
    index = np.full((MODES, MODES), -1, dtype=int)
    index[rear, front] = source
    rows = [[] for _ in range(3)]
    columns = [[] for _ in range(3)]
    for is_rear in (False, True):
        starts = rear if is_rear else front
        at_boundary = starts == MODES - 1
        ends = np.minimum(starts + 1, MODES - 1)
        destinations = index[ends, front] if is_rear else index[rear, ends]
        valid = (~at_boundary) & (destinations >= 0)
        if is_rear:
            valid &= ends < front
        else:
            valid &= ends > rear
        input_gate = starts == LEAD - 1
        reserve_gate = (starts == 64) & is_rear
        for which, selected in enumerate((~(input_gate | reserve_gate), input_gate, reserve_gate)):
            selected = selected & valid
            rows[which].extend(destinations[selected])
            columns[which].extend(source[selected])
    hops = []
    for row, column in zip(rows, columns):
        hopping = coo_matrix((-np.ones(2 * len(row)), (row + column, column + row)),
                             shape=(size, size)).tocsr()
        assert (hopping != hopping.T).nnz == 0
        hops.append(hopping)
    return hops


def wave(x, center, sigma):
    return np.exp(-(x - center)**2 / (4 * sigma**2) + 1j * x * pi / 2) * (abs(x - center) <= 3 * sigma)


def support_masks(rear, front):
    rear_bank = (LEAD <= rear) & (rear < BANK_END)
    front_bank = (LEAD <= front) & (front < BANK_END)
    front_spent, rear_spent = front >= BANK_END, rear >= BANK_END
    drained = front_spent & (rear < LEAD)
    assert not np.any(rear_bank & front_bank)
    return {"rear_bank": rear_bank, "front_bank": front_bank, "front_spent": front_spent,
            "rear_spent": rear_spent, "drained": drained,
            "bank": rear_bank | front_bank, "second_loading": rear_bank & front_spent}


def observe(amplitudes, states, masks, h, parts):
    record = [state[0] == WRITTEN for state in states]
    ledger = {}
    arrival = []
    for time, vector in enumerate(amplitudes):
        probabilities = (abs(vector)**2).reshape(len(states), 2, -1)
        written = probabilities[record].sum(axis=0)
        p = probabilities.sum(axis=(0, 1))
        first = written[:, masks["front_bank"]].sum()
        unprotected = probabilities[np.logical_not(record)][:, :, masks["drained"]].sum()
        second = written[:, masks["second_loading"]].sum()
        witnessed = written[1, masks["second_loading"]].sum()
        arrival.append([written.sum(), p[masks["bank"]].sum(), first, unprotected, second, witnessed])
        if time in READOUTS:
            assert_allclose(probabilities.sum(), 1, atol=5e-12, rtol=0)
            stored = BARE_ENERGY * p[masks["bank"]].sum()
            spent = BARE_ENERGY * (p[masks["front_spent"]].sum() + p[masks["rear_spent"]].sum())
            feed = BARE_ENERGY * 2 - stored - spent
            interaction = [float(np.vdot(vector, block @ vector).real) for block in parts]
            energy = sum(interaction) + stored + spent + feed
            assert_allclose([sum(interaction), float(np.vdot(vector, h @ vector).real)], 0,
                            atol=3e-11, rtol=0)
            ledger[time] = {"feed_energy": float(feed), "bank_energy": float(stored), "sink_energy": float(spent),
                            "organization_energy": interaction[0], "packet_hopping_energy": interaction[1],
                            "erase_detuning_energy": interaction[2], "audit_interaction_energy": interaction[3],
                            "total_energy": float(energy)}
    values = np.asarray(arrival)
    names = ("record", "occupied_bank", "written_with_first_packet", "drained_unwritten",
             "written_with_second_packet_and_first_in_sink", "audited_renewal")
    return {"series": {name: values[:, i].tolist() for i, name in enumerate(names)},
            "time_samples": {time: dict(zip(names, values[time].tolist())) for time in READOUTS},
            "energy_ledger": ledger}


def check_audited_order(h, initial, terminal, expected):
    support = h.copy()
    support.setdiag(0)
    support.eliminate_zeros()
    assert support.data.max() < 0
    support = support.astype(bool)
    reachable = initial != 0
    for order in range(1, expected + 1):
        reachable = support @ reachable
        assert np.any(reachable & terminal) == (order == expected)


def renewal():
    model = PairRegisters(2)
    states, index, _, matrices = catalog(model, quotient=False)
    parent = generator(matrices, 2)
    assert parent.shape == (4, 4)
    rear, front = packet_positions()
    count = rear.size
    masks = support_masks(rear, front)
    bulk, route, reserve = packet_hops(rear, front)
    written = np.array([state[0] == WRITTEN for state in states])
    graph = kron(parent, eye(2 * count), format="csr")
    hop = kron(eye(8), bulk, format="csr")
    shuttle = kron(diags(np.repeat(written, 2).astype(float)), route, format="csr")
    delivery = kron(eye(8), reserve, format="csr")
    cost = diags(DETUNING * np.kron(np.repeat(~written, 2), masks["bank"]), dtype=float, format="csr")
    monitor_gate = kron(diags((~written).astype(float)), np.array([[0, -AUDIT], [-AUDIT, 0]]))
    monitor = kron(monitor_gate, diags(masks["drained"].astype(float)), format="csr")
    cargo = wave(rear, 16, 3) * wave(front, 120, 2.5)
    cargo /= np.linalg.norm(cargo)
    assert_array_equal(cargo[front >= LEAD], 0)
    assert_array_equal(cargo[rear > 64], 0)
    results = {}
    arms = (
        ("active", True, True, WRITTEN), ("reserve_blocked", False, True, WRITTEN),
        ("detuning_off", True, False, WRITTEN), ("active_from_blank", True, True, EMPTY),
    )
    for name, delivers, detunes, stage in arms:
        parts = (graph, hop + shuttle + int(delivers) * delivery, int(detunes) * cost, monitor)
        h = sum(parts)
        h.eliminate_zeros()
        assert (h != h.T).nnz == 0
        initial = np.kron(basis(8, 2 * index[(stage,)]), cargo)
        if delivers and detunes:
            terminal_gate = np.tile([False, True], len(states)) & np.repeat(written, 2)
            terminal = np.kron(terminal_gate, masks["second_loading"])
            expected = 123 if stage == WRITTEN else 126
            check_audited_order(h, initial, terminal, expected)
        amplitudes = evolve(h, initial, END, END + 1)
        results[name] = observe(amplitudes, states, masks, h, parts)
        if delivers and detunes:
            results[name]["first_audited_amplitude_order"] = expected
        if not delivers:
            assert_array_equal(amplitudes.reshape(END + 1, 8, -1)[:, :, rear > 64], 0)
        del amplitudes
    return {"packet_configurations": int(count), "sector_dimension": int(h.shape[0]), "arms": results}
