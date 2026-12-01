"""Physical spin swaps, singlet subspaces, and partition observability."""

from itertools import combinations
from math import sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import null_space


def swap(size, i, j):
    labels = np.arange(2**size)
    mask_i, mask_j = 1 << (size - i - 1), 1 << (size - j - 1)
    differing = ((labels & mask_i) != 0) ^ ((labels & mask_j) != 0)
    return np.eye(labels.size)[labels ^ (differing * (mask_i | mask_j))]


def exchange(size, i, j):
    return swap(size, i, j) / 2 - np.eye(2**size) / 4


def casimir_half(size):
    identity = np.eye(2**size)
    return 3 * size / 8 * identity + sum(exchange(size, i, j) for i, j in combinations(range(size), 2))


def child_code():
    # This is the same singlet-pair / triplet-pair convention as the V1 replay.
    basis = np.eye(4)
    s = (basis[:, 1] - basis[:, 2]) / sqrt(2)
    t0 = (basis[:, 1] + basis[:, 2]) / sqrt(2)
    left = np.kron(s, s)
    right = (np.kron(basis[:, 0], basis[:, 3]) + np.kron(basis[:, 3], basis[:, 0]) - np.kron(t0, t0)) / sqrt(3)
    return np.column_stack((left, right))


def total_singlets(size):
    labels = [i for i in range(2**size) if i.bit_count() == size // 2]
    targets = {x: i for i, x in enumerate(l for l in range(2**size) if l.bit_count() == size // 2 - 1)}
    raising = np.zeros((len(targets), len(labels)))
    for column, label in enumerate(labels):
        for i in range(size):
            if label & (1 << i):
                raising[targets[label ^ (1 << i)], column] = 1
    zero = null_space(raising)
    embedded = np.zeros((2**size, zero.shape[1]))
    embedded[labels, :] = zero
    return embedded


def labelled_product_code(left):
    right = [i for i in range(8) if i not in left]
    product = np.kron(child_code(), child_code()).reshape((2,) * 8 + (4,))
    new_order = tuple(np.argsort(list(left) + right)) + (8,)
    return product.transpose(new_order).reshape(256, 4)


def partition_observability():
    code = child_code()
    energy = casimir_half(4)
    assert_allclose(energy @ code, 0, atol=2e-14, rtol=0)
    levels = np.linalg.eigvalsh(energy)
    assert_allclose(levels, [0] * 2 + [1] * 9 + [3] * 5, atol=1e-14, rtol=0)
    z = -code.T @ swap(4, 0, 1) @ code
    x = 2 / sqrt(3) * (code.T @ swap(4, 0, 2) @ code - z / 2)
    assert_allclose(z @ x + x @ z, 0, atol=1e-14, rtol=0)
    assert_allclose(z @ z, np.eye(2), atol=1e-14, rtol=0)
    assert_allclose(x @ x, np.eye(2), atol=1e-14, rtol=0)
    base = (0, 1, 2, 3)
    reference = labelled_product_code(base)
    global_code = total_singlets(8)
    assert global_code.shape[1] == 14
    frame = np.zeros((256, 256))
    separation = {}
    for others in combinations(range(1, 8), 3):
        block = (0, *others)
        state = labelled_product_code(block)
        frame += state @ state.T
        count = len(set(base) & set(block))
        if count == 4:
            continue
        group = max(count, 4 - count)
        singular = np.linalg.svd(reference.T @ state, compute_uv=False)
        singular[np.abs(singular - 1) < 2e-14] = 1
        distance = float(np.sqrt(np.maximum(0, 1 - singular**2)).sum() / 4)
        assert distance < 1 - 1e-13
        if group not in separation:
            separation[group] = {"principal_cosines": singular.tolist(),
                                 "intersection_dimension": int(np.count_nonzero(singular == 1)),
                                 "spin_only_trace_distance": distance,
                                 "with_orthogonal_occupation_record": 1.0}
        else:
            assert_allclose(singular, separation[group]["principal_cosines"], atol=1e-14, rtol=0)
    residual = float(np.linalg.norm(frame - 10 * global_code @ global_code.T, ord=2))
    assert residual < 2e-13
    return {"isolated_clique_energy_multiplicities": {"0": 2, "1": 9, "3": 5},
            "number_of_partitions": 35, "total_singlet_dimension": 14,
            "projector_sum_multiplier_on_total_singlet": 10, "projector_sum_residual": residual,
            "alternative_partitions": separation, "physical_logical_Z": z.tolist(), "physical_logical_X": x.tolist()}
