"""Reproduce the three finite controls for conserved endpoint capacity."""

from itertools import combinations
import json
import platform

import numpy as np
from numpy.testing import assert_allclose
import scipy
from scipy import sparse
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply


def vertices_adjacent_to(graph, node_count):
    neighbors = [set() for _ in range(node_count)]
    for left, right in graph:
        neighbors[left].add(right)
        neighbors[right].add(left)
    return neighbors


def hosts_with_capacity(node_count, capacity):
    possible = list(combinations(range(node_count), 2))
    for size in range(node_count * capacity // 2 + 1):
        for edges in combinations(possible, size):
            neighbors = vertices_adjacent_to(edges, node_count)
            if all(len(row) <= capacity for row in neighbors):
                yield frozenset(edges)


def microscopic_capacity_control():
    hosts = list(hosts_with_capacity(4, 1))
    assert [len(host) for host in hosts] == [0] + [1] * 6 + [2] * 3
    host_index = {host: index for index, host in enumerate(hosts)}
    # In C_i=1 the free occupation of each vertex is determined by the host.
    free_energy = np.diag([4 - 2 * len(host) for host in hosts]).astype(float)
    flips = np.zeros_like(free_energy)
    for i, host in enumerate(hosts):
        for edge in host:
            j = host_index[host - {edge}]
            flips[i, j] = flips[j, i] = 1
    spectrum = []
    for kappa in (0.08, 0.04, 0.02, 0.01):
        eigenvalues = np.linalg.eigvalsh(free_energy - kappa * flips)
        assert_allclose(eigenvalues[1], eigenvalues[2], atol=1e-13, rtol=0)
        assert eigenvalues[0] < eigenvalues[1] and eigenvalues[3] > 1
        splitting = eigenvalues[1] - eigenvalues[0]
        spectrum.append({"kappa": kappa, "splitting": splitting, "splitting_over_kappa4": splitting / kappa**4})
    assert_allclose(spectrum[-1]["splitting_over_kappa4"], 0.75, atol=1e-3, rtol=0)
    return {"dimension": len(hosts), "target_scaled_splitting": 0.75, "spectrum": spectrum}


def swaps(graph):
    for first, second in combinations(sorted(graph), 2):
        a, b = first
        c, d = second
        if len({a, b, c, d}) != 4:
            continue
        for x, y in ((c, d), (d, c)):
            new_edges = {tuple(sorted((a, x))), tuple(sorted((b, y)))}
            if new_edges.isdisjoint(graph):
                yield (graph - {first, second}) | new_edges


def rewiring_laplacian(seed, moves=swaps):
    hosts = [seed]
    index = {seed: 0}
    source_indices, target_indices = [], []
    for i, graph in enumerate(hosts):
        for target in moves(graph):
            if target not in index:
                index[target] = len(hosts)
                hosts.append(target)
            source_indices.append(i)
            target_indices.append(index[target])
    shape = (len(hosts), len(hosts))
    adjacency = sparse.csr_matrix((np.ones(len(source_indices)), (source_indices, target_indices)), shape=shape)
    assert (adjacency != adjacency.T).nnz == 0
    assert np.all(adjacency.data == 1)
    return hosts, sparse.diags(np.asarray(adjacency.sum(axis=1)).ravel()) - adjacency


def site_laplacian(graph, node_count):
    matrix = np.zeros((node_count, node_count))
    for left, right in graph:
        matrix[left, right] = matrix[right, left] = -1
        matrix[left, left] += 1
        matrix[right, right] += 1
    return matrix


def transport_control():
    node_count, receiver = 8, 4
    ring = frozenset(tuple(sorted((i, (i + 1) % node_count))) for i in range(node_count))
    hosts, graph_laplacian = rewiring_laplacian(ring)
    # The class count is C8, C3 + C5, or C4 + C4 on distinguishable registers.
    assert len(hosts) == 2520 + 672 + 315
    particle = sparse.block_diag([site_laplacian(graph, node_count) for graph in hosts], format="csr")
    hamiltonian = sparse.kron(graph_laplacian, sparse.eye(node_count), format="csr") + particle
    assert (hamiltonian != hamiltonian.T).nnz == 0
    uniform_residual = float(np.max(np.abs(hamiltonian @ np.ones(hamiltonian.shape[0]))))
    assert uniform_residual == 0

    initial = np.zeros(hamiltonian.shape[0])
    initial[0] = 1
    receiver_entries = slice(receiver, None, node_count)
    first = hamiltonian @ initial
    assert np.count_nonzero(first[receiver_entries]) == 0
    second = (hamiltonian @ first)[receiver_entries]
    assert np.count_nonzero(second) == 4
    coefficient = np.vdot(second, second).real / 4
    assert coefficient == 1

    frozen = site_laplacian(ring, node_count)
    fixed_state = initial[:node_count]
    for _ in range(3):
        fixed_state = frozen @ fixed_state
        assert fixed_state[receiver] == 0
    frozen_coefficient = (float((frozen @ fixed_state)[receiver]) / 24) ** 2
    assert_allclose(frozen_coefficient, 1 / 144, atol=1e-17, rtol=0)

    trace = float(hamiltonian.diagonal().sum())
    samples = []
    for time in (0.002, 0.005, 0.01):
        evolved = expm_multiply(-1j * time * hamiltonian, initial, traceA=-1j * time * trace)
        assert_allclose(np.vdot(evolved, evolved).real, 1, atol=1e-12, rtol=0)
        probability = float(np.sum(np.abs(evolved[receiver_entries]) ** 2))
        frozen_probability = float(abs(expm(-1j * time * frozen)[receiver, 0]) ** 2)
        samples.append({"t": time, "p_dynamic": probability, "p_frozen": frozen_probability,
                        "p_dynamic_over_t4": probability / time**4, "p_frozen_over_t8": frozen_probability / time**8})
    assert_allclose(samples[0]["p_dynamic_over_t4"], coefficient, atol=0, rtol=0.002)
    assert_allclose(samples[0]["p_frozen_over_t8"], frozen_coefficient, atol=0, rtol=0.002)
    return {"host_count": len(hosts), "dimension": int(hamiltonian.shape[0]),
            "uniform_ground_residual": uniform_residual, "dynamic_leading_t4_coefficient": coefficient,
            "frozen_leading_t8_coefficient": frozen_coefficient, "samples": samples}


def partition(neighbors):
    remaining = set(range(len(neighbors)))
    parts = set()
    while remaining:
        component = [remaining.pop()]
        for site in component:
            adjacent = neighbors[site] & remaining
            remaining -= adjacent
            component.extend(adjacent)
        parts.add(frozenset(component))
    return frozenset(parts)


def path_constraint_control():
    node_count, capacity = 5, 2
    tests, host_count, empty_moves = 0, 0, 0
    for graph in hosts_with_capacity(node_count, capacity):
        host_count += 1
        neighbors = vertices_adjacent_to(graph, node_count)
        before = partition(neighbors)
        for edge in combinations(range(node_count), 2):
            left, right = edge
            if not neighbors[left].intersection(neighbors[right]):
                continue
            if edge not in graph and max(len(neighbors[left]), len(neighbors[right])) >= capacity:
                continue
            target = graph ^ {edge}
            assert partition(vertices_adjacent_to(target, node_count)) == before
            tests += 1
            empty_moves += not graph
    assert empty_moves == 0 and tests > 0
    return {"capacity": capacity, "vertex_count": node_count, "hosts_checked": host_count,
            "legal_directed_toggles_checked": tests, "outgoing_empty_graph_toggles": empty_moves}


def main():
    print(json.dumps({
        "verdict": "builder checks pass",
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "microscopic_capacity": microscopic_capacity_control(),
        "neutral_transport": transport_control(),
        "hard_path_constraint": path_constraint_control(),
    }, indent=2))


if __name__ == "__main__":
    main()
