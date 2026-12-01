"""Measure receiver distinguishability under a record-gated incidence rule."""

import argparse
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
from scipy import sparse
from scipy.linalg import block_diag, eigh
from scipy.sparse.linalg import expm_multiply

from incidence_locality import connected_swaps, cycle_pair, partition, site_laplacian, vertices_adjacent_to

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "record_locked_relations_20261130"))
from record_locked_relations import build_control as build_pr5_control


SIZE = 8
RECORD_EDGE = (1, 2)
FRACTIONS = np.linspace(0, 1, 17)
WRITE_TIME = np.pi / np.sqrt(2)
PROBE_TIME = np.pi / 2
SENDER = np.array([0, 1, 0, -1, 0, 0, 0, 0])
SINK = np.array([1, 0, -1, 0, 0, 0, 0, 0])


def control_moves(state, cue_edge):
    graph, cue, record = state
    # The single cue port and memory carrier are prepared on these edges.
    if (cue != record and cue_edge != RECORD_EDGE and {cue_edge, RECORD_EDGE} <= graph
            and set(cue_edge) & set(RECORD_EDGE)):
        yield (graph, record, cue), False
    if record:
        for edited in connected_swaps(graph):
            affected = {site for edge in graph - edited for site in edge}
            if RECORD_EDGE in graph & edited and set(RECORD_EDGE) <= affected:
                yield (edited, cue, record), True


def apparatus(cue_edge, cue_present):
    seed = cycle_pair()
    states = [(seed, int(cue_present), 0)]
    allowed = {}
    for state in states:
        moves = list(control_moves(state, cue_edge))
        allowed[state] = moves
        states.extend(edited for edited, _ in moves if edited not in states)
    indices = {state: i for i, state in enumerate(states)}
    control = np.zeros((len(states), len(states)))
    components = partition(vertices_adjacent_to(seed, SIZE))
    for i, state in enumerate(states):
        graph, cue, record = state
        assert cue + record == int(cue_present)
        assert partition(vertices_adjacent_to(graph, SIZE)) == components
        control[i, i] = sum(rewrite for _, rewrite in allowed[state]) - record
        for edited, _ in allowed[state]:
            control[i, indices[edited]] = -1
    assert_array_equal(control, control.T)
    matter = np.kron(control, np.eye(SIZE)) + block_diag(*(site_laplacian(state[0], SIZE) for state in states))
    remote = np.tile(np.arange(SIZE) >= 4, len(states))
    assert not np.any(matter[np.ix_(remote, ~remote)])
    return states, control, matter


def dense_evolution(hamiltonian, state, times):
    energies, modes = eigh(hamiltonian)
    phases = np.exp(-1j * np.asarray(times)[:, None] * energies)
    return (phases * (modes.conj().T @ state)) @ modes.T


def horizon_curve(times, samples):
    samples = np.asarray(samples)
    return {"readout_times": times.tolist(), "instantaneous_distances": samples.tolist(),
            "horizon_distances": np.maximum.accumulate(samples).tolist()}


