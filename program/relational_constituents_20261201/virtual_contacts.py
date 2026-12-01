"""Full Schur and physical readout in a capacity-stage two-clique fixture."""

from itertools import product
from math import pi

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import block_diag, cho_factor, cho_solve, eigh, null_space

from spin_algebra import casimir_half, child_code, exchange, swap, total_singlets


STAGE_GRID = (1 / 8, 1 / 12, 1 / 16)
CONTACT_EXCHANGE = 0.5
EXCITATION_PRICE = 1.0
Z = np.diag([1, -1])
ZZ = np.kron(Z, Z)


def mixed_component(matrix):
    return float(np.trace(ZZ @ matrix).real / 4)


def contact_matrices(number, spins):
    identity = np.eye(16)
    organization = np.kron(casimir_half(4), identity) + np.kron(identity, casimir_half(4))
    h0 = spins.T @ organization @ spins
    contacts = [spins.T @ exchange(8, i, i + 4) @ spins for i in range(number)]
    spin_dim = spins.shape[1]
    graphs = list(product(range(4), repeat=number))
    index = {stages: i for i, stages in enumerate(graphs)}
    moves = np.zeros((len(graphs), len(graphs)))
    fixed_blocks = []
    for i, stages in enumerate(graphs):
        local = h0 + EXCITATION_PRICE * sum(s > 0 for s in stages) * np.eye(spin_dim)
        for j, stage in enumerate(stages):
            if stage >= 2:
                local = local + CONTACT_EXCHANGE * contacts[j]
            if stage < 3:
                next_state = stages[:j] + (stage + 1,) + stages[j + 1:]
                target = index[next_state]
                moves[i, target] = moves[target, i] = -1
        fixed_blocks.append(local)
    return block_diag(*fixed_blocks), np.kron(moves, np.eye(spin_dim))


def complementary_coordinates(spins, number):
    local = spins.T @ np.kron(child_code(), child_code())
    other = null_space(local.T)
    extra = (4**number - 1) * len(local)
    code = np.vstack((local, np.zeros((extra, 4))))
    return code, block_diag(other, np.eye(extra))


def schur_controls(number, spins):
    fixed, moving = contact_matrices(number, spins)
    code, complement = complementary_coordinates(spins, number)
    assert_allclose(fixed @ code, 0, atol=2e-14, rtol=0)
    assert_allclose(code.T @ moving @ code, 0, atol=1e-14, rtol=0)
    upper_block = complement.T @ fixed @ complement
    kinetic = complement.T @ moving @ complement
    source = complement.T @ moving @ code
    assert_allclose(source.T @ source, number * np.eye(4), atol=2e-14, rtol=0)
    factor = cho_factor(upper_block)
    column = cho_solve(factor, source)
    coefficients = {}
    for k in range(7):
        matrix = -(-1)**k * source.T @ column
        value = mixed_component(matrix)
        coefficients[k + 2] = value
        if k < 6 or number == 1:
            assert abs(value) < 1e-12
        else:
            assert value < -1e-6
        if number == 1:
            assert_allclose(matrix, np.trace(matrix) / 4 * np.eye(4), atol=1e-12, rtol=0)
        column = cho_solve(factor, kinetic @ column)
    rows = {}
    for t in STAGE_GRID:
        active = upper_block + t * kinetic
        min_energy = float(eigh(active, eigvals_only=True, subset_by_index=(0, 0))[0])
        assert min_energy >= EXCITATION_PRICE - 3 * CONTACT_EXCHANGE / 4 - 2 * number * t - 1e-13
        h_schur = -t**2 * source.T @ cho_solve(cho_factor(active), source)
        value = mixed_component(h_schur)
        if number == 1:
            assert abs(value) < 1e-13
        rows[t] = {"minimum_complement_energy": min_energy, "exact_schur_mixed_ZZ": value,
                   "mixed_ZZ_divided_by_stage_rate_to_eighth": value / t**8}
    return {"complement_dimension": upper_block.shape[0], "code_dimension": code.shape[1],
            "mixed_ZZ_Taylor_coefficients": coefficients,
            "finite_stage_rates": rows}, fixed + STAGE_GRID[0] * moving, code


def exchange_probe(spins, number, a, b):
    return np.kron(np.eye(4**number), spins.T @ swap(8, a, b) @ spins)


def mixed_spectral_rate(h, spins, number):
    # Each untouched pair conserves its swap sign. The four low levels can
    # therefore be labeled before diagonalization, even at exact degeneracy.
    spin_dim = spins.shape[1]
    z_a = -spins.T @ swap(8, 2, 3) @ spins
    z_b = -spins.T @ swap(8, 6, 7) @ spins
    identity = np.eye(spin_dim)
    ground = []
    for a, b in product((1, -1), repeat=2):
        mask = (identity + a * z_a) @ (identity + b * z_b) / 4
        values, vectors = eigh(mask)
        block = np.kron(np.eye(4**number), vectors[:, values > .5])
        restricted = block.T @ h @ block
        assert_allclose(h @ block, block @ restricted, atol=3e-14, rtol=0)
        low = eigh(restricted, eigvals_only=True, subset_by_index=(0, 1))
        assert low[0] < 0 < low[1]
        ground.append(float(low[0]))
    rate = (ground[0] - ground[1] - ground[2] + ground[3]) / 4
    return rate, ground


def full_time_readout(h, code, spins, number, time):
    values, vectors = eigh(h)
    amplitudes = (vectors.T @ code) * np.exp(-1j * time * (values - values[0]))[:, None]
    propagated = vectors @ amplitudes
    projected = code.T @ propagated
    leakage = float(np.linalg.eigvalsh(np.eye(4) - projected.conj().T @ projected)[-1])
    source = code.T @ exchange_probe(spins, number, 0, 2) @ code
    contrasts = []
    for i in (6, 7):
        detector = exchange_probe(spins, number, 4, i)
        response = propagated.conj().T @ detector @ propagated
        contrasts.append(float(np.linalg.norm(response @ source - source @ response, ord=2)))
    return {"swap_13_and_swap_14_commutator_norms": contrasts, "worst_case_code_leakage": leakage}


def virtual_contacts():
    spins = total_singlets(8)
    assert spins.shape == (256, 14)
    one, h1, code1 = schur_controls(1, spins)
    two, h2, code2 = schur_controls(2, spins)
    rate, ground = mixed_spectral_rate(h2, spins, 2)
    assert rate < -1e-11
    time = pi / (4 * abs(rate))
    control = full_time_readout(h1, code1, spins, 1, time)
    response = full_time_readout(h2, code2, spins, 2, time)
    assert max(control["swap_13_and_swap_14_commutator_norms"]) < 2e-5
    assert min(response["swap_13_and_swap_14_commutator_norms"]) > 1
    return {"one_contact": one, "two_contacts": two, "mixed_low_spectral_rate_at_t_1_over_8": rate,
            "labeled_low_levels": ground, "full_readout_time": time,
            "one_contact_full_readout": control, "two_contact_full_readout": response}
