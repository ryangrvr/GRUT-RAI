"""Replay the capacity-two continuation and the pairing-coherence control."""

from itertools import combinations
import json
from math import pi, sqrt
from pathlib import Path
import platform
import sys

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
import scipy
from scipy.linalg import block_diag, eigh
from scipy.sparse import csr_matrix

from pivot_depth import edge, neighbors, pivots, run as run_pivot_controls

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "unmarked_differentiation_20261130"))
from unmarked_differentiation import (
    EDGES, KAPPA, PROBES, SELECTED, SIZE, WRITE, basis, hosts_with_capacity,
    organization_hamiltonian, permutation_checks, receiver_metrics, state_space,
    trajectory,
)


PIVOT = 1 / 32


def configurations(capacity):
    return [(graph, frozenset(record))
            for graph in hosts_with_capacity(SIZE, capacity)
            for count in range(len(graph) + 1)
            for record in combinations(sorted(graph), count)]


def generators(states, index, capacity):
    base = organization_hamiltonian(states, index)
    pivot = np.zeros_like(base)
    currents = np.zeros((SIZE, SIZE, *base.shape), dtype=np.int8)
    for source, (graph, records) in enumerate(states):
        for i, k, j in pivots(neighbors(graph, SIZE), capacity):
            moved = edge(i, k)
            if moved in records:
                continue
            updated = (graph - {moved}) | {edge(i, j)}
            destination = index[updated, records]
            assert pivot[destination, source] == 0
            pivot[destination, source] = -PIVOT
            currents[k, j, destination, source] = -1
            currents[j, k, destination, source] = 1
    assert_array_equal(pivot, pivot.T)
    assert_array_equal(currents, -currents.swapaxes(0, 1))
    free = capacity - np.array([[len(row) for row in neighbors(graph, SIZE)] for graph, _ in states])
    for site in range(SIZE):
        derivative_over_i_p = pivot * (free[None, :, site] - free[:, None, site]) / PIVOT
        assert_array_equal(derivative_over_i_p, -currents[site].sum(axis=0))
    return base, pivot


def probe_block(probe, graph, record, mode, floor):
    strength, epsilon = PROBES[probe]
    free = 2 - np.array([len(row) for row in neighbors(graph, SIZE)])
    f = free / 2 if mode == "proportional" else np.equal(free, 2).astype(float)
    h = np.zeros((SIZE, SIZE))
    for i, j in EDGES:
        if probe == "record_transport":
            weight = f[i] * f[j] + ((i, j) in record)
        else:
            weight = (f[i] + f[j]) / 2 + ((i, j) in graph)
        h[i, j] = h[j, i] = -strength * weight - (epsilon if floor else 0)
    if probe == "record_transport":
        h -= np.diag(h.sum(axis=1))
    return h


def joint_generator(probe, states, organization, mode, floor=True):
    return np.kron(organization, np.eye(SIZE)) + block_diag(
        *(probe_block(probe, graph, record, mode, floor) for graph, record in states))


def weights(spectrum, initial, times, source):
    energies, vectors = spectrum
    amplitude = vectors.T @ np.kron(initial, basis(SIZE, source))
    evolved = (np.exp(-1j * times[:, None] * energies) * amplitude) @ vectors.T
    prob = np.abs(evolved.reshape(times.size, -1, SIZE))**2
    assert_allclose(prob.sum(axis=(1, 2)), 1, atol=1e-12, rtol=0)
    return prob


def later_orders(h, configuration, highest_order):
    scaled = np.rint(32 * h).astype(np.int64)
    assert_array_equal(h, scaled / 32)
    scaled = csr_matrix(scaled)
    column = np.zeros(h.shape[0], dtype=np.int64)
    column[SIZE * configuration] = 1
    first = restored = None
    for order in range(1, highest_order + 1):
        column = scaled @ column
        if first is None and np.any(column[2::SIZE]):
            first = order
        if restored is None and column[SIZE * configuration + 2]:
            restored = order
    return first, restored


def terminal_outcome(probabilities, states, record_ids, source):
    partner, exterior, written = 0.0, 0.0, 0.0
    for configuration in record_ids:
        pair = next(link for link in states[configuration][1] if source in link)
        target = next(site for site in pair if site != source)
        positions = probabilities[32, configuration]
        partner += positions[target]
        exterior += sum(positions[site] for site in range(SIZE) if site not in pair)
        written += positions.sum()
    assert 0 <= partner + exterior <= written <= 1
    return {"complete_record": float(written), "record_and_partner_arrival": float(partner),
            "record_and_exterior_arrival": float(exterior)}


def probe_assay(probe, mode, states, index, organization, h, formed, record_ids):
    selected = index[SELECTED, SELECTED]
    recorded = basis(len(states), selected)
    erased = basis(len(states), index[SELECTED, frozenset()])
    initial = basis(len(states), 0)
    strength, _ = PROBES[probe]
    horizon = pi / (2 * strength)
    times = np.linspace(0, 3 * horizon, 97)
    spectrum = eigh(h)
    branch = weights(spectrum, recorded, times, 0)
    survival = branch[:, selected, :].sum(axis=1)
    width_squared = 2 * WRITE**2 + 4 * KAPPA**2
    assert_allclose(np.linalg.norm(organization[:, selected])**2, width_squared, atol=1e-15, rtol=0)
    bound = 1 - width_squared * times**2
    assert np.all(survival >= bound - 1e-12)
    expected_order = (1, 1) if mode == "proportional" else (3, 5) if probe == "record_transport" else (2, 3)
    order = later_orders(joint_generator(probe, states, organization, mode, floor=False), selected, max(expected_order))
    assert order == expected_order
    before = receiver_metrics(weights(spectrum, initial, times, 0))
    with_erasure = receiver_metrics(weights(spectrum, erased, times, 0))
    rows, unselected = [], []
    for source in range(SIZE):
        matrix = branch if source == 0 else weights(spectrum, recorded, times, source)
        rows.append(matrix[:33].sum(axis=1).max(axis=0))
        unselected.append(terminal_outcome(weights(spectrum, formed, times, source),
                                           states, record_ids, source))
    for result in unselected[1:]:
        assert_allclose(list(result.values()), list(unselected[0].values()), atol=1e-12, rtol=0)
    match = np.array(rows)
    np.fill_diagonal(match, -1)
    pairing = sorted({edge(i, int(j)) for i, j in enumerate(match.argmax(axis=1))})
    measured = receiver_metrics(branch)
    return {"written": measured, "all_free": before, "same_bonds_erased": with_erasure,
            "inferred_pairs": pairing, "site_access_matrix_first_horizon": np.array(rows).tolist(),
            "minimum_sampled_record_survival": float(survival.min()),
            "continuous_time_record_survival_bound": float(bound[-1]),
            "zero_floor_first_and_restored_orders": order,
            "unselected_uniform_source": {key: float(np.mean([result[key] for result in unselected]))
                                          for key in unselected[0]}}


