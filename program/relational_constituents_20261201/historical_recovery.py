"""A reversible, singlet-controlled writer with the original bank mechanism."""

import numpy as np
from numpy.testing import assert_allclose
from scipy.sparse import csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply

from organization import RATE, PairRegisters, catalog, generator
from spin_algebra import casimir_half, child_code


BANK_SIZE = 16
MODES = BANK_SIZE + 1
DETUNING = 8.0
ENERGY = 4.0


def rung_link(dimension, first, second):
    link = np.zeros((dimension, dimension))
    link[first, second] = link[second, first] = 1
    return csr_matrix(link)


def bank_terms(presence):
    stages = presence.size
    bank = -sum(rung_link(MODES, i, i + 1) for i in range(1, MODES - 1))
    entrance = -rung_link(MODES, 0, 1)
    loaded = np.r_[0, np.ones(BANK_SIZE)]
    return (kron(eye(stages), bank, format="csr")
            + kron(diags(presence, dtype=float), entrance, format="csr")
            + diags(DETUNING * np.kron(1 - presence, loaded), format="csr"))


def labelled_generator(code):
    # Stages 3 and 4 are the two written contents of the same charge register.
    common = -RATE * (rung_link(5, 0, 1) + rung_link(5, 1, 2))
    spin_and_stage = kron(common, eye(16), format="csr") + kron(eye(5), csr_matrix(casimir_half(4)), format="csr")
    for h in (0, 1):
        selector = np.outer(code[:, h], code[:, h])
        spin_and_stage -= RATE * kron(rung_link(5, 2, 3 + h), csr_matrix(selector), format="csr")
    occupation = np.repeat([0, 0, 0, 1, 1], 16)
    return kron(spin_and_stage, eye(MODES), format="csr") + bank_terms(occupation)


def historical_recovery(parent):
    code = child_code()
    h = labelled_generator(code)
    pair = PairRegisters(2)
    states, _, _, matrices = catalog(pair, quotient=False)
    assert states == [(0,), (1,), (2,), (3,)]
    unlabelled = kron(generator(matrices, pair.size), eye(MODES), format="csr") + bank_terms(np.array([0, 0, 0, 1]))
    reduction_error = 0.0
    responses = {}
    for history in (0, 1):
        stages = np.eye(5)[:, (0, 1, 2, 3 + history)]
        lift = kron(kron(csr_matrix(stages), csr_matrix(code[:, history, None])), eye(MODES), format="csr")
        residual = h @ lift - lift @ unlabelled
        reduction_error = max(reduction_error, float(np.max(abs(residual.data), initial=0)))
        assert reduction_error < 4e-15
        assert_allclose((lift.T @ lift).toarray(), np.eye(4 * MODES), atol=4e-15, rtol=0)
        donor = np.eye(MODES)[:, 0]
        initial = np.kron(np.kron(np.eye(5)[:, 2], code[:, history]), donor)
        assert_allclose(np.vdot(initial, h @ initial), 0, atol=2e-14, rtol=0)
        trial = {}
        for time in (8, 12):
            propagator = -1j * time * h
            evolved = expm_multiply(propagator, initial, traceA=propagator.diagonal().sum())
            prob = abs(evolved.reshape(5, 16, MODES))**2
            assert_allclose(prob.sum(), 1, atol=4e-13, rtol=0)
            interaction = np.vdot(evolved, h @ evolved)
            assert_allclose(interaction, 0, atol=2e-13, rtol=0)
            charged_label = prob[3:, :, 1:].sum(axis=(1, 2))
            bank_energy = ENERGY * prob[:, :, 1:].sum()
            assert charged_label[1 - history] < 1e-26
            trial[time] = {"charged_label_probabilities": charged_label.tolist(),
                           "bank_bare_energy": float(bank_energy), "donor_bare_energy": float(ENERGY - bank_energy),
                           "total_energy": float(ENERGY + interaction.real)}
        responses[history] = trial
    controls = {}
    for time in (8, 12):
        scale = sum(responses[history][time]["charged_label_probabilities"][history] for history in (0, 1)) / 2
        assert scale > 0
        assert_allclose(responses[0][time]["charged_label_probabilities"][0],
                        responses[1][time]["charged_label_probabilities"][1], atol=3e-13, rtol=0)
        controls[time] = {"correct_backup": {"correct_and_charged": scale, "wrong_and_charged": 0.0},
                          "inverted_backup": {"correct_and_charged": 0.0, "wrong_and_charged": scale},
                          "mixed_backup": {"correct_and_charged": scale / 2, "wrong_and_charged": scale / 2}}
    audit = parent["renewal"]["arms"]["active"]["time_samples"]["60"]["audited_renewal"]
    blank = parent["renewal"]["arms"]["active_from_blank"]["time_samples"]["60"]["audited_renewal"]
    return {"physical_writer_and_packet_dimension": h.shape[0], "one_packet_lift_residual": reduction_error,
            "damaged_target": "established, with no written label", "responses": responses,
            "matched_two_history_controls": controls,
            "exact_lift_of_parent_renewal": {"correct_label_and_audit_at_60_written_start": audit,
                                          "correct_label_and_audit_at_60_blank_start": blank,
                                          "wrong_label_and_audit": 0.0}}
