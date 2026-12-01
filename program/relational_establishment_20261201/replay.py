"""Replay merger, assembly, probe access, and a microscopic pair process."""

import json
from math import comb, factorial, pi, sqrt
import platform

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
import scipy
from scipy.linalg import expm
from scipy.sparse import coo_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply

from organization import (
    CONVERSION, ENCOUNTER, ESTABLISHED, RATE, RESERVED, WRITTEN,
    PairRegisters, catalog, generator, target_triangle, triangle_fractions,
)


ASSEMBLY_STEPS = 129
ASSEMBLY_END = 8 / RATE
READOUT_HORIZON = pi / 3


def basis(dimension, index):
    vector = np.zeros(dimension)
    vector[index] = 1
    return vector


def evolve(h, initial, end, steps):
    amplitudes = expm_multiply(-1j * h, initial, start=0, stop=end, num=steps,
                               traceA=-1j * h.diagonal().sum())
    assert_allclose((abs(amplitudes)**2).sum(axis=1), 1, atol=3e-12, rtol=0)
    return amplitudes


def formation_statistics(h, fractions):
    vector = basis(h.shape[0], 0)
    states = evolve(h, vector, ASSEMBLY_END, ASSEMBLY_STEPS)
    history = abs(states)**2 @ fractions
    first_max = int(np.argmax(history))
    return {"at_scaled_time_3": float(history[48]), "max_on_grid": float(history[first_max]),
            "max_scaled_time": first_max / 16, "triangle_fraction_curve": history.tolist()}


def triangle_coefficient(h, fractions, size, wedge):
    column = basis(h.shape[0], 0)
    for order in range(1, 10):
        column = h @ column
        value = float(abs(column)**2 @ fractions) / factorial(order)**2
        if order < 9:
            assert value == 0
    weak = RATE / sqrt(size - 1)
    single = RATE**6 * (weak**3 / 216 + weak**2 * wedge / 6048)
    expected = comb(size - 1, 2) * single**2
    assert_allclose(value, expected, rtol=1e-12, atol=0)
    return expected


def assembly():
    data = {}
    for size in range(3, 9):
        model = PairRegisters(size)
        signatures, _, orbits, matrices = catalog(model, quotient=True)
        fractions = triangle_fractions(signatures, size)
        h = generator(matrices, size)
        result = formation_statistics(h, fractions)
        assert result["max_on_grid"] > 0
        no_wedge = generator(matrices, size, wedge=0)
        no_encounters = generator(matrices, size, encounter=0)
        assert_array_equal(no_encounters @ basis(len(signatures), 0), 0)
        control = formation_statistics(no_wedge, fractions)
        measures = {"permutation_orbits": len(orbits), "labelled_states": int(sum(orbits)),
                    "baseline": result, "no_wedge_assistance": control,
                    "one_over_n_encounters": formation_statistics(generator(matrices, size, exponent=1), fractions)}
        if size in (3, 4, 5):
            measures["leading_probability_coefficient"] = triangle_coefficient(h, fractions, size, RATE)
            measures["no_wedge_leading_coefficient"] = triangle_coefficient(no_wedge, fractions, size, 0)
        if size == 4:
            states, _, _, full = catalog(model, quotient=False)
            assert len(states) == sum(orbits)
            all_fractions = triangle_fractions([model.signature(state) for state in states], size)
            paired = formation_statistics(generator(full, size), all_fractions)
            assert_allclose(paired["triangle_fraction_curve"], result["triangle_fraction_curve"],
                            rtol=0, atol=1e-12)
        data[size] = measures
    return data


def dimers_and_witness():
    model = PairRegisters(4)
    states, index, _, matrices = catalog(model, quotient=False)
    h = generator(matrices, model.size)
    initial = model.state([(0, 1, WRITTEN), (2, 3, WRITTEN)])
    vector = basis(len(states), index[initial])
    masks = [model.signature(state) == ((False, (WRITTEN,) * 3),) for state in states]
    history = abs(evolve(h, vector, ASSEMBLY_END, ASSEMBLY_STEPS))**2
    probability = history[:, masks].sum(axis=1)
    found = int(np.argmax(probability))
    assert probability[found] > 0
    written_wedge = model.state([(0, 1, WRITTEN), (1, 2, WRITTEN)])
    erased_wedge = model.state([(0, 1, ESTABLISHED), (1, 2, ESTABLISHED)])
    values = []
    for state in (written_wedge, erased_wedge):
        next_state = list(state)
        next_state[model.edge_index(0, 2)] = RESERVED
        values.append(float(-h[index[tuple(next_state)], index[state]]))
    assert_allclose(values, [RATE / sqrt(3) + RATE, RATE / sqrt(3)], rtol=0, atol=1e-15)
    return {"written_four_site_path_max": float(probability[found]), "max_scaled_time": found / 16,
            "at_scaled_time_3": float(probability[48]), "closure_matrix_element_written": values[0],
            "closure_matrix_element_erased": values[1]}


