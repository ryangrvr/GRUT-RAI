"""Conserved-capacity pair registers and exact permutation reduction."""

from collections import Counter
from itertools import combinations
from math import factorial

import numpy as np
from scipy.sparse import coo_matrix, diags


EMPTY, RESERVED, ESTABLISHED, WRITTEN = range(4)
ENCOUNTER, WEDGE, CONVERSION, RECORD, PIVOT = range(5)
RATE = 1 / 8


class PairRegisters:
    def __init__(self, size):
        self.size = size
        self.pairs = tuple(combinations(range(size), 2))
        self.index = {pair: i for i, pair in enumerate(self.pairs)}
        self.blank = (EMPTY,) * len(self.pairs)

    def edge_index(self, i, j):
        return self.index[min(i, j), max(i, j)]

    def state(self, links):
        values = list(self.blank)
        for i, j, stage in links:
            values[self.edge_index(i, j)] = stage
        return tuple(values)

    def adjacency(self, stages):
        rows = [dict() for _ in range(self.size)]
        for (i, j), stage in zip(self.pairs, stages):
            if stage:
                rows[i][j] = rows[j][i] = stage
        return rows

    def moves(self, stages):
        rows = self.adjacency(stages)
        for edge, (i, j) in enumerate(self.pairs):
            stage = stages[edge]
            if stage == RESERVED or (stage == EMPTY and len(rows[i]) < 2 and len(rows[j]) < 2):
                target = stages[:edge] + (RESERVED - stage,) + stages[edge + 1:]
                yield target, ENCOUNTER
                for k in rows[i].keys() & rows[j].keys():
                    if rows[i][k] == rows[j][k] == WRITTEN:
                        yield target, WEDGE
            if stage in (RESERVED, ESTABLISHED):
                target = RESERVED + ESTABLISHED - stage
                yield stages[:edge] + (target,) + stages[edge + 1:], CONVERSION
            if stage in (ESTABLISHED, WRITTEN):
                target = ESTABLISHED + WRITTEN - stage
                yield stages[:edge] + (target,) + stages[edge + 1:], RECORD
        for k, row in enumerate(rows):
            for i, stage in row.items():
                if stage != ESTABLISHED:
                    continue
                for j, anchor in row.items():
                    if j == i or anchor < ESTABLISHED or j in rows[i] or len(rows[j]) == 2:
                        continue
                    target = list(stages)
                    target[self.edge_index(i, k)] = EMPTY
                    target[self.edge_index(i, j)] = ESTABLISHED
                    yield tuple(target), PIVOT

    def signature(self, stages):
        rows = self.adjacency(stages)
        remaining = set(range(self.size))
        components = []
        while remaining:
            seed = min(remaining)
            component = {seed}
            queue = [seed]
            while queue:
                site = queue.pop()
                new = rows[site].keys() - component
                component.update(new)
                queue.extend(new)
            remaining.difference_update(component)
            ends = [i for i in component if len(rows[i]) < 2]
            cycle = not ends
            start = seed if cycle else min(ends)
            previous, current = None, start
            colors = []
            while True:
                following = min((i for i in rows[current] if i != previous), default=None)
                if following is None:
                    break
                colors.append(rows[current][following])
                if following == start:
                    break
                previous, current = current, following
            colors = tuple(colors)
            colors = min(dihedral(colors)) if cycle else min(colors, colors[::-1])
            components.append((cycle, colors))
        return tuple(sorted(components))

    def representative(self, signature):
        start = 0
        links = []
        for cycle, colors in signature:
            size = len(colors) + int(not cycle)
            links.extend((start + i, start + (i + 1) % size, stage) for i, stage in enumerate(colors))
            start += size
        assert start == self.size
        return self.state(links)


def dihedral(colors):
    for order in (colors, colors[::-1]):
        for i in range(len(colors)):
            yield order[i:] + order[:i]


def orbit_size(signature, size):
    symmetries = 1
    for (cycle, colors), count in Counter(signature).items():
        automorphisms = sum(word == colors for word in dihedral(colors)) if cycle else (
            1 + int(bool(colors) and colors == colors[::-1]))
        symmetries *= factorial(count) * automorphisms**count
    assert factorial(size) % symmetries == 0
    return factorial(size) // symmetries


def catalog(model, *, quotient):
    keys = [model.signature(model.blank) if quotient else model.blank]
    index = {keys[0]: 0}
    coordinates = [([], []) for _ in range(5)]
    for source, key in enumerate(keys):
        state = model.representative(key) if quotient else key
        if quotient:
            assert model.signature(state) == key
        for target, term in model.moves(state):
            target_key = model.signature(target) if quotient else target
            destination = index.get(target_key)
            if destination is None:
                destination = index[target_key] = len(keys)
                keys.append(target_key)
            row, col = coordinates[term]
            row.append(destination)
            col.append(source)
    sizes = np.array([orbit_size(key, model.size) if quotient else 1 for key in keys], dtype=np.int64)
    shape = (len(keys), len(keys))
    matrices = []
    for row, col in coordinates:
        counts = coo_matrix((np.ones(len(row), dtype=np.int64), (row, col)), shape=shape).tocsr()
        weighted = counts @ diags(sizes, dtype=np.int64)
        assert (weighted != weighted.T).nnz == 0
        matrix = diags(1 / np.sqrt(sizes)) @ weighted @ diags(1 / np.sqrt(sizes))
        assert np.max(np.abs((matrix - matrix.T).data), initial=0) < 1e-12
        matrices.append(matrix.tocsr())
    return keys, index, sizes, matrices


def generator(matrices, size, *, exponent=0.5, wedge=RATE, encounter=RATE):
    coefficients = (encounter / (size - 1)**exponent, wedge, RATE, RATE, RATE)
    return -sum((coefficient * matrix for coefficient, matrix in zip(coefficients, matrices)),
                start=matrices[0] * 0)


def triangle_fractions(signatures, size):
    return np.array([sum(3 for cycle, colors in signature if cycle and colors == (WRITTEN,) * 3) / size
                     for signature in signatures])


def target_triangle(model, source, state):
    rows = model.adjacency(state)
    members = tuple(i for i, stage in rows[source].items() if stage == WRITTEN)
    if len(members) == 2 and rows[members[0]].get(members[1]) == WRITTEN:
        return members
    return ()
