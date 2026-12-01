"""Check exact component isolation, incidence-limited arrival and Gauss-law bypasses."""

from collections import Counter
from itertools import combinations
import json
from math import exp, factorial, sinh
from pathlib import Path
import platform
import sys

import numpy as np
from numpy.testing import assert_allclose
import scipy
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relational_capacity_20261130"))
from relational_capacity import partition, rewiring_laplacian, site_laplacian, swaps, vertices_adjacent_to


def connected_swaps(graph):
    """Require a retained edge joining the two rewritten edges into a path."""
    for target in swaps(graph):
        removed = graph - target
        vertices = sorted({vertex for edge in removed for vertex in edge})
        possible = set(combinations(vertices, 2))
        if possible.intersection(graph & target):
            yield target


def cycle_pair():
    edges = []
    for start in (0, 4):
        for offset in range(4):
            edge = start + offset, start + (offset + 1) % 4
            edges.append(tuple(sorted(edge)))
    return frozenset(edges)


def one_particle_law(seed, size, rule):
    hosts, graph_laplacian = rewiring_laplacian(seed, moves=rule)
    hopping = sparse.block_diag([site_laplacian(graph, size) for graph in hosts], format="csr")
    hamiltonian = sparse.kron(graph_laplacian, sparse.eye(size), format="csr") + hopping
    initial = np.zeros(hamiltonian.shape[0])
    initial[0] = 1
    return hosts, hamiltonian, initial


def propagate(hamiltonian, initial, time):
    trace = float(hamiltonian.diagonal().sum())
    state = expm_multiply(-1j * time * hamiltonian, initial, traceA=-1j * time * trace)
    assert_allclose(np.vdot(state, state).real, 1, atol=1e-11, rtol=0)
    return state


def taylor_replay(hamiltonian, initial, time):
    order_limit = 40
    radius = float(abs(hamiltonian).sum(axis=1).max()) * time
    ratio = radius / (order_limit + 2)
    assert ratio < 1
    tail_bound = radius**(order_limit + 1) / factorial(order_limit + 1) / (1 - ratio)
    term = initial.astype(complex)
    state = term.copy()
    for order in range(1, order_limit + 1):
        term = (-1j * time / order) * (hamiltonian @ term)
        state += term
    return state, tail_bound


def isolation_control():
    seed = cycle_pair()
    hosts, hamiltonian, initial = one_particle_law(seed, 8, connected_swaps)
    components = partition(vertices_adjacent_to(seed, 8))
    assert len(hosts) == 9
    for graph in hosts:
        assert partition(vertices_adjacent_to(graph, 8)) == components
    for component in components:
        assert len({frozenset(e for e in graph if set(e) <= component) for graph in hosts}) == 3
    receiver_side = np.tile(np.arange(8) >= 4, len(hosts))
    assert hamiltonian[receiver_side][:, ~receiver_side].nnz == 0
    probabilities = np.abs(propagate(hamiltonian, initial, 0.5)) ** 2
    assert probabilities[receiver_side].sum() == 0
    changed = float(probabilities[8:].sum())
    assert changed > 0
    return {"reachable_graphs": len(hosts), "joint_states": hamiltonian.shape[0],
            "layouts_per_component": 3, "transition_order": "infinite", "time": 0.5,
            "different_graph_probability": changed, "other_component_probability": 0}


def all_distances(graph, size):
    unreachable = size + 1
    distance = np.full((size, size), unreachable, dtype=int)
    np.fill_diagonal(distance, 0)
    for a, b in graph:
        distance[a, b] = distance[b, a] = 1
    for k in range(size):
        distance = np.minimum(distance, distance[:, k, None] + distance[None, k, :])
    return distance


def distance_control():
    size = 5
    edges = list(combinations(range(size), 2))
    distances = {}
    for mask in range(1 << len(edges)):
        graph = frozenset(e for bit, e in enumerate(edges) if mask & (1 << bit))
        distances[graph] = all_distances(graph, size)
    checked = 0
    max_change = 0
    for graph, distance in distances.items():
        for changed in connected_swaps(graph):
            new_distance = distances[changed]
            assert np.array_equal(distance > size, new_distance > size)
            max_change = max(max_change, int(np.max(np.abs(new_distance - distance))))
            checked += 1
    assert max_change == 1 and checked > 0
    return {"vertices": size, "host_graphs": len(distances), "directed_moves_checked": checked,
            "maximum_distance_change": max_change}


def first_arrival(hamiltonian, initial, receiver, max_order):
    amplitudes = initial
    for order in range(1, max_order + 1):
        amplitudes = hamiltonian @ amplitudes
        received = amplitudes[receiver]
        if np.any(received):
            squared = int(np.vdot(received, received).real)
            return order, squared
    raise AssertionError("Receiver remained invisible through the predicted order")