def acquired_control():
    states, control, matter = apparatus((0, 1), True)
    expected_graph = (cycle_pair() - {(0, 1), (2, 3)}) | {(0, 2), (1, 3)}
    assert states[-1] == (expected_graph, 0, 1)
    assert_array_equal(control, [[0, -1, 0], [-1, 0, -1], [0, -1, 0]])
    initial_control = np.array([1, 0, 0])
    after_write = dense_evolution(control, initial_control, [WRITE_TIME])[0]
    assert_allclose(np.abs(after_write)**2, [0, 0, 1], atol=1e-13, rtol=0)
    # Exact mode reduction for the two graph-conditioned kernels.
    closed = site_laplacian(cycle_pair(), SIZE)
    opened = site_laplacian(expected_graph, SIZE)
    assert_array_equal(closed @ SENDER, 2 * SENDER)
    assert_array_equal(closed @ SINK, 2 * SINK)
    assert_array_equal(opened @ SENDER, 3 * SENDER + SINK)
    assert_array_equal(opened @ SINK, 3 * SINK + SENDER)

    receiver = np.tile(np.isin(np.arange(SIZE), (0, 2)), len(states))
    # Unnormalized integer input keeps the order checks at exact arithmetic.
    moment = np.kron(initial_control, SENDER)
    for _ in range(2):
        moment = matter @ moment
        assert_array_equal(moment[receiver], 0)
    moment = matter @ moment
    assert np.vdot(moment[receiver], moment[receiver]).real == 2

    sender = SENDER / np.sqrt(2)
    times = PROBE_TIME * FRACTIONS
    late = dense_evolution(matter, np.kron(after_write, sender), times)
    late_probability = np.sum(np.abs(late[:, receiver])**2, axis=1)
    assert late_probability[-1] > 1e-3
    continuous_time = (WRITE_TIME + PROBE_TIME) * FRACTIONS
    uninterrupted = dense_evolution(matter, np.kron(initial_control, sender), continuous_time)
    uninterrupted_probability = np.sum(np.abs(uninterrupted[:, receiver])**2, axis=1)
    assert uninterrupted_probability.max() > 1e-3

    controls = {}
    for label, edge, present in (("no_cue", (0, 1), False), ("isolated_cue", (4, 5), True)):
        other, _, hamiltonian = apparatus(edge, present)
        assert len(other) == 1 and other[0][0] == cycle_pair() and other[0][2] == 0
        assert_array_equal(hamiltonian @ SENDER, 2 * SENDER)
        controls[label] = horizon_curve(times, np.zeros(times.size))
    return {"vacuum_write_time": WRITE_TIME, "record_and_switched_graph_probability": float(abs(after_write[-1])**2),
            "cue_occupation_after_write": float(abs(after_write[0])**2),
            "first_joint_arrival_order": 3, "joint_leading_coefficient_t6": 1 / 36,
            "cross_component_distance_all_times": 0,
            "late_independent_probe": horizon_curve(times, late_probability),
            "uninterrupted_preparation": horizon_curve(continuous_time, uninterrupted_probability), **controls}


def prior_virtual_curve():
    initial_graph, graphs, neutral = build_pr5_control()
    penalties = np.array([len(initial_graph - graph) for graph in graphs])
    hamiltonian = neutral + sparse.diags(160 * np.repeat(penalties, SIZE), dtype=float, format="csr")
    initial = np.zeros(hamiltonian.shape[0])
    initial[0] = 1
    trace = float(hamiltonian.diagonal().sum())
    evolving = expm_multiply(-1j * hamiltonian, initial, start=0, stop=1, num=FRACTIONS.size, traceA=-1j * trace)
    samples = np.sum(np.abs(evolving[:, 4::SIZE])**2, axis=1)
    reference = json.loads((ROOT / "record_locked_relations_20261130" / "RESULTS.json").read_text())
    expected = reference["full_model_evolution_by_detuning"]["160"]["receiver_probability"]
    assert_allclose(samples[-1], expected, atol=1e-11, rtol=0)
    return {"record_retention_case": horizon_curve(FRACTIONS, samples),
            "frozen_graph_control": horizon_curve(FRACTIONS, np.zeros(FRACTIONS.size))}


def prior_clock_curve(path):
    spec = spec_from_file_location("pr3_acquired_routing", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    device = module.ClockedDevice(257, 1, True)
    times = module.PROBE_READ * FRACTIONS
    state = device.initial_columns()[:, 1]
    samples = [0.0]
    for step in np.diff(times):
        state = device.evolve(state, step)
        received = state.reshape(device.clock_dim, 2, module.SITE_COUNT)[:, :, module.R]
        samples.append(float(np.vdot(received, received).real))
    assert_allclose(samples[-1], 0.90, atol=1e-8, rtol=0)
    return {"source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "written_route": horizon_curve(times, samples),
            "no_cue": horizon_curve(times, np.zeros(times.size))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr3-replay", type=Path, help="Archived acquired_routing.py from PR #3")
    arguments = parser.parse_args()
    result = {"verdict": "builder checks pass", "readout_fractions": FRACTIONS.tolist(),
              "incidence_gated_routing": acquired_control(), "pr5_virtual_shortcut": prior_virtual_curve()}
    if arguments.pr3_replay:
        result["pr3_acquired_routing"] = prior_clock_curve(arguments.pr3_replay)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
