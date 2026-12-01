"""Check real and virtual bypasses of a prepared binding record."""

import json
from math import ceil, exp, log, sinh
from pathlib import Path
import platform
import sys

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
import scipy
from scipy import sparse
from scipy.optimize import brentq
from scipy.sparse.linalg import cg, expm_multiply
from scipy.special import jv

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relational_capacity_20261130"))
from relational_capacity import partition, rewiring_laplacian, site_laplacian, vertices_adjacent_to


NODE_COUNT = 8
RECEIVER = 4
ARRIVAL = slice(RECEIVER, None, NODE_COUNT)


def build_control():
    edges = []
    for start in (0, 4):
        for offset in range(4):
            edge = start + offset, start + (offset + 1) % 4
            edges.append(tuple(sorted(edge)))
    seed = frozenset(edges)
    assert partition(vertices_adjacent_to(seed, NODE_COUNT)) == {frozenset(range(4)), frozenset(range(4, 8))}
    hosts, laplacian = rewiring_laplacian(seed)
    assert len(hosts) == 3507 and hosts[0] == seed
    particle = sparse.block_diag([site_laplacian(graph, NODE_COUNT) for graph in hosts], format="csr")
    neutral = sparse.kron(laplacian, sparse.eye(NODE_COUNT), format="csr") + particle
    assert (neutral != neutral.T).nnz == 0 and neutral[RECEIVER, 0] == 0
    return seed, hosts, neutral


def exact_arrival_coefficients(hamiltonian, initial):
    first = hamiltonian @ initial
    second = hamiltonian @ first
    assert_array_equal(first[ARRIVAL], 0)
    assert second[RECEIVER] == 0
    total_coefficient = float(np.vdot(second[ARRIVAL], second[ARRIVAL]).real / 4)
    original_graph_coefficient = float(((hamiltonian @ second)[RECEIVER] / 6) ** 2)
    return total_coefficient, original_graph_coefficient


def finite_time(hamiltonian, initial):
    time = 1.0
    # The two Laplacians and the penalty are positive, placing the spectrum
    # between zero and the absolute row sum bound.
    half_width = float(abs(hamiltonian).sum(axis=1).max()) / 2
    argument = half_width * time
    contour_height = 0.5
    tail_target = 2e-15
    geometric_factor = 1 - exp(-contour_height)
    order = ceil((argument * sinh(contour_height) + log(2 / (geometric_factor * tail_target)))
                 / contour_height)
    # J_n(a) is bounded by exp(a*sinh(eta) - n*eta) using a shifted contour.
    tail = 2 * exp(argument * sinh(contour_height) - (order + 1) * contour_height) / geometric_factor
    orders = np.arange(order + 1)
    factors = 2 * (-1j)**orders * jv(orders, argument)
    factors[0] /= 2
    past = initial
    present = hamiltonian @ initial / half_width - initial
    state = factors[0] * past + factors[1] * present
    for factor in factors[2:]:
        future = 2 * (hamiltonian @ present / half_width - present) - past
        state += factor * future
        past, present = present, future
    state *= np.exp(-1j * argument)
    trace = float(hamiltonian.diagonal().sum())
    reference = expm_multiply(-1j * time * hamiltonian, initial, traceA=-1j * time * trace)
    difference = float(np.linalg.norm(reference - state))
    assert difference < 5e-10
    weights = np.abs(state) ** 2
    assert_allclose(weights.sum(), 1, atol=1e-11, rtol=0)
    return {"time": time, "original_graph_probability": float(weights[:NODE_COUNT].sum()),
            "receiver_probability": float(weights[ARRIVAL].sum()),
            "joint_original_graph_and_receiver": float(weights[RECEIVER]),
            "chebyshev_analytic_tail_bound": tail,
            "chebyshev_vs_expm_state_error": difference,
            "chebyshev_norm_error": float(abs(weights.sum() - 1))}


def complement_solve(graph_complement, energy, source):
    shifted = graph_complement - energy * sparse.eye(graph_complement.shape[0], format="csr")
    solved, info = cg(shifted, source, rtol=2e-13, atol=0)
    residual = float(np.linalg.norm(shifted @ solved - source) / np.linalg.norm(source))
    assert info == 0 and residual < 1e-11
    return solved, residual


def virtual_coupling(hamiltonian, gap, energy, source, receiver):
    assert energy < gap
    solved, residual = complement_solve(hamiltonian[NODE_COUNT:, NODE_COUNT:], energy, source)
    coupling = float(-receiver @ solved)
    assert coupling < 0
    return {"minimum_complement_energy_bound": gap, "schur_element": coupling,
            "minus_detuning_squared_times_element": -(gap / 2)**2 * coupling,
            "relative_solve_residual": residual}


def retained_record_control(hosts, neutral, record):
    retained = np.array([record <= graph for graph in hosts])
    assert retained[0]
    keep = np.repeat(retained, NODE_COUNT)
    projected = neutral[keep][:, keep]
    initial = np.zeros(projected.shape[0])
    initial[0] = 1
    coefficient = exact_arrival_coefficients(projected, initial)[0]
    return {"recorded_edges": sorted(record), "hosts_in_retained_sector": int(retained.sum()),
            "leading_t4_coefficient": coefficient}


