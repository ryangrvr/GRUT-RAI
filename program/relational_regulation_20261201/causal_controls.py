"""Collective receivers and saturation tests on the parent generator."""

from math import asin, factorial, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
from scipy.linalg import expm

from organization import EMPTY, ENCOUNTER, RATE, WRITTEN, PairRegisters, catalog, generator
from replay import READOUT_HORIZON, basis, evolve, probe_hamiltonian


def collective_receiver():
    trials = {}
    for destinations in (4, 16, 64):
        h = np.zeros((destinations + 1, destinations + 1))
        h[0, 1:] = h[1:, 0] = -1 / sqrt(destinations)
        state = expm(-1j * pi / 4 * h) @ basis(len(h), 0)
        receivers = {}
        for count in sorted({1, 4, destinations}):
            vector = state[1:count + 1]
            probability = float(np.vdot(vector, vector).real)
            difference = np.zeros((count + 1, count + 1), dtype=complex)
            difference[0, 0] = -probability
            difference[1:, 1:] = np.outer(vector, vector.conj())
            distance = float(abs(np.linalg.eigvalsh(difference)).sum() / 2)
            assert_allclose(distance, count / (2 * destinations), atol=2e-15, rtol=0)
            threshold = 0.25 * destinations / count
            receivers[count] = {"trace_distance": distance,
                                "time_to_quarter": asin(sqrt(threshold)) if threshold <= 1 else None}
        trials[destinations] = receivers
    return trials


def partition(model, stages):
    adjacency = model.adjacency(stages)
    unseen = set(range(model.size))
    groups = []
    while unseen:
        component = {min(unseen)}
        stack = list(component)
        while stack:
            site = stack.pop()
            fresh = adjacency[site].keys() - component
            component.update(fresh)
            stack.extend(fresh)
        unseen.difference_update(component)
        groups.append(frozenset(component))
    return tuple(groups)


def incidence_control(model, states):
    checked = 0
    for state in states:
        groups = partition(model, state)
        for target, kind in model.moves(state):
            if kind == ENCOUNTER:
                continue
            assert partition(model, target) == groups
            checked += 1
    return checked


def first_probe_order(h, size, initial, cut):
    support = h.copy()
    support.setdiag(0)
    support.eliminate_zeros()
    assert support.data.max() < 0
    support = support.astype(bool)
    vector = initial.astype(bool)
    for order in range(1, 9):
        vector = support @ vector
        if vector.reshape(-1, size)[:, cut:].any():
            return order
    raise AssertionError("No expected exterior path")


def saturated_cycle(model, states, index, h, inside):
    size = model.size
    graph = model.state([(i, (i + 1) % inside, WRITTEN) for i in range(inside)])
    initial = basis(len(states), index[graph])
    cross_pairs = [i for i, (a, b) in enumerate(model.pairs) if a < inside <= b]
    crossed = [any(state[i] > EMPTY for i in cross_pairs) for state in states]
    powered = initial
    for order in range(1, 5):
        powered = h @ powered
        if order < 4:
            assert_array_equal(powered[crossed], 0)
    coefficient = float(np.linalg.norm(powered[crossed])**2 / factorial(4)**2)
    weak = RATE / sqrt(size - 1)
    invited = weak + RATE * int(inside == 3)
    prediction = 2 * inside * (size - inside) * (weak * RATE**2 * invited / factorial(4))**2
    assert_allclose(coefficient, prediction, rtol=2e-14, atol=0)
    times = np.linspace(0, 3 * READOUT_HORIZON, 97)
    vacancy_norm = 4 * (weak + 7 * RATE)
    crossing_norm = weak * sqrt(inside * (size - inside))
    bound_amplitude = crossing_norm * vacancy_norm**3 * times**4 / 24
    if inside == 3:
        bound_amplitude = np.minimum(bound_amplitude, crossing_norm * (3 * (weak + 3 * RATE) + 2 * RATE)**3
                                     * times**4 / 24)
    else:
        bound_amplitude = np.minimum(bound_amplitude, weak * sqrt(inside) * RATE**2 * times**3 / 6)
    bound_probability = np.minimum(1, bound_amplitude**2)
    organization = evolve(h, initial, times[-1], len(times))
    cross_probability = (abs(organization[:, crossed])**2).sum(axis=1)
    assert np.all(cross_probability <= bound_probability + 1e-20)
    probes = {}
    seed = np.kron(initial, basis(size, 0))
    for kind in ("bond", "record"):
        joint = probe_hamiltonian(h, model, states, kind)
        order = first_probe_order(joint, size, seed, inside)
        assert order == (6 if kind == "bond" else 7)
        probabilities = abs(evolve(joint, seed, times[-1], len(times)).reshape(len(times), -1, size))**2
        exterior = probabilities[:, :, inside:].sum(axis=(1, 2))
        assert np.all(exterior <= bound_probability + 1e-20)
        probes[kind] = {"first_horizon_max": float(exterior[:33].max()),
                        "three_horizon_max": float(exterior.max()), "first_amplitude_order": order}
    return {"first_cross_probability_coefficient_order_8": coefficient,
            "cross_probability_at_t": float(cross_probability[32]),
            "analytic_probability_bound_at_t": float(bound_probability[32]),
            "exterior_probe_distinguishability": probes}


def causal_controls():
    model = PairRegisters(5)
    states, index, _, matrices = catalog(model, quotient=False)
    h = generator(matrices, model.size)
    return {"collective_receiver": collective_receiver(),
            "non_diffuse_directed_transitions_checked": incidence_control(model, states),
            "cut_cases": {inside: saturated_cycle(model, states, index, h, inside) for inside in (3, 4)}}
