"""Reproduce the acquired-routing benchmark with NumPy and SciPy."""

import json
from itertools import product
from math import comb
import platform

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
import scipy
from scipy.linalg import block_diag, eigh
from scipy.sparse.linalg import LinearOperator, expm_multiply


VAC, L, R, C, D, E, F = range(7)
SITE_COUNT = 7  # Vacuum and one excitation at any of six sites.
CLOCK_DIMENSIONS = (65, 129, 257)
CLOCK_WIDTH = 0.0125
WRITE_WINDOW = (0.10, 0.38)
PROBE_WINDOW = (0.54, 0.86)
WRITER_READ, PROBE_READ = 0.46, 0.94
SHAPE_ORDER = 6
WRITE_PROBABILITY = 0.90
THETA = np.arcsin(np.sqrt(WRITE_PROBABILITY))
TRANSFER_TIME = np.pi / 2
SWAP = np.array([[0, 1], [1, 0]])


def check_parity_actuators():
    states = np.array(list(product((0, 1), repeat=12))).reshape(-1, 4, 3)
    pins, u, v = states.transpose(2, 0, 1)
    parities = u ^ v
    energy = 10 * pins.sum(axis=1) + (parities ^ np.roll(parities, -1, axis=1)).sum(axis=1)
    for cell in (0, 2):
        flipped = states.copy()
        flipped[:, cell, 1:] ^= 1
        new_pins, new_u, new_v = flipped.transpose(2, 0, 1)
        new_parities = new_u ^ new_v
        new_energy = 10 * new_pins.sum(axis=1) + (
            new_parities ^ np.roll(new_parities, -1, axis=1)
        ).sum(axis=1)
        assert_array_equal(new_parities, parities)
        assert_array_equal(new_energy, energy)
        assert_array_equal(new_u[:, 0] ^ new_u[:, 1], u[:, 0] ^ u[:, 1] ^ (cell == 0))
        assert_array_equal(new_u[:, 1] ^ new_u[:, 2], u[:, 1] ^ u[:, 2] ^ (cell == 2))
    return len(states)


def probe_action(connected):
    h = np.zeros((SITE_COUNT, SITE_COUNT))
    bond = (C, D) if connected else (E, F)
    for (a, b), strength in (((L, C), np.sqrt(3)), ((R, D), np.sqrt(3)), (bond, 2)):
        h[a, b] = h[b, a] = strength
    return TRANSFER_TIME * h


def pulse(positions, window):
    start, end = window
    phase = (positions - start) / (end - start)
    norm = (2 * SHAPE_ORDER + 1) * comb(2 * SHAPE_ORDER, SHAPE_ORDER)
    return np.where((phase > 0) & (phase < 1), (phase * (1 - phase)) ** SHAPE_ORDER, 0) * (
        norm / (end - start)
    )


