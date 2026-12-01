"""Generate records and test transport boundaries without prepared port roles."""

from itertools import combinations, permutations
import json
from math import exp, factorial, pi
from pathlib import Path
import platform
import sys

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
import scipy
from scipy.linalg import block_diag, eigh

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relational_capacity_20261130"))
from relational_capacity import hosts_with_capacity


SIZE = 4
EDGES = tuple(combinations(range(SIZE), 2))
KAPPA = WRITE = 1 / 32
RECEIVER = 1
SOURCE = 0
EXTERIOR = (2, 3)
SELECTED = frozenset({(0, 1), (2, 3)})
PROBES = {"record_transport": (1.0, 1 / 1024), "bond_exchange": (3 / 4, 1 / 512)}


def state_space():
    states = []
    for matching in hosts_with_capacity(SIZE, 1):
        for count in range(len(matching) + 1):
            for record in combinations(sorted(matching), count):
                states.append((matching, frozenset(record)))
    assert len(states) == 25
    assert states[0] == (frozenset(), frozenset())
    return states


def organization_hamiltonian(states, index):
    h = np.zeros((len(states), len(states)))
    for source, (matching, records) in enumerate(states):
        for edge in matching:
            other_record = index[(matching, records ^ {edge})]
            h[source, other_record] = h[other_record, source] = -WRITE
            if edge not in records:
                released = index[(matching - {edge}, records)]
                h[source, released] = h[released, source] = -KAPPA
    return h


def probe_hamiltonian(probe, states, organization, *, floor=True, capacity_limited=True):
    strength, epsilon = PROBES[probe]
    blocks = []
    use_records = probe == "record_transport"
    for matching, records in states:
        occupied = {vertex for edge in matching for vertex in edge}
        free = [int(vertex not in occupied) for vertex in range(SIZE)]
        matrix = np.zeros((SIZE, SIZE))
        for i, j in EDGES:
            if use_records:
                availability = free[i] * free[j]
                bound = (i, j) in records
            else:
                availability = (free[i] + free[j]) / 2
                bound = (i, j) in matching
            if not capacity_limited:
                availability = 1
            weight = (epsilon if floor else 0) + strength * (availability + bound)
            matrix[i, j] = matrix[j, i] = -weight
        if use_records:
            matrix -= np.diag(matrix.sum(axis=1))
        blocks.append(matrix)
    return np.kron(organization, np.eye(SIZE)) + block_diag(*blocks)


def permutation_checks(states, index, organization, probes):
    count = 0
    for permutation in permutations(range(SIZE)):
        mapping = []
        for matching, records in states:
            new_matching = frozenset(tuple(sorted((permutation[i], permutation[j]))) for i, j in matching)
            new_records = frozenset(tuple(sorted((permutation[i], permutation[j]))) for i, j in records)
            mapping.append(index[(new_matching, new_records)])
        assert mapping[0] == 0
        assert_array_equal(organization[np.ix_(mapping, mapping)], organization)
        joint = [SIZE * new_configuration + permutation[site]
                 for new_configuration in mapping for site in range(SIZE)]
        for hamiltonian in probes.values():
            assert_array_equal(hamiltonian[np.ix_(joint, joint)], hamiltonian)
        count += 1
    return count


def basis(dimension, index):
    vector = np.zeros(dimension)
    vector[index] = 1
    return vector


def trajectory(hamiltonian, initial, times):
    energies, modes = eigh(hamiltonian)
    amplitudes = np.exp(-1j * times[:, None] * energies) * (modes.conj().T @ initial)
    occupations = np.abs(amplitudes)**2
    assert_allclose(occupations.sum(axis=1), 1, atol=1e-12, rtol=0)
    assert_allclose(occupations @ energies, np.vdot(initial, hamiltonian @ initial).real,
                    atol=1e-12, rtol=0)
    return amplitudes @ modes.T


def first_order(hamiltonian, initial, receiver, limit):
    evolution = initial
    for order in range(1, limit + 1):
        evolution = hamiltonian @ evolution
        if np.any(evolution[receiver]):
            return order, evolution[receiver]
    raise AssertionError("No transition through the expected order")