def probe_hamiltonian(h, model, stages, probe):
    sources, destinations, entries = [], [], []
    for graph, state in enumerate(stages):
        minimum = WRITTEN if probe == "record" else ESTABLISHED
        for (left, right), stage in zip(model.pairs, state):
            if stage < minimum:
                continue
            i, j = model.size * graph + left, model.size * graph + right
            sources.extend([i, j])
            destinations.extend([j, i])
            entries.extend([-1.0, -1.0])
            if probe == "record":
                sources.extend([i, j])
                destinations.extend([i, j])
                entries.extend([1.0, 1.0])
    dimension = model.size * len(stages)
    probe_block = coo_matrix((entries, (destinations, sources)), shape=(dimension, dimension)).tocsr()
    result = kron(h, eye(model.size), format="csr") + probe_block
    assert (result != result.T).nnz == 0
    return result


def transition_orders(h, size, reference, probe):
    # Leading Taylor words contain only off-diagonal steps. These have a
    # common sign, so the support graph gives the exact first order.
    support = h.copy()
    support.setdiag(0)
    support.eliminate_zeros()
    assert np.max(support.data) < 0
    support = support.astype(bool)
    vector = basis(h.shape[0], size * reference).astype(bool)
    first_order, restored_order = None, None
    for order in range(1, 14):
        vector = support @ vector
        if first_order is None and np.any(vector.reshape(-1, size)[:, 3:]):
            first_order = order
        if restored_order is None and np.any(vector.reshape(-1, size)[reference, 3:]):
            restored_order = order
    assert (first_order, restored_order) == ((7, 13) if probe == "record" else (6, 11))
    return [first_order, restored_order]


def sampled_distances(h, size, state, source):
    inputs = np.kron(state, basis(size, source))
    history = evolve(h, inputs, 3 * READOUT_HORIZON, 97)
    return (abs(history)**2).reshape(len(history), -1, size)


def no_selection_readout(h, model, states, formed):
    inputs = np.kron(formed[:, None], np.eye(model.size))
    terminal = expm_multiply(-1j * h * READOUT_HORIZON, inputs,
                            traceA=-1j * h.diagonal().sum() * READOUT_HORIZON)
    values = []
    for source in range(model.size):
        complete, internal, exterior = 0.0, 0.0, 0.0
        probabilities = abs(terminal[:, source].reshape(-1, model.size))**2
        for graph, state in enumerate(states):
            partners = target_triangle(model, source, state)
            if not partners:
                continue
            positions = probabilities[graph]
            complete += positions.sum()
            internal += positions[list(partners)].sum()
            exterior += sum(positions[i] for i in range(model.size) if i not in (*partners, source))
        assert 0 <= internal + exterior <= complete <= 1
        values.append([complete, internal, exterior])
    assert_allclose(values, np.broadcast_to(values[0], (model.size, 3)), atol=3e-12, rtol=0)
    return dict(zip(("complete_resolved_triangle", "triangle_and_partner_arrival", "triangle_and_exterior_arrival"),
                    np.asarray(values).mean(axis=0).tolist()))