def path_controls():
    time = 1 / 8
    results = []
    for length in range(4, 9):
        size = length + 1
        seed = frozenset((i, i + 1) for i in range(length))
        receiver = slice(length, None, size)
        connected, gated_h, gated_initial = one_particle_law(seed, size, connected_swaps)
        assert len(connected) == factorial(length - 1)
        order, squared = first_arrival(gated_h, gated_initial, receiver, length)
        assert order == length and squared == 2**(length - 2)
        taylor, tail_bound = taylor_replay(gated_h, gated_initial, time)
        received = taylor[receiver]
        gated_arrival = float(np.vdot(received, received).real)
        other_method = propagate(gated_h, gated_initial, time)[receiver]
        replay_error = float(np.linalg.norm(received - other_method) / np.sqrt(gated_arrival))
        assert replay_error < 1e-8 and tail_bound < 1e-12 * np.sqrt(gated_arrival)
        # Exponential spatial weight with mu=1 and g=lambda=hbar=1.
        gated_bound = min(1.0, exp(-2 * length + 8 * time * sinh(1)))
        assert 0 < gated_arrival <= gated_bound
        neutral, neutral_h, neutral_initial = one_particle_law(seed, size, swaps)
        neutral_order, neutral_squared = first_arrival(neutral_h, neutral_initial, receiver, 2)
        assert neutral_order == 2 and neutral_squared == 1
        neutral_received = propagate(neutral_h, neutral_initial, time)[receiver]
        neutral_arrival = float(np.vdot(neutral_received, neutral_received).real)
        results.append({"length": length, "time": time, "gated_graphs": len(connected),
                        "gated_first_order": order, "gated_leading_coefficient": squared / factorial(order)**2,
                        "gated_arrival": gated_arrival, "gated_exponential_probability_bound": gated_bound,
                        "gated_relative_receiver_replay_error": replay_error, "gated_taylor_tail_bound": tail_bound,
                        "unrestricted_graphs": len(neutral), "unrestricted_first_order": neutral_order,
                        "unrestricted_leading_coefficient": neutral_squared / factorial(neutral_order)**2,
                        "unrestricted_arrival": neutral_arrival})
    return results


def gauss_charge(state):
    graph, flux, particles = state
    assert flux <= graph
    signs = (1 << particles[0]) ^ (1 << particles[1])
    for a, b in flux:
        signs ^= (1 << a) ^ (1 << b)
    return signs


def gauge_moves(state):
    graph, flux, sites = state
    for edited in swaps(graph):
        if flux <= edited:
            yield edited, flux, sites
    for species, position in enumerate(sites):
        for a, b in graph:
            if position not in (a, b):
                continue
            moved = list(sites)
            moved[species] = b if position == a else a
            yield graph, flux ^ {(a, b)}, tuple(moved)


def gauss_control():
    graph = cycle_pair()
    initial = graph, frozenset(), (0, 0)
    restored = graph, frozenset(), (4, 4)
    counts = Counter({initial: 1})
    output = []
    first_single, first_pair, first_restored = None, None, None
    assert gauss_charge(initial) == 0
    for order in range(1, 5):
        following = Counter()
        for state, count in counts.items():
            for edited in gauge_moves(state):
                assert gauss_charge(edited) == 0
                following[edited] += count
        counts = following
        single = sum(c**2 for (_, _, sites), c in counts.items() if sites[0] == 4)
        pair = sum(c**2 for (_, _, sites), c in counts.items() if sites == (4, 4))
        component_return = counts[restored]
        if single and first_single is None:
            first_single = order
        if pair and first_pair is None:
            first_pair = order
        if component_return and first_restored is None:
            first_restored = order
        output.append({"order": order, "reachable_through_exactly_this_many_moves": len(counts),
                       "single_species_squared_path_count": single, "both_species_squared_path_count": pair,
                       "paths_to_restored_graph_and_both_species": component_return})
    assert (first_single, first_pair, first_restored) == (2, 3, 4)
    assert output[-1]["paths_to_restored_graph_and_both_species"] == 8
    return {"first_single_species_arrival": first_single, "first_pair_arrival": first_pair,
            "first_restored_graph_with_pair": first_restored, "restored_graph_coefficient_t8": (8 / 24)**2,
            "orders": output}


def main():
    result = {"verdict": "builder checks pass",
              "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
              "disconnected_incidence_control": isolation_control(), "distance_change_audit": distance_control(),
              "path_scaling": path_controls(), "gauss_control": gauss_control()}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
