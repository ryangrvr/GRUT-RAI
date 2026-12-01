"""One conserved packet, reversible bank loading, and matched feedback arms."""

from math import factorial, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply

from organization import ESTABLISHED, RATE, WRITTEN, PairRegisters, catalog, generator
from replay import basis, evolve, probe_hamiltonian


BANK_LENGTH = 16
BANK_HOP = 1
CHARGE = 1 / sqrt(2)
BARE_ENERGY = 4
DETUNING = 8
END = 12
STEPS = 97
CHECK_TIMES = (0, 4, 8, 12)


def resource_matrices(model, states, organization):
    size = model.size
    edges = len(model.pairs)
    mode_count = size + edges * BANK_LENGTH
    shape = (len(states) * mode_count,) * 2
    bank_modes = np.arange(size, mode_count).reshape(edges, BANK_LENGTH)
    left = bank_modes[:, :-1].ravel()
    right = bank_modes[:, 1:].ravel()
    bank = coo_matrix((-BANK_HOP * np.ones(2 * len(left)), (np.r_[left, right], np.r_[right, left])),
                      shape=(mode_count, mode_count)).tocsr()
    route_from, route_to = [], []
    record_loaded = np.zeros((len(states), mode_count), dtype=bool)
    stored_erased = np.zeros_like(record_loaded)
    for graph, state in enumerate(states):
        shift = mode_count * graph
        for e, (i, j) in enumerate(model.pairs):
            modes = bank_modes[e]
            if state[e] == WRITTEN:
                record_loaded[graph, modes] = True
                route_from.extend((shift + i, shift + j))
                route_to.extend((shift + modes[0], shift + modes[0]))
            else:
                stored_erased[graph, modes] = True
    route = coo_matrix((-CHARGE * np.ones(2 * len(route_from)),
                        (route_from + route_to, route_to + route_from)), shape=shape).tocsr()
    org = kron(organization, eye(mode_count), format="csr")
    bank = kron(eye(len(states)), bank, format="csr")
    penalty = diags(stored_erased.ravel().astype(float), format="csr")
    assert (route != route.T).nnz == (bank != bank.T).nnz == 0
    assert not np.any(record_loaded & stored_erased)
    return org, bank, route, penalty, bank_modes, record_loaded


def real_expectation(operator, state):
    value = np.vdot(state, operator @ state)
    assert abs(value.imag) < 5e-13
    return float(value.real)


def energy_ledger(state, organization, hopping, route, feedback, size, mode_count):
    probability = abs(state.reshape(-1, mode_count))**2
    donor = float(BARE_ENERGY * probability[:, :size].sum())
    bank = float(BARE_ENERGY * probability[:, size:].sum())
    ledger = {
        "donor_bare_energy": donor, "bank_bare_energy": bank,
        "organization_energy": real_expectation(organization, state),
        "bank_hopping_energy": real_expectation(hopping, state),
        "route_interaction_energy": real_expectation(route, state),
        "erase_detuning_energy": real_expectation(feedback, state),
    }
    assert_allclose(donor + bank, BARE_ENERGY, rtol=0, atol=2e-11)
    total = sum(ledger.values())
    assert_allclose(total, BARE_ENERGY, rtol=0, atol=2e-11)
    return {**ledger, "total_energy": total}


def pair_readout(h, model, states, initial, mode_count):
    decorated = [graph for graph in states for _ in range(mode_count)]
    full = probe_hamiltonian(h, model, decorated, "record")
    initial_probe = np.kron(initial, basis(model.size, 0))
    operator = -1j * pi / 2 * full
    state = expm_multiply(operator, initial_probe, traceA=operator.diagonal().sum())
    probability = abs(state.reshape(-1, model.size))**2
    assert_allclose(probability.sum(), 1, rtol=0, atol=3e-12)
    return float(probability[:, 1].sum())


def paired_trial(model, states, initial, parts, bank_modes):
    organization, hopping, route, feedback = parts
    h = organization + hopping + route + feedback
    h.eliminate_zeros()
    mode_count = model.size + bank_modes.size
    amplitudes = evolve(h, initial, END, STEPS)
    ledger = {time: energy_ledger(amplitudes[time * 8], *parts, model.size, mode_count) for time in CHECK_TIMES}
    late = amplitudes[64].copy()
    probabilities = (abs(amplitudes)**2).reshape(STEPS, len(states), mode_count)
    del amplitudes
    e = model.edge_index(0, 1)
    recorded = [graph[e] == WRITTEN for graph in states]
    record_probability = probabilities[:, recorded, :].sum(axis=(1, 2))
    bank_probability = probabilities[:, :, bank_modes[e]].sum(axis=(1, 2))
    record_and_bank = probabilities[:, recorded, :][:, :, bank_modes[e]].sum(axis=(1, 2))
    del probabilities
    times = np.linspace(0, END, STEPS)
    return {
        "mean_original_record_on_window": float(np.trapezoid(record_probability, x=times) / END),
        "record_at_8": float(record_probability[64]), "record_at_12": float(record_probability[-1]),
        "target_bank_at_8": float(bank_probability[64]), "target_bank_at_12": float(bank_probability[-1]),
        "target_written_and_charged_at_8": float(record_and_bank[64]),
        "target_written_and_charged_at_12": float(record_and_bank[-1]),
        "energy_ledger": ledger, "record_curve": record_probability.tolist(), "target_bank_curve": bank_probability.tolist(),
        "receiver_after_delay_8_at_probe_time_pi_over_2": pair_readout(h, model, states, late, mode_count),
    }