class ClockedDevice:
    """Invariant block for a fixed cue and enable bit of the total Hamiltonian.

    The two-state factor is the orbit of the selected pair flip. When the
    spectator is selected both orbit states have routing bit n=0.
    """

    def __init__(self, clock_dim, cue, enabled):
        self.clock_dim = clock_dim
        self.device_dim = 2 * SITE_COUNT
        self.size = clock_dim * self.device_dim
        self.positions = np.arange(clock_dim) / clock_dim
        self.frequency = np.fft.fftfreq(clock_dim, d=1 / clock_dim).round()
        self.clock_energy = 2 * np.pi * self.frequency
        displacement = np.minimum(self.positions, 1 - self.positions)
        self.clock = np.exp(-(displacement / (2 * CLOCK_WIDTH)) ** 2)
        self.clock /= np.linalg.norm(self.clock)
        self.write = cue * THETA * np.kron(SWAP, np.eye(SITE_COUNT))
        self.probe = block_diag(probe_action(False), probe_action(enabled))
        self.write_window = pulse(self.positions, WRITE_WINDOW)
        self.probe_window = pulse(self.positions, PROBE_WINDOW)
        self.potential = (
            self.write_window[:, None, None] * self.write
            + self.probe_window[:, None, None] * self.probe
        )

    def initial_columns(self):
        columns = np.zeros((self.clock_dim, self.device_dim, 2), dtype=complex)
        columns[:, VAC, 0] = self.clock
        columns[:, L, 1] = self.clock
        return columns.reshape(self.size, 2)

    def action(self, vectors):
        reshaped = vectors.reshape(self.clock_dim, self.device_dim, -1)
        momentum = np.fft.fft(reshaped, axis=0, norm="ortho")
        kinetic = np.fft.ifft(self.clock_energy[:, None, None] * momentum, axis=0, norm="ortho")
        return (kinetic + self.potential @ reshaped).reshape(vectors.shape)

    def evolve(self, initial, duration):
        operator = LinearOperator((self.size, self.size), matvec=self.action, matmat=self.action,
                                  rmatvec=self.action, rmatmat=self.action, dtype=complex)
        return expm_multiply(-1j * duration * operator, initial, traceA=0)

    def snapshots(self):
        initial = self.initial_columns()
        # Both steps use the same operator. A snapshot leaves the state unmeasured.
        after_write = self.evolve(initial, WRITER_READ)
        final = self.evolve(after_write, PROBE_READ - WRITER_READ)
        return initial, after_write, final

    def dense_check(self, snapshots):
        modes = np.exp(2j * np.pi * self.positions[:, None] * self.frequency) / np.sqrt(self.clock_dim)
        kinetic = (modes * self.clock_energy) @ modes.conj().T
        dense = np.kron(kinetic, np.eye(self.device_dim))
        for position, local in enumerate(self.potential):
            start = position * self.device_dim
            dense[start:start + self.device_dim, start:start + self.device_dim] += local
        values, vectors = eigh(dense, check_finite=True)
        transformed = vectors.conj().T @ snapshots[0]
        errors = []
        for time, expected in zip((WRITER_READ, PROBE_READ), snapshots[1:]):
            evolved = vectors @ (np.exp(-1j * values[:, None] * time) * transformed)
            errors.append(float(np.max(np.abs(evolved - expected))))
        return max(errors)

    def clock_diagnostics(self, final):
        clock_momentum = np.fft.fft(self.clock, norm="ortho")
        weights = np.abs(clock_momentum) ** 2
        mean = float(weights @ self.clock_energy)
        spread = float(np.sqrt(weights @ (self.clock_energy - mean) ** 2))
        free = np.fft.ifft(clock_momentum * np.exp(-1j * self.clock_energy * PROBE_READ), norm="ortho")
        overlap = (free.conj() @ final.reshape(self.clock_dim, -1)).reshape(self.device_dim, 2)
        write_action_norm = float(np.linalg.norm(self.write, ord=2))
        probe_action_norm = float(np.linalg.norm(self.probe, ord=2))
        return {
            "initial_bare_energy_above_bare_ground": mean - float(self.clock_energy.min()),
            "initial_bare_energy_std": spread,
            "active_write_action_norm": write_action_norm,
            "probe_action_norm": probe_action_norm,
            "peak_write_interaction_norm": float(self.write_window.max()) * write_action_norm,
            "peak_probe_interaction_norm": float(self.probe_window.max()) * probe_action_norm,
            "final_clock_excitation_overlap_with_free": float(np.sum(np.abs(overlap[:, 1]) ** 2)),
            "final_clock_vacuum_overlap_with_free": float(np.sum(np.abs(overlap[:, 0]) ** 2)),
        }


def coherence_block(wave, kept_sites):
    """Off-diagonal routing block after tracing the clock and the other sites."""
    visible = wave[:, :, [VAC, *kept_sites]]
    block = visible[:, 0].T @ visible[:, 1].conj()
    # An excitation in the complement contributes only to the local vacuum row.
    complement = [site for site in range(1, SITE_COUNT) if site not in kept_sites]
    block[0, 0] += np.vdot(wave[:, 1, complement], wave[:, 0, complement])
    return block


def receiver_channel(wave):
    receiver_amplitude = wave[..., R, 1]
    distance = np.sum(np.abs(receiver_amplitude) ** 2)
    overlap = np.vdot(wave[..., VAC, 0], receiver_amplitude)
    # Vacuum cannot gain an excitation. The Choi overlap uses the phase -i on |R>.
    fidelity = (1 + distance + 2 * (-1j * overlap).real) / 4
    return {"receiver_distance": float(distance), "entanglement_fidelity": float(fidelity)}


def measure(clock, snapshots):
    initial, after_write, final = snapshots
    early = after_write.reshape(clock.clock_dim, 2, SITE_COUNT, 2)
    wave = final.reshape(clock.clock_dim, 2, SITE_COUNT, 2)
    p_early = np.sum(np.abs(early[:, 1, VAC, 0]) ** 2)
    p_final = np.sum(np.abs(wave[:, 1, :, 1]) ** 2)
    excit = wave[:, :, :, 1]
    distances = {
        label: float(np.linalg.svd(coherence_block(excit, sites), compute_uv=False).sum())
        for label, sites in (("routing_and_receiver", [R]), ("routing_and_endpoints", [L, R]),
                             ("routing_and_all_probe_sites", list(range(1, SITE_COUNT))))
    }
    endpoints = coherence_block(excit, [L, R])
    exchange_witness = 2 * (endpoints[1, 2] + endpoints[2, 1]).real
    energies = [np.sum(state.conj() * clock.action(state), axis=0).real for state in snapshots]
    energy_error = max(float(np.max(np.abs(energy - energies[0]))) for energy in energies[1:])
    norm_error = max(float(np.max(np.abs(state.conj().T @ state - np.eye(2)))) for state in snapshots)
    return {
        "early_selected_bit_occupancy": float(p_early),
        "final_selected_bit_occupancy": float(p_final),
        **receiver_channel(wave),
        "receiver_coherent_vs_dephased_distance": 0.0,  # Partial trace annihilates off-diagonal blocks.
        "joint_coherent_vs_dephased_distances": distances,
        "joint_endpoint_exchange_witness": float(exchange_witness),
        "max_energy_drift": energy_error,
        "max_norm_drift": norm_error,
        "clock": clock.clock_diagnostics(final),
    }


