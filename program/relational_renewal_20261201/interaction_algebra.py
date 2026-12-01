"""Finite matrix-factor tests of algebraically defined interaction support."""

from itertools import combinations, product
from math import sqrt

import numpy as np
from numpy.testing import assert_array_equal


def commutator(a, b):
    return a @ b - b @ a


def twirl(operator, actions):
    return sum(a @ operator @ a.conj().T for a in actions) / len(actions)


def support_test(h, site_actions):
    indices = list(combinations(range(len(site_actions)), 2))
    supports, commutator_maxima = [], []
    for i, j in indices:
        a, b = site_actions[i], site_actions[j]
        connected = h - twirl(h, a) - twirl(h, b) + twirl(twirl(h, a), b)
        averages, norms = [], []
        for u, v in product(a, b):
            derivative = commutator(commutator(h, u), v)
            averages.append(derivative @ v.conj().T @ u.conj().T)
            norms.append(np.linalg.norm(derivative, ord=2))
        assert_array_equal(connected, sum(averages) / len(averages))
        strength = float(np.linalg.norm(connected, ord=2))
        assert strength <= max(norms) + 1e-14
        supports.append(strength)
        commutator_maxima.append(float(max(norms)))
    return {"pairs": indices, "connected_generator_norms": supports,
            "max_pauli_double_commutator_norms": commutator_maxima}


def algebra_controls():
    paulis = (np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
    sites = []
    for site in range(4):
        actions = []
        for pauli in paulis:
            operator = np.array([[1]])
            for i in range(4):
                operator = np.kron(operator, pauli if i == site else paulis[0])
            actions.append(operator)
        sites.append(actions)
    local = sum(a[1] for a in sites) / 4
    z = [a[3] for a in sites]
    chain = local + sum(z[i] @ z[i + 1] for i in range(3)) / 2
    dense = local + sum(a @ b for a, b in combinations(z, 2)) / 2
    dense = dense + sum(a @ b @ c for a, b, c in combinations(z, 3)) / 8
    prepared, symmetric = support_test(chain, sites), support_test(dense, sites)
    assert_array_equal(prepared["connected_generator_norms"], [0.5, 0, 0, 0.5, 0, 0.5])
    assert_array_equal(symmetric["connected_generator_norms"], [0.75] * 6)
    return {"prepared_chain": prepared, "symmetric_dense": symmetric}


def protection_ledger(parent_result):
    spectral = parent_result["resource_controls"]["feedback_spectral_bound"]
    baseline = parent_result["resource_controls"]["seeded_pair"]["routed_with_detuning"]
    u = 8.0
    c = spectral["cross_block_norm"]
    row_budget = spectral["upper_edge_before_detuning"] + u - spectral["lower_edge_after_detuning"]
    charged_bound = spectral["all_time_charged_unwritten_probability_bound"]
    absent = 1 - baseline["target_bank_at_8"]
    actual = 1 - baseline["record_at_8"]
    bad_and_charged = baseline["target_bank_at_8"] - baseline["target_written_and_charged_at_8"]
    assert 0 <= bad_and_charged <= charged_bound and actual <= absent + charged_bound
    return {"unpenalized_spectral_budget": row_budget, "erase_coupling_norm": c,
            "sufficient_detunings_for_charged_erase_allowance": {
                allowance: row_budget + c + 2 * c / sqrt(allowance) for allowance in (0.10, 0.05, 0.01, 0.001)
            },
            "isolated_fixed_bank_erase_envelope": 4 * c**2 / (4 * c**2 + u**2),
            "certified_charged_erase_bound": charged_bound, "actual_target_erasure_at_8": actual,
            "target_bank_absence_at_8": absent, "certified_full_erasure_bound_at_8": absent + charged_bound,
            "actual_target_charged_erasure_at_8": bad_and_charged,
            "actual_uncharged_target_erasure_at_8": actual - bad_and_charged}