def formation(organization, record_ids):
    times = np.arange(65) / (8 * KAPPA)
    evolved = trajectory(organization, basis(organization.shape[0], 0), times)
    occupations = np.abs(evolved[:, record_ids])**2
    total = occupations.sum(axis=1)
    assert_allclose(occupations, np.repeat(total[:, None] / 3, 3, axis=1), atol=1e-13, rtol=0)
    chosen = int(np.argmax(total))
    return evolved, chosen, total, {"time": float(times[chosen]), "two_written_pairs": float(total[chosen]),
                                    "per_matching": occupations[chosen].tolist()}


def capacity_two():
    states = configurations(2)
    index = {state: i for i, state in enumerate(states)}
    record_ids = [i for i, (graph, record) in enumerate(states) if len(graph) == 2 and graph == record
                  and len(set().union(*map(set, graph))) == SIZE]
    assert len(record_ids) == 3
    base, pivot = generators(states, index, 2)
    h = base + pivot
    assert np.count_nonzero(pivot) > 0
    assert not np.any(pivot * base)
    path, chosen, total, result = formation(h, record_ids)
    unpivoted, _, control_total, control = formation(base, record_ids)
    formed = path[chosen]
    trace_dist = sqrt(max(0, 1 - abs(np.vdot(formed, unpivoted[chosen]))**2))
    results = {}
    for mode in ("proportional", "two_free_units"):
        joint = {probe: joint_generator(probe, states, h, mode) for probe in PROBES}
        assert permutation_checks(states, index, h, joint) == 24
        results[mode] = {probe: probe_assay(probe, mode, states, index, h, operator, formed, record_ids)
                         for probe, operator in joint.items()}
    summary = {mode: result["two_written_pairs"] > 0.10 and all(
        assay["written"]["partner_first_horizon"] > 0.90
        and assay["written"]["exterior_first_horizon"] < 0.02
        and set(assay["inferred_pairs"]) == SELECTED for assay in assays.values())
        for mode, assays in results.items()}
    return {"organization_states": len(states), "joint_states_per_probe": SIZE * len(states),
            "initial_blank_symmetry_permutations": 24, "undirected_pivot_transitions": int(np.count_nonzero(pivot)) // 2,
            "with_pivots": result, "without_pivots": control, "with_pivots_formation_grid": total.tolist(),
            "without_pivots_formation_grid": control_total.tolist(),
            "pivot_on_vs_off_state_trace_distance": trace_dist,
            "passes_pr7_thresholds": summary, "modes": results}


def coherence_control():
    states = state_space()
    assert states == configurations(1)
    index = {state: i for i, state in enumerate(states)}
    organization, pivot = generators(states, index, 1)
    assert not np.any(pivot)
    assert_array_equal(organization, organization_hamiltonian(states, index))
    record_ids = [i for i, (graph, record) in enumerate(states) if len(graph) == 2 and graph == record]
    path, chosen, _, result = formation(organization, record_ids)
    formed = path[chosen]
    conditioned = np.zeros_like(formed)
    conditioned[record_ids] = formed[record_ids] / np.linalg.norm(formed[record_ids])
    off_diag = np.ones((3, 3)) / 3 - np.eye(3) / 3
    matching_records = [states[i][1] for i in record_ids]
    support_distances = []
    for count in range(len(EDGES) + 1):
        distances = []
        for edges in combinations(EDGES, count):
            mask = np.array([[(r ^ s).issubset(edges) for r in matching_records] for s in matching_records])
            distances.append(float(np.sum(np.abs(np.linalg.eigvalsh(off_diag * mask))) / 2))
        support_distances.append(max(distances))
    assert_allclose(support_distances, [0] * 4 + [1 / 3, 1 / 3, 2 / 3], atol=1e-14, rtol=0)
    delay = np.array([result["time"]])
    coherent_return = abs(trajectory(organization, conditioned, delay)[0, 0])**2
    mixed_return = np.mean([abs(trajectory(organization, basis(len(states), i), delay)[0, 0])**2
                            for i in record_ids])
    assert_allclose([coherent_return, mixed_return],
                    result["two_written_pairs"] * np.array([1, 1 / 3]), atol=1e-14, rtol=0)
    return {"static_best_for_n_complete_edge_registers": support_distances,
            "return_time": float(delay[0]), "blank_return_coherent": float(coherent_return),
            "blank_return_mixture": float(mixed_return), "witness_difference": float(coherent_return - mixed_return)}


def main():
    results = {"versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
               "pivots": run_pivot_controls(), "capacity_two": capacity_two(), "coherence": coherence_control()}
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
