"""A fixed-rate encoded Ising chain with an exponentially slow history mode."""

from math import sqrt

import numpy as np
from numpy.testing import assert_allclose


K = 1.0
FIELD = 0.5


def logical_site(operator, site, size):
    return np.kron(np.kron(np.eye(2**site), operator), np.eye(2**(size - site - 1)))


def fixed_protection():
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    y = np.array([[0, -1j], [1j, 0]])
    ratio = FIELD / K
    results = {}
    for size in (2, 4, 6, 8, 16, 32):
        normalization = sqrt((1 - ratio**2) / (1 - ratio**(2 * size)))
        exact_norm = 2 * K * normalization * ratio**size
        result = {"commutator_norm": exact_norm,
                  "time_lower_bound_for_one_percent_history_flip": .2 / exact_norm}
        if size <= 8:
            xs = [logical_site(x, i, size) for i in range(size)]
            zs = [logical_site(z, i, size) for i in range(size)]
            h = -K * sum(a @ b for a, b in zip(zs, zs[1:])) - FIELD * sum(xs)
            left = np.eye(2**size)
            psi = np.zeros_like(left)
            for i in range(size):
                psi += ratio**i * left @ zs[i]
                if i < size - 1:
                    left = left @ xs[i]
            mode = normalization * psi
            assert_allclose(mode @ mode, np.eye(2**size), atol=1e-14, rtol=0)
            commutator = h @ mode - mode @ h
            expected = 1j * exact_norm * left @ logical_site(y, size - 1, size)
            assert_allclose(commutator, expected, atol=3e-14, rtol=0)
            result["direct_matrix_residual"] = float(np.linalg.norm(commutator - expected, ord=2))
        results[size] = result
    return {"logical_Ising_coupling": K, "logical_transverse_field": FIELD,
            "probe": "normalized end-mode history operator", "sizes": results}
