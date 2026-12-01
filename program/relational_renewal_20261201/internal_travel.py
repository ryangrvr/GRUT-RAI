"""Within-cycle transport and finite-horizon bounds for the full generator."""

from math import ceil, exp, lgamma, log, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.sparse import coo_matrix, eye, kron

from organization import RATE
from replay import basis, evolve


THRESHOLD = 0.10


def cycle_stage_generator(size):
    labels = np.arange(3**size)
    powers = 3**np.arange(size)
    stage = labels[:, None] // powers % 3
    rows, columns = [], []
    for i, stride in enumerate(powers):
        source = labels[stage[:, i] < 2]
        rows.extend(source + stride)
        columns.extend(source)
    hopping = coo_matrix((-RATE * np.ones(2 * len(rows)), (rows + columns, columns + rows)),
                         shape=(len(labels),) * 2).tocsr()
    return kron(hopping, eye(size), format="csr"), stage


def frozen_presence_probe(organization, stages, kind, size):
    sources, receivers, entries = [], [], []
    for edge in range(size):
        graphs = np.flatnonzero(stages[:, edge] >= (2 if kind == "record" else 1))
        a = size * graphs + edge
        b = size * graphs + (edge + 1) % size
        sources.extend((a, b))
        receivers.extend((b, a))
        entries.extend((-np.ones(len(a)), -np.ones(len(a))))
        if kind == "record":
            sources.extend((a, b))
            receivers.extend((a, b))
            entries.extend((np.ones(len(a)), np.ones(len(a))))
    hopping = coo_matrix((np.concatenate(entries), (np.concatenate(receivers), np.concatenate(sources))),
                         shape=organization.shape).tocsr()
    h = organization + hopping
    assert (h != h.T).nnz == 0
    return h


def exposure(size, total, erase_rate=RATE):
    return RATE**2 * erase_rate * sqrt(size / (total - 1)) / 6


def time_certificate(contrast, times, size, total):
    prefactor = exposure(size, total)
    exterior_lower = (THRESHOLD / (2 * prefactor))**(1 / 3)
    corrected = contrast - prefactor * times**3
    certified = np.flatnonzero(corrected >= THRESHOLD)
    if not certified.size:
        return {"sites_in_exterior_and_cycle": total, "exterior_time_lower_bound": exterior_lower,
                "internal_time_upper_bound": None, "ratio_lower_bound": None}
    step = certified[0]
    return {"sites_in_exterior_and_cycle": total, "exterior_time_lower_bound": exterior_lower,
            "internal_time_upper_bound": float(times[step]), "internal_probability_lower_bound": float(corrected[step]),
            "ratio_lower_bound": float(exterior_lower / times[step])}


def probe_cycle(size):
    organization, stage = cycle_stage_generator(size)
    sites = np.arange(size)
    receiver = np.minimum(sites, size - sites) >= ceil(size / 4)
    state = basis(organization.shape[0], size * (3**size - 1))
    times = np.linspace(0, size / 2, 33)
    data = {}
    for kind in ("bond", "record"):
        h = frozen_presence_probe(organization, stage, kind, size)
        history = evolve(h, state, times[-1], len(times))
        positions = (abs(history.reshape(len(times), -1, size))**2).sum(axis=1)
        contrast = positions[:, receiver].sum(axis=1)
        assert contrast[0] == 0
        first = np.flatnonzero(contrast > THRESHOLD)
        data[kind] = {"first_arrival_sample_above_threshold": float(times[first[0]]) if first.size else None,
                      "contrast": contrast.tolist(),
                      "certificates": [time_certificate(contrast, times, size, total)
                                       for total in (4 * size, size**7)]}
        del history
    return data


def scaled_family(size):
    # The frozen-written ring is compared to the infinite chain at t=M/16.
    # A triangle-free cut then bounds collective leakage of the true parent.
    time = size / 16
    receiver_distance = size // 16
    sites = np.arange(size)
    receiver = np.minimum(sites, size - sites) >= receiver_distance
    phase = np.exp(2j * time * np.cos(2 * np.pi * sites / size))
    ring_arrival = float((abs(np.fft.ifft(phase)[receiver])**2).sum())
    x = 2 * time
    k = size // 2
    ring_error = 2 * exp(k * log(x) - lgamma(k + 1))
    ring_lower = 1 / (6 + 8 / x**2) - ring_error
    assert ring_arrival >= ring_lower
    erase_rate = 1 / (4 * size**1.5)
    full_internal_lower = ring_lower - erase_rate * sqrt(size) * time
    assert full_internal_lower > THRESHOLD
    exterior_lower = (THRESHOLD / (2 * exposure(size, size**5, erase_rate)))**(1 / 3)
    return {"N": size**5, "erase_rate": erase_rate, "frozen_written_ring_arrival": ring_arrival,
            "full_internal_probability_lower_bound": full_internal_lower,
            "internal_time_upper_bound": time, "joint_exterior_time_lower_bound": exterior_lower,
            "ratio_lower_bound": exterior_lower / time}


def internal_travel():
    return {"fixed_stage_rates": {size: probe_cycle(size) for size in (4, 6, 8, 10)},
            "controlled_scaled_family": {size: scaled_family(size) for size in (64, 128, 256, 512)}}
