"""Check tree-pivot schedules, resonant paths and stationary Taylor orders."""

from collections import deque
from itertools import combinations
from math import isqrt, sqrt

import numpy as np
from numpy.testing import assert_array_equal
from scipy.sparse import coo_matrix, eye, kron


def edge(i, j):
    return (min(i, j), max(i, j))


def neighbors(graph, size):
    rows = [set() for _ in range(size)]
    for i, j in graph:
        rows[i].add(j)
        rows[j].add(i)
    return rows


def path_graph(length):
    return frozenset((i, i + 1) for i in range(length))


def pivots(rows, capacity):
    for j, around_j in enumerate(rows):
        if len(around_j) >= capacity:
            continue
        for k in sorted(around_j):
            for i in sorted(rows[k] - around_j - {j}):
                yield i, k, j


def apply_layer(graph, moves, size, capacity):
    rows = neighbors(graph, size)
    support = set()
    removed, added = set(), set()
    for i, k, j in moves:
        assert len({i, k, j}) == 3
        assert not support & {i, k, j}
        assert k in rows[i] and j in rows[k] and j not in rows[i]
        assert len(rows[j]) < capacity
        support.update((i, k, j))
        removed.add(edge(i, k))
        added.add(edge(i, j))
    updated = (graph - removed) | added
    assert len(updated) == len(graph)
    assert max(map(len, neighbors(updated, size))) <= capacity
    return updated


def distances(rows, target):
    distance = [-1] * len(rows)
    distance[target] = 0
    queue = deque([target])
    while queue:
        site = queue.popleft()
        for j in rows[site]:
            if distance[j] < 0:
                distance[j] = distance[site] + 1
                queue.append(j)
    assert min(distance) >= 0
    return distance


def backbone(rows):
    dist = distances(rows, len(rows) - 1)
    chain = [0]
    while dist[chain[-1]]:
        site = chain[-1]
        chain.append(next(j for j in rows[site] if dist[j] == dist[site] - 1))
    return chain


def new_endpoint_marks(rows, chain, marked, depth):
    spine = set(chain)
    for site in chain:
        for j in rows[site] - spine:
            component = {j}
            queue = [j]
            while queue:
                next_site = queue.pop()
                new = rows[next_site] - spine - component
                queue.extend(new)
                component.update(new)
            if site in (chain[0], chain[-1]):
                marked.update(component)
            else:
                assert len(component - marked) <= depth
    assert len(marked) <= depth * (depth + 1)


def capacity_three_layers(size):
    block_width = 2 + isqrt(4 * size)
    blocks = [(first, min(first + block_width, size) - 1)
              for first in range(0, size, block_width)]
    for step in range(2, block_width):
        layer = [(left, left + step - 1, left + step)
                 for left, right in blocks if left + step <= right]
        if layer:
            yield layer
    spine = [site for left, right in blocks for site in sorted({left, right})]
    stored = None
    for center, ahead in zip(spine[1:-1], spine[2:]):
        yield [(ahead, center, 0)]
        if stored is not None:
            yield [(stored, 0, center)]
        stored = center


def capacity_four_layers(size):
    # A block has endpoints joined by one edge. Its other vertices attach
    # at the left endpoint through one root, or are absent for a size-two block.
    blocks = [(i, i + 1, None) for i in range(0, size - 1, 2)]
    while len(blocks) > 1:
        bypass_left, bypass_right, store_left, combined = [], [], [], []
        for (left, u, left_root), (v, right, _) in zip(blocks[::2], blocks[1::2]):
            bypass_left.append((left, u, v))
            bypass_right.append((right, v, left))
            if left_root is not None:
                store_left.append((left_root, left, v))
            combined.append((left, right, v))
        yield bypass_left
        yield bypass_right
        if store_left:
            yield store_left
        if len(blocks) % 2:
            combined.append(blocks[-1])
        blocks = combined
    if size % 2:
        yield [(size - 1, size - 2, 0)]


def schedule_result(length, capacity, layers):
    size = length + 1
    graph = path_graph(length)
    marked = set()
    profile = [length]
    peak_degree = 2
    for depth, layer in enumerate(layers, 1):
        graph = apply_layer(graph, layer, size, capacity)
        rows = neighbors(graph, size)
        chain = backbone(rows)
        profile.append(len(chain) - 1)
        assert profile[-2] <= 2 * profile[-1]
        peak_degree = max(peak_degree, max(map(len, rows)))
        if capacity == 3:
            new_endpoint_marks(rows, chain, marked, depth)
    assert (0, length) in graph
    depth = len(profile) - 1
    if capacity == 3:
        assert len(marked) == size - 2
        assert depth * (depth + 1) >= size - 2
    else:
        assert depth >= (length - 1).bit_length()
    return {"depth": depth, "peak_degree": peak_degree}