def formation(organization, fully_written):
    initial = basis(organization.shape[0], 0)
    order, weights = first_order(organization, initial, fully_written, 4)
    assert order == 4
    assert_array_equal(weights, np.full(len(fully_written), 6 * KAPPA**2 * WRITE**2))
    times = np.arange(65) / (8 * KAPPA)
    history = trajectory(organization, initial, times)
    occupations = np.abs(history[:, fully_written])**2
    total = occupations.sum(axis=1)
    assert_allclose(occupations, np.repeat(total[:, None] / 3, 3, axis=1), atol=1e-13, rtol=0)
    chosen = int(np.argmax(total))
    outcome = float(total[chosen])
    assert outcome > 0.10
    return history[chosen], {
        "time": float(times[chosen]), "scaled_time": float(KAPPA * times[chosen]),
        "success_probability": outcome, "individual_matching_probabilities": occupations[chosen].tolist(),
        "first_amplitude_order": order, "amplitude_coefficient_each_matching": float(weights[0] / factorial(order)),
        "formation_curve": total.tolist(),
    }


def probe_weights(hamiltonian, organization_state, times, source=SOURCE):
    initial = np.kron(organization_state, basis(SIZE, source))
    return np.abs(trajectory(hamiltonian, initial, times).reshape(times.size, -1, SIZE))**2


def receiver_metrics(weight):
    partner = weight[:, :, RECEIVER].sum(axis=1)
    exterior = weight[:, :, EXTERIOR].sum(axis=(1, 2))
    return {"partner_first_horizon": float(partner[:33].max()),
            "exterior_first_horizon": float(exterior[:33].max()),
            "partner_three_horizons": float(partner.max()), "exterior_three_horizons": float(exterior.max())}


def unconditioned_outcome(weights, states, fully_written, source):
    partner, exterior, written = 0.0, 0.0, 0.0
    for configuration in fully_written:
        record = states[configuration][1]
        edge = next(edge for edge in record if source in edge)
        neighbor = next(site for site in edge if site != source)
        nonpartners = [site for site in range(SIZE) if site not in edge]
        positions = weights[32, configuration]
        partner += positions[neighbor]
        exterior += positions[nonpartners].sum()
        written += positions.sum()
    assert partner > exterior and written > 0
    return {"complete_record": float(written), "record_and_partner_arrival": float(partner),
            "record_and_exterior_arrival": float(exterior)}


def relational_readout(h, recorded, formed, times, states, fully_written):
    # The source-reference register is classical and uniform over sites. Each
    # probe's partner estimate uses only its site-resolved arrival statistics.
    site_distances = []
    outcomes = []
    for source in range(SIZE):
        resolved = probe_weights(h, recorded, times, source=source)
        site_distances.append(resolved[:33].sum(axis=1).max(axis=0))
        unselected = probe_weights(h, formed, times, source=source)
        outcomes.append(unconditioned_outcome(unselected, states, fully_written, source))
    matrix = np.array(site_distances)
    candidates = matrix.copy()
    np.fill_diagonal(candidates, -np.inf)
    pairs = {tuple(sorted((source, int(target)))) for source, target in enumerate(np.argmax(candidates, axis=1))}
    assert pairs == SELECTED
    for outcome in outcomes[1:]:
        assert_allclose(list(outcome.values()), list(outcomes[0].values()), atol=1e-12, rtol=0)
    mean = {key: float(np.mean([outcome[key] for outcome in outcomes])) for key in outcomes[0]}
    return matrix.tolist(), sorted(pairs), mean