def probe_assays(assembly_data):
    model = PairRegisters(5)
    states, index, _, matrices = catalog(model, quotient=False)
    h = generator(matrices, model.size)
    triangle = [(i, j, WRITTEN) for i, j in ((0, 1), (0, 2), (1, 2))]
    reference = index[model.state(triangle)]
    erased = index[model.state([(i, j, ESTABLISHED) for i, j, _ in triangle])]
    formation_time = assembly_data[5]["baseline"]["max_scaled_time"] / RATE
    formed = expm_multiply(-1j * h * formation_time, basis(len(states), 0), traceA=0)
    assert_allclose(sum(abs(formed[i])**2 for i, state in enumerate(states) if target_triangle(model, 0, state)),
                    assembly_data[5]["baseline"]["max_on_grid"], atol=1e-12, rtol=0)
    retention = [all(state[model.edge_index(i, j)] == stage for i, j, stage in triangle) for state in states]
    times = np.linspace(0, 3 * READOUT_HORIZON, 97)
    v = 3 * (RATE / sqrt(model.size - 1) + 3 * RATE) + 2 * RATE
    a = RATE * sqrt(3 * (model.size - 3) / (model.size - 1))
    bound = np.minimum(1.0, (a * v**3 * times**4 / factorial(4))**2)
    results = {}
    for probe in ("record", "bond"):
        joint = probe_hamiltonian(h, model, states, probe)
        recorded = sampled_distances(joint, model.size, basis(len(states), reference), 0)
        with_erasure = sampled_distances(joint, model.size, basis(len(states), erased), 0)
        vacant = sampled_distances(joint, model.size, basis(len(states), 0), 0)
        internal = recorded[:, :, 1:3].sum(axis=(1, 2))
        exterior = recorded[:, :, 3:].sum(axis=(1, 2))
        surviving = recorded[:, retention, :].sum(axis=(1, 2))
        assert np.all(surviving + 2e-12 >= 1 - 3 * RATE**2 * times**2)
        assert np.all(exterior <= bound + 2e-12)
        assert internal[:33].max() > 0.80 and exterior[:33].max() < 0.01
        results[probe] = {
            "internal_first_horizon": float(internal[:33].max()),
            "exterior_first_horizon": float(exterior[:33].max()),
            "exterior_three_horizons": float(exterior.max()),
            "erased_record_internal_first_horizon": float(with_erasure[:33, :, 1:3].sum(axis=(1, 2)).max()),
            "all_free_internal_first_horizon": float(vacant[:33, :, 1:3].sum(axis=(1, 2)).max()),
            "all_free_exterior_first_horizon": float(vacant[:33, :, 3:].sum(axis=(1, 2)).max()),
            "minimum_record_retention_three_horizons": float(surviving.min()),
            "first_and_restored_exterior_orders": transition_orders(joint, model.size, reference, probe),
            "unselected_uniform_source": no_selection_readout(joint, model, states, formed),
        }
    return {"organization_states": len(states), "states_per_probe": len(states) * model.size,
            "exterior_bound_at_first_horizon": float(bound[32]), "results": results}


def remote_path_control():
    result = {}
    for length in (4, 8, 16, 32, 64, 128):
        model = PairRegisters(length + 1)
        path = model.state([(i, i + 1, WRITTEN) for i in range(length)])
        breach = model.edge_index(0, length)
        reserved = path[:breach] + (RESERVED,) + path[breach + 1:]
        established = path[:breach] + (ESTABLISHED,) + path[breach + 1:]
        assert [kind for changed, kind in model.moves(path) if changed == reserved] == [ENCOUNTER]
        assert [kind for changed, kind in model.moves(reserved) if changed == established] == [CONVERSION]
        assert not any(changed == established for changed, _ in model.moves(path))
        result[length] = {"arrival_order": 3, "magnitude_of_taylor_amplitude_coefficient": RATE**2 / (6 * sqrt(length))}
    return result


def microscopic_pair_check():
    results = {}
    for detuning in (4, 8, 16):
        time = pi * detuning / 2
        trials = {}
        for left in range(3):
            for right in range(3):
                leg = sqrt(left * (left - 1) * right * (right - 1)) / 2
                h = np.array([[0, 0, leg], [0, 0, leg], [leg, leg, detuning]])
                output = abs(expm(-1j * time * h) @ basis(3, 0))**2
                if left < 2 or right < 2:
                    assert_array_equal(output, [1, 0, 0])
                else:
                    gap = sqrt(detuning**2 + 8)
                    bright_amplitude = np.exp(-1j * time * detuning / 2) * (
                        np.cos(gap * time / 2) + 1j * detuning / gap * np.sin(gap * time / 2))
                    assert_allclose(output[1], abs((bright_amplitude - 1) / 2)**2, atol=1e-13, rtol=0)
                    assert output[2] <= 4 / (detuning**2 + 8) + 1e-13
                trials[f"{left},{right}"] = {"receiver": float(output[1]), "intermediate": float(output[2])}
        results[detuning] = trials
    return results


def main():
    organization = assembly()
    data = {"software": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
            "assembly": organization, "merger_and_history": dimers_and_witness(),
            "probes": probe_assays(organization), "remote_path": remote_path_control(),
            "cooperative_threshold": microscopic_pair_check()}
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