def small_minimum(length, capacity):
    size = length + 1
    start = path_graph(length)
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        graph, depth = queue.popleft()
        if (0, length) in graph:
            return depth
        moves = list(pivots(neighbors(graph, size), capacity))
        for count in range(1, size // 3 + 1):
            for layer in combinations(moves, count):
                if len(set().union(*map(set, layer))) != 3 * count:
                    continue
                updated = apply_layer(graph, layer, size, capacity)
                if updated not in seen:
                    seen.add(updated)
                    queue.append((updated, depth + 1))
    return None


def energy_control(length):
    graph = path_graph(length)
    energies = [2]
    moves = []
    for j in range(2, length + 1):
        rows = neighbors(graph, length + 1)
        predicted_delta = 2 * (len(rows[j]) - len(rows[j - 1]) + 1)
        move = (0, j - 1, j)
        moves.append(move)
        graph = apply_layer(graph, [move], length + 1, 3)
        degrees = [len(row) for row in neighbors(graph, length + 1)]
        energy = sum((d - 2)**2 for d in degrees)
        assert energy == energies[-1] + predicted_delta
        assert energy == 2 + 2 * degrees.count(3) + 6 * degrees.count(4)
        energies.append(energy)
    assert (0, length) in graph
    assert energies == [2] + [4] * (length - 2) + [2]
    return {"depth": len(moves), "peak_energy_above_path_over_U": max(energies) - 2,
            "resonant_steps": energies.count(4) - 1}


def tree_basis(length, capacity):
    size = length + 1
    start = path_graph(length)
    hosts, indexes = [start], {start: 0}
    sources, targets = [], []
    for source, graph in enumerate(hosts):
        for i, k, j in pivots(neighbors(graph, size), capacity):
            changed = (graph - {edge(i, k)}) | {edge(i, j)}
            if changed not in indexes:
                indexes[changed] = len(hosts)
                hosts.append(changed)
            sources.append(source)
            targets.append(indexes[changed])
    shape = (len(hosts),) * 2
    adjacency = coo_matrix((np.ones(len(sources), dtype=np.int64), (sources, targets)), shape=shape).tocsr()
    assert (adjacency != adjacency.T).nnz == 0
    assert np.all(adjacency.data == 1)
    return hosts, adjacency


def stationary_control(length, capacity):
    size = length + 1
    hosts, pivot_graph = tree_basis(length, capacity)
    sources, targets, distance = [], [], []
    for index, graph in enumerate(hosts):
        for i, j in graph:
            a, b = size * index + i, size * index + j
            sources.extend((a, b))
            targets.extend((b, a))
        distance.extend(distances(neighbors(graph, size), length))
    dimension = len(hosts) * size
    hop = coo_matrix((np.ones(len(sources), dtype=np.int64), (sources, targets)),
                     shape=(dimension, dimension))
    h = -hop.tocsr() - kron(pivot_graph, eye(size, dtype=np.int64), format="csr")
    initial = np.zeros(dimension, dtype=np.int64)
    initial[0] = 1
    column = initial
    for order in range(1, length + 1):
        column = h @ column
        if order < length:
            assert_array_equal(column[length::size], 0)
        else:
            assert abs(column[length]) >= 1
    # Norm bound on the generator of the inverse-distance moment, at unit
    # couplings. The absolute row sum bounds the Hermitian operator norm.
    h_entries = h.tocoo()
    weight = np.asarray(distance) + 1
    left, right = weight[h_entries.row], weight[h_entries.col]
    assert np.max(np.abs(left - right)) == 1
    values = np.abs(h_entries.data) * np.abs(left - right) / np.sqrt(left * right)
    row_bound = float(np.bincount(h_entries.row, weights=values, minlength=dimension).max())
    uniform_bound = sqrt(2) * (3 * capacity * (capacity - 1) + capacity)
    assert row_bound <= uniform_bound
    return {"states": dimension, "arrival_order": length, "moment_growth_row_bound": row_bound,
            "moment_growth_uniform_bound": uniform_bound}


def run():
    lengths = sorted({2**m for m in range(1, 11)} | {3, 5, 15, 61})
    schedules = {length: {"Q3": schedule_result(length, 3, capacity_three_layers(length + 1)),
                          "Q4": schedule_result(length, 4, capacity_four_layers(length + 1))}
                 for length in lengths}
    small = {length: {q: small_minimum(length, q) for q in (2, 3, 4)} for length in range(1, 7)}
    assert [row[2] for row in small.values()] == [0, 1, 2, None, None, None]
    for length, row in small.items():
        assert row[3] * (row[3] + 1) >= length - 1
        assert row[4] >= (length - 1).bit_length()
    return {"scheduled_upper_bounds": schedules, "exact_small_minima": small,
            "resonant_connector": {length: energy_control(length) for length in (4, 16, 64, 1024)},
            "stationary": {q: {length: stationary_control(length, q) for length in (3, 4, 5)}
                           for q in (2, 3, 4)}}