def check_dimension(dimension):
    arms = {}
    for name, cue, enabled in (("inactive_cue", 0, True), ("written_route", 1, True),
                               ("spectator_write", 1, False)):
        clock = ClockedDevice(dimension, cue, enabled)
        snapshots = clock.snapshots()
        scores = measure(clock, snapshots)
        assert scores["max_energy_drift"] < 1e-8
        assert scores["max_norm_drift"] < 1e-9
        if dimension == CLOCK_DIMENSIONS[0] and name == "written_route":
            scores["matrix_free_vs_dense_amplitude_error"] = clock.dense_check(snapshots)
            assert scores["matrix_free_vs_dense_amplitude_error"] < 1e-10
        arms[name] = scores
    return arms


def history_predictions(arms):
    active, inactive, spectator = (arms[key] for key in ("written_route", "inactive_cue", "spectator_write"))
    results = {}
    for measure_name in ("receiver_distance", "entanglement_fidelity"):
        off = inactive[measure_name]
        on = active[measure_name]
        results[measure_name] = {
            "intact_h0_h1": [off, on],
            "scrambled_h0_h1": [(off + on) / 2] * 2,
            "spectator_h0_h1": [off, spectator[measure_name]],
        }
    return results


def history_interventions(dimension, p):
    """Extra diagnostics that intervene between writer and probe."""
    with_cue = ClockedDevice(dimension, 1, True)
    without_cue = ClockedDevice(dimension, 0, True)
    written = with_cue.evolve(with_cue.initial_columns(), WRITER_READ)
    remaining = PROBE_READ - WRITER_READ
    # Flip w into the undriven sector while keeping the clock, probe and detent fixed.
    cue_cut = without_cue.evolve(written, remaining).reshape(dimension, 2, SITE_COUNT, 2)
    # Move the detent to a blank uncoupled register and restore n=0 by a swap.
    moved = np.zeros((dimension, 2, SITE_COUNT, 2, 2), dtype=complex)
    moved[:, 0] = written.reshape(dimension, 2, SITE_COUNT, 2).transpose(0, 2, 1, 3)
    erased = without_cue.evolve(moved.reshape(without_cue.size, 4), remaining)
    erased = erased.reshape(dimension, 2, SITE_COUNT, 2, 2).transpose(0, 1, 3, 2, 4)
    results = {"cue_cut_only": receiver_channel(cue_cut),
               "cue_cut_and_detent_moved_to_isolated_register": receiver_channel(erased)}
    assert_allclose(list(results["cue_cut_only"].values()), [p, (1 + 3 * p) / 4], atol=1e-6, rtol=0)
    assert_allclose(list(results["cue_cut_and_detent_moved_to_isolated_register"].values()),
                    [0, 0.25], atol=1e-6, rtol=0)
    return results


def main():
    parity_count = check_parity_actuators()
    sweeps = {dimension: check_dimension(dimension) for dimension in CLOCK_DIMENSIONS}
    arms = sweeps[CLOCK_DIMENSIONS[-1]]
    active = arms["written_route"]
    p = active["early_selected_bit_occupancy"]
    tol = 1e-6
    assert_allclose(p, WRITE_PROBABILITY, atol=tol, rtol=0)
    assert_allclose(active["final_selected_bit_occupancy"], p, atol=tol, rtol=0)
    assert_allclose(arms["spectator_write"]["early_selected_bit_occupancy"], p, atol=tol, rtol=0)
    outputs = history_predictions(arms)
    for name, ideal in (("receiver_distance", p), ("entanglement_fidelity", (1 + 3 * p) / 4)):
        zero = 0 if name == "receiver_distance" else 0.25
        assert_allclose(outputs[name]["intact_h0_h1"], [zero, ideal], atol=tol, rtol=0)
        assert_allclose(outputs[name]["scrambled_h0_h1"], (zero + ideal) / 2, atol=tol, rtol=0)
        assert_allclose(outputs[name]["spectator_h0_h1"], zero, atol=tol, rtol=0)
    coherent_magnitude = np.sqrt(p * (1 - p))
    left_amplitude = np.cos(np.sqrt(3) * TRANSFER_TIME)
    assert_allclose(list(active["joint_coherent_vs_dephased_distances"].values()),
                    [0, coherent_magnitude * abs(left_amplitude), coherent_magnitude], atol=tol, rtol=0)
    assert_allclose(active["joint_endpoint_exchange_witness"], 2 * coherent_magnitude * left_amplitude,
                    atol=tol, rtol=0)
    result = {
        "verdict": "builder checks pass",
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "parity_configurations_checked": parity_count,
        "target_write": WRITE_PROBABILITY,
        "dimensions": sweeps,
        "history_conditioned_observables_at_largest_dimension": outputs,
        "extra_history_interventions_at_largest_dimension": history_interventions(CLOCK_DIMENSIONS[-1], p),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