def probe_assay(probe, states, index, organization, formed, fully_written):
    strength, epsilon = PROBES[probe]
    selected = index[(SELECTED, SELECTED)]
    recorded = basis(len(states), selected)
    erased = basis(len(states), index[(SELECTED, frozenset())])
    empty = basis(len(states), 0)
    horizon = pi / (2 * strength)
    times = np.linspace(0, 3 * horizon, 97)
    h = probe_hamiltonian(probe, states, organization)
    probe_order = 5 if probe == "record_transport" else 3
    restored_order = 9 if probe == "record_transport" else 5
    virtual = probe_hamiltonian(probe, states, organization, floor=False)
    source = np.kron(recorded, basis(SIZE, SOURCE))
    order, _ = first_order(virtual, source, slice(EXTERIOR[0], None, SIZE), probe_order)
    order_restored, _ = first_order(virtual, source, SIZE * selected + EXTERIOR[0], restored_order)
    assert (order, order_restored) == (probe_order, restored_order)

    written_weights = probe_weights(h, recorded, times)
    written_metrics = receiver_metrics(written_weights)
    survival = written_weights[:, selected, :].sum(axis=1)
    survival_bound = 1 - 2 * WRITE**2 * times**2
    assert np.all(survival >= survival_bound - 1e-12)
    assert written_metrics["partner_first_horizon"] > 0.90
    assert written_metrics["exterior_first_horizon"] < 0.02
    assert np.all(written_weights[:, :, EXTERIOR].sum(axis=(1, 2))
                  <= np.array([leakage_bound(probe, organization, epsilon, t) for t in times]) + 1e-12)

    blank_metrics = receiver_metrics(probe_weights(h, empty, times))
    assert blank_metrics["exterior_first_horizon"] > 0.25
    erased_metrics = receiver_metrics(probe_weights(h, erased, times))
    if probe == "record_transport":
        assert erased_metrics["partner_first_horizon"] < 0.05
    else:
        assert erased_metrics["partner_first_horizon"] > 0.80
    free_channel = probe_hamiltonian(probe, states, organization, capacity_limited=False)
    no_capacity_competition = receiver_metrics(probe_weights(free_channel, recorded, times))
    assert no_capacity_competition["exterior_first_horizon"] > 0.10
    access_matrix, readout_pairs, no_selection = relational_readout(h, recorded, formed, times, states, fully_written)
    return {"one_horizon": horizon, "matched_record": written_metrics, "all_free": blank_metrics,
            "equal_binding_blank_record": erased_metrics, "free_channel_stays_open": no_capacity_competition,
            "min_record_survival_three_horizons": float(survival.min()),
            "analytic_record_survival_bound": float(survival_bound[-1]),
            "analytic_exterior_bound_first_horizon": leakage_bound(probe, organization, epsilon, horizon),
            "virtual_first_arrival_order": order, "virtual_restored_arrival_order": order_restored,
            "site_access_matrix_first_horizon": access_matrix, "inferred_pairs": readout_pairs,
            "without_intermediate_record_selection_uniform_source": no_selection}


def leakage_bound(probe, organization, epsilon, time):
    # At zero background the other side is unreachable until the counted
    # organization changes free one or both initial bonds.
    changes = 4 if probe == "record_transport" else 2
    x = float(np.max(np.sum(np.abs(organization), axis=1))) * time
    tail = exp(x) - sum(x**k / factorial(k) for k in range(changes))
    floor_norm = (SIZE if probe == "record_transport" else SIZE - 1) * epsilon
    return min(1.0, (floor_norm * time + max(0.0, tail))**2)


def main():
    states = state_space()
    index = {state: i for i, state in enumerate(states)}
    fully_written = [i for i, (matching, records) in enumerate(states) if len(records) == 2 and matching == records]
    assert len(fully_written) == 3
    h = organization_hamiltonian(states, index)
    permutations_checked = permutation_checks(states, index, h, {p: probe_hamiltonian(p, states, h) for p in PROBES})
    formed, formation_result = formation(h, fully_written)
    order, _ = first_order(h, basis(len(states), fully_written[0]), fully_written[1], 8)
    assert order == 8
    results = {
        "verdict": "builder checks pass",
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "organization_states": len(states), "joint_states_per_probe": SIZE * len(states),
        "permutations_checked": permutations_checked, "full_repartnering_first_order": order,
        "formation": formation_result,
        "probes": {probe: probe_assay(probe, states, index, h, formed, fully_written) for probe in PROBES},
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