def resonant_component_transfer(hamiltonian, detuning):
    """Find the two low modes with uniform particle profiles on the cycles."""
    realized_graph = hamiltonian[:NODE_COUNT, :NODE_COUNT]
    complement = hamiltonian[NODE_COUNT:, NODE_COUNT:]
    joining = hamiltonian[NODE_COUNT:, :NODE_COUNT]
    modes = (np.ones(NODE_COUNT) / np.sqrt(NODE_COUNT),
             np.repeat([1.0, -1.0], NODE_COUNT // 2) / np.sqrt(NODE_COUNT))
    projected_energy = float(np.sum(realized_graph[0].toarray()))
    gap = 2 * detuning
    assert gap > projected_energy
    poles, uncertainty_estimates, overlaps = [], [], []
    coupling_norm_squared = float(joining[:, 0].power(2).sum())
    for mode in modes:
        assert_allclose(realized_graph @ mode, projected_energy * mode, atol=1e-13, rtol=0)
        coupled = joining @ mode
        assert_allclose(np.vdot(coupled, coupled).real, coupling_norm_squared, atol=1e-13, rtol=0)

        def secular(energy):
            solved, _ = complement_solve(complement, energy, coupled)
            return projected_energy - energy - float(coupled @ solved)

        pole = brentq(secular, 0.0, projected_energy, xtol=5e-14, rtol=1e-14)
        solved, residual = complement_solve(complement, pole, coupled)
        defect = abs(projected_energy - pole - coupled @ solved)
        poles.append(pole)
        uncertainty_estimates.append(float(defect + coupling_norm_squared * residual / (gap - pole)))
        overlaps.append(float(1 / (1 + np.vdot(solved, solved).real)))

    splitting = poles[1] - poles[0]
    assert splitting > sum(uncertainty_estimates)
    lower_overlap = 1 / (1 + coupling_norm_squared / (gap - projected_energy)**2)
    assert lower_overlap > 0.5
    lower_probability = (2 * lower_overlap - 1)**2
    return {"even_odd_low_energies": poles, "pole_error_estimates": uncertainty_estimates,
            "initial_mode_overlaps_squared": overlaps, "scaled_splitting": detuning**2 * splitting,
            "half_beat_time_estimate": float(np.pi / splitting),
            "analytic_probability_lower_bound": lower_probability}


def main():
    seed, hosts, neutral = build_control()
    misses = np.array([len(seed - graph) for graph in hosts])
    assert misses[0] == 0 and misses[1:].min() == 2
    penalty = sparse.diags(np.repeat(misses, NODE_COUNT), dtype=float, format="csr")
    initial = np.zeros(neutral.shape[0])
    initial[0] = 1
    first = neutral @ initial
    energy = float(first[0])
    variance = float(np.vdot(first, first).real - energy**2)
    source_coupling = neutral[NODE_COUNT:, 0].toarray().ravel()
    receiver_coupling = neutral[NODE_COUNT:, RECEIVER].toarray().ravel()

    coefficients, evolution, resolvents, resonances = {}, {0: finite_time(neutral, initial)}, {}, {}
    for gap_strength in (0, 40, 160, 640, 2560):
        hamiltonian = neutral + gap_strength * penalty
        assert_array_equal(hamiltonian @ initial, first)
        criteria = exact_arrival_coefficients(hamiltonian, initial)
        assert_allclose(criteria, [1, 4 / 9], rtol=0, atol=1e-15)
        coefficients[gap_strength] = {"total_t4": criteria[0], "joint_same_graph_t6": criteria[1]}
        if gap_strength == 0:
            continue
        if gap_strength in (40, 160):
            evolution[gap_strength] = finite_time(hamiltonian, initial)
            assert evolution[gap_strength]["joint_original_graph_and_receiver"] > 0
        resolvents[gap_strength] = virtual_coupling(hamiltonian, 2 * gap_strength, energy,
                                                    source_coupling, receiver_coupling)
        resonances[gap_strength] = resonant_component_transfer(hamiltonian, gap_strength)
    assert_allclose(resolvents[2560]["minus_detuning_squared_times_element"], 1, rtol=0.02, atol=0)
    assert_allclose(resonances[2560]["scaled_splitting"], 8, rtol=0.02, atol=0)

    distributed = retained_record_control(hosts, neutral, {(0, 1), (2, 3), (4, 5), (6, 7)})
    source_locked = retained_record_control(hosts, neutral, {(0, 1), (0, 3), (4, 5), (6, 7)})
    assert distributed["leading_t4_coefficient"] == 0.25
    assert source_locked["leading_t4_coefficient"] == 0

    print(json.dumps({
        "verdict": "builder checks pass",
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "graph_count": len(hosts),
        "joint_dimension": neutral.shape[0],
        "initial_graph": sorted(seed),
        "matched_initial_energy_and_variance": [energy, variance],
        "frozen_receiver_probability": 0,
        "arrival_coefficients_by_detuning": coefficients,
        "full_model_evolution_by_detuning": evolution,
        "virtual_coupling_at_initial_energy_by_detuning": resolvents,
        "resonant_transfer_for_uniform_component_state_by_detuning": resonances,
        "infinite_detuning_partial_records": {"distributed": distributed, "source_locked": source_locked},
    }, indent=2))


if __name__ == "__main__":
    main()
