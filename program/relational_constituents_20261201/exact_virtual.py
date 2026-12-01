"""Independent rational Neumann coefficients using a nonorthogonal singlet basis."""

from itertools import combinations, product
from pathlib import Path
import json

from sympy import Matrix, eye, kronecker_product, zeros


def rational_spin_sector():
    labels = [label for label in range(256) if label.bit_count() == 4]
    position = {label: i for i, label in enumerate(labels)}
    higher = {label: i for i, label in enumerate(x for x in range(256) if x.bit_count() == 3)}
    raising = zeros(len(higher), len(labels))
    for col, label in enumerate(labels):
        for i in range(8):
            bit = 1 << i
            if label & bit:
                raising[higher[label ^ bit], col] = 1
    vectors = Matrix.hstack(*raising.nullspace())
    assert vectors.cols == 14
    left = (vectors.T * vectors).inv() * vectors.T

    def swap(i, j):
        first, second = 1 << (7 - i), 1 << (7 - j)
        permute = zeros(len(labels))
        for col, label in enumerate(labels):
            flip = (bool(label & first) != bool(label & second)) * (first | second)
            permute[position[label ^ flip], col] = 1
        return permute

    # Expanded, unnormalized child code in the rational bit-string basis.
    child = Matrix.hstack(kronecker_product(Matrix([0, 1, -1, 0]), Matrix([0, 1, -1, 0])),
                          Matrix([0, 0, 0, 2, 0, -1, -1, 0, 0, -1, -1, 0, 2, 0, 0, 0]))
    code = kronecker_product(child, child).extract(labels, range(4))
    embedding = left * code
    read = (code.T * code).inv() * code.T * vectors
    assert read * embedding == eye(4)
    h0 = sum((swap(i, j) for start in (0, 4) for i, j in combinations(range(start, start + 4), 2)),
             zeros(len(labels))) / 2
    local_h = left * h0 * vectors
    assert local_h * embedding == zeros(14, 4)
    interactions = [left * (swap(i, i + 4) / 4 - eye(len(labels)) / 8) * vectors for i in (0, 1)]
    return local_h, interactions, embedding, read


def exact_coefficients(count, spin):
    h0, exchanges, code, read = spin
    block_labels = list(product(range(4), repeat=count))
    blank = (0,) * count
    first = [tuple(int(i == j) for i in range(count)) for j in range(count)]
    projector = code * read
    inverse = {blank: (h0 + projector).inv() - projector}
    adjacency = {}
    for site in block_labels:
        if site != blank:
            energy = h0 + sum(s > 0 for s in site) * eye(14)
            energy += sum((exchanges[j] for j, s in enumerate(site) if s >= 2), zeros(14))
            inverse[site] = energy.inv()
        adjacency[site] = [site[:j] + (s + delta,) + site[j + 1:] for j, s in enumerate(site)
                           for delta in (-1, 1) if 0 <= s + delta < 4]
    values = {site: -inverse[site] * code if site in first else zeros(14, 4) for site in block_labels}
    outputs = {}
    for k in range(7):
        effective = (-1)**k * read * sum((values[site] for site in first), zeros(14, 4))
        outputs[k + 2] = sum(a * effective[i, i] for i, a in enumerate((1, -1, -1, 1))) / 4
        values = {site: -inverse[site] * sum((values[neighbor] for neighbor in adjacency[site]), zeros(14, 4))
                  for site in block_labels}
    return outputs


if __name__ == "__main__":
    spectrum = rational_spin_sector()
    replay = json.loads(Path(__file__).with_name("RESULTS.json").read_text())["virtual_contacts"]
    for n, key in ((1, "one_contact"), (2, "two_contacts")):
        coefficients = exact_coefficients(n, spectrum)
        for order, answer in coefficients.items():
            assert abs(float(answer) - replay[key]["mixed_ZZ_Taylor_coefficients"][str(order)]) < 1e-13
            assert (answer == 0) == (order < 8 or n == 1)
        print(key, {order: str(v) for order, v in coefficients.items()})