def blank_trial(model, states, initial, parts, loaded, do_order_check):
    h = sum(parts)
    if do_order_check:
        column = initial
        for order in range(1, 5):
            column = h @ column
            norm = np.linalg.norm(column[loaded.ravel()])
            if order < 4:
                assert norm == 0
        coefficient = float((norm / factorial(4))**2)
        assert_allclose(coefficient, 2 * CHARGE**2 * RATE**6 / factorial(4)**2, rtol=1e-14, atol=0)
    amplitudes = evolve(h, initial, END, STEPS)
    ledger = {time: energy_ledger(amplitudes[time * 8], *parts, model.size, loaded.shape[1]) for time in CHECK_TIMES}
    probabilities = (abs(amplitudes)**2).reshape(STEPS, *loaded.shape)
    written = probabilities[:, loaded].sum(axis=1)
    bank = probabilities[:, :, model.size:].sum(axis=(1, 2))
    values = {"written_charged_at_8": float(written[64]), "written_charged_at_12": float(written[-1]),
              "written_charged_curve": written.tolist(), "any_charged_curve": bank.tolist(), "energy_ledger": ledger}
    if do_order_check:
        values["leading_written_charged_probability_coefficient_order_8"] = coefficient
    return values


def charged_erase_bound(unpenalized, penalty):
    charged_and_unwritten = penalty.diagonal().astype(bool)
    good = unpenalized[~charged_and_unwritten][:, ~charged_and_unwritten]
    bad = unpenalized[charged_and_unwritten][:, charged_and_unwritten]
    cross = unpenalized[charged_and_unwritten][:, ~charged_and_unwritten]
    upper = float(np.asarray(abs(good).sum(axis=1)).max())
    lower = DETUNING - float(np.asarray(abs(bad).sum(axis=1)).max())
    coupling = sqrt(float(np.asarray(abs(cross).sum(axis=0)).max() *
                          np.asarray(abs(cross).sum(axis=1)).max()))
    assert coupling == RATE and lower - upper > 2 * coupling
    return {"upper_edge_before_detuning": upper, "lower_edge_after_detuning": lower,
            "cross_block_norm": coupling,
            "all_time_charged_unwritten_probability_bound": (2 * coupling / (lower - upper - coupling))**2}


def resource_controls():
    model = PairRegisters(4)
    states, index, _, matrices = catalog(model, quotient=False)
    org_hamiltonian = generator(matrices, model.size)
    organization, hopping, route, penalty, bank_modes, loaded = resource_matrices(model, states, org_hamiltonian)
    mode_count = loaded.shape[1]
    target = model.edge_index(0, 1)
    written = index[model.state([(0, 1, WRITTEN)])]
    erased = index[model.state([(0, 1, ESTABLISHED)])]
    donor = np.zeros(mode_count)
    donor[:2] = 1 / sqrt(2)
    initial = np.kron(basis(len(states), written), donor)
    initial_erased = np.kron(basis(len(states), erased), donor)
    assert_array_equal(route @ initial_erased, 0)
    assert_allclose(abs((route @ initial)[written * mode_count + bank_modes[target, 0]]), 1,
                    rtol=0, atol=2e-15)
    blank = np.kron(basis(len(states), 0), np.r_[np.ones(model.size) / sqrt(model.size),
                                                np.zeros(bank_modes.size)])
    arms = {
        "routed_with_detuning": (organization, hopping, route, DETUNING * penalty),
        "route_off": (organization, hopping, 0 * route, DETUNING * penalty),
        "detuning_off": (organization, hopping, route, 0 * penalty),
    }
    seeded = {name: paired_trial(model, states, initial, parts, bank_modes) for name, parts in arms.items()}
    blank_growth = {name: blank_trial(model, states, blank, parts, loaded, name != "route_off")
                    for name, parts in arms.items()}
    assert_array_equal(blank_growth["route_off"]["any_charged_curve"], 0)
    assert_array_equal(seeded["route_off"]["target_bank_curve"], 0)
    return {"graphs": len(states), "packet_modes": mode_count, "one_packet_sector_dimension": organization.shape[0],
            "seeded_pair": seeded, "blank_assembly": blank_growth,
            "feedback_spectral_bound": charged_erase_bound(organization + hopping + route, penalty)}
