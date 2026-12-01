"""Finite checks for coherent readout of cyclic pure qubit markers."""

from __future__ import annotations

from itertools import product
from math import sqrt

import numpy as np

TOL = 3e-11
OMEGA = np.exp(2j * np.pi / 3)
STATES = np.asarray([[sqrt(3) / 2, OMEGA**j / 2] for j in range(3)])
E_ONE = (1 - sqrt(3) / 2) / 3
PAULIS = (
    np.array([[0, 1], [1, 0]]),
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def tensor(factors):
    matrix = np.ones((1, 1))
    for factor in factors:
        matrix = np.kron(matrix, factor)
    return matrix


def outcome_laws(vectors):
    return np.abs(STATES @ vectors.conj()) ** 2


def check_exclusion():
    sym = np.array([[1, 0, 0], [0, 1 / sqrt(2), 0],
                    [0, 1 / sqrt(2), 0], [0, 0, 1]])
    phases = np.array([1, (-7 + 1j * sqrt(5)) / (3 * sqrt(6)),
                       (-2 - 1j * sqrt(5)) / 3])
    fourier = np.asarray([[OMEGA ** (j * k) / sqrt(3) for j in range(3)]
                          for k in range(3)])
    projective_basis = np.column_stack(
        (sym @ (phases[:, None] * fourier), [0, 1 / sqrt(2), -1 / sqrt(2), 0])
    )
    require(np.max(np.abs(projective_basis.conj().T @ projective_basis - np.eye(4))) < TOL,
            "The two-qubit measurement basis is not orthonormal")
    states_two = np.asarray([np.kron(ket, ket) for ket in STATES])
    laws = np.abs(states_two @ projective_basis.conj()) ** 2
    require(np.max(np.diag(laws[:, :3])) < TOL, "True axes were excluded")
    require(np.max(laws[:, 3]) < TOL, "An antisymmetric marker outcome occurred")
    require(np.max(np.abs(laws.sum(axis=1) - 1)) < TOL, "Marker outcome law is not normalized")
    require(np.min(laws[:, :3][~np.eye(3, dtype=bool)]) > 0,
            "Both correct exclusions must occur with positive probability")

    psi_exclude = np.asarray([[1, -OMEGA**j] for j in range(3)]).T / sqrt(3)
    require(np.max(np.abs(psi_exclude @ psi_exclude.conj().T - np.eye(2))) < TOL,
            "The one-copy exclusion measurement is not complete")
    require(np.max(np.abs(np.diag(outcome_laws(psi_exclude)) - E_ONE)) < TOL,
            "The one-copy exclusion risks disagree")
    means = np.asarray([np.vdot(ket, PAULIS[1] @ ket).real for ket in STATES])
    require(np.max(np.abs(means - np.array([0, 3 / 4, -3 / 4]))) < TOL,
            "The word-identification means disagree")
    return laws


def random_basis(rng):
    trial = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    return np.linalg.qr(trial)[0]


def check_sequential(rng):
    laws = [outcome_laws(random_basis(rng)) for _ in range(12)]
    cases = 0
    for law in laws:
        for _ in range(8):
            weights = rng.dirichlet(np.ones(3))
            observed = np.min(weights[:, None] * law, axis=0).sum()
            floor = 3 * E_ONE * weights.min()
            require(observed + TOL >= floor, "The conditional omission lower bound failed")
            cases += 1

    def run(weights, used, depth, transcript):
        choices = [index for index in range(2) if used[index] < 2]
        if not choices:
            mass = float(np.prod([site.sum() for site in weights]))
            coverage = float(np.prod([site.sum() - site.min() for site in weights]))
            return mass, coverage
        site = choices[transcript % len(choices)]
        law = laws[(transcript + depth + site) % len(laws)]
        next_used = list(used)
        next_used[site] += 1
        mass, coverage = 0.0, 0.0
        for outcome in range(law.shape[1]):
            updated = list(weights)
            updated[site] = updated[site] * law[:, outcome]
            probability, covered = run(updated, next_used, depth + 1,
                                       2 * transcript + outcome + 1)
            mass += probability
            coverage += covered
        return mass, coverage

    mass, coverage = run([np.full(3, 1 / 3)] * 2, [0, 0], 0, 0)
    upper = (1 - (3 * E_ONE)**2 / 3)**2
    require(abs(mass - 1) < TOL, "Adaptive marker transcript probabilities changed normalization")
    require(coverage <= upper + TOL, "The adaptive two-site coverage bound failed")
    return cases + 1, coverage, upper


def payload_effects(pairs, parity):
    n_sites = len(pairs)
    axes_a = [PAULIS[pair[0]] for pair in pairs]
    axes_b = [PAULIS[pair[1]] for pair in pairs]
    axes_c = [-1j * a @ b for a, b in zip(axes_a, axes_b)]
    first = list(axes_a)
    if parity:
        first[0] = axes_b[0]
    generators = [tensor(first)]
    for site in range(1, n_sites):
        generators.append(tensor(axes_c[index] if index in (0, site) else np.eye(2)
                                 for index in range(n_sites)))
    identity = np.eye(2**n_sites)
    projections = []
    for signs in product((-1, 1), repeat=n_sites):
        effect = identity.copy()
        for sign, generator in zip(signs, generators):
            effect = effect @ ((identity + sign * generator) / 2)
        projections.append(effect)
    require(np.max(np.abs(np.sum(projections, axis=0) - identity)) < TOL,
            "Payload outcome projectors fail to resolve the identity")
    return projections


def check_payload(laws):
    cases = 0
    contrast = -0.37
    for n_sites in range(1, 4):
        receivers = {}
        for excluded in product(range(3), repeat=n_sites):
            pairs = [tuple(axis for axis in range(3) if axis != exclude)
                     for exclude in excluded]
            receivers[excluded] = pairs, tuple(payload_effects(pairs, parity) for parity in (0, 1))
        dimension = 2**n_sites
        for word in product(range(3), repeat=n_sites):
            observable = tensor(PAULIS[axis] for axis in word)
            payload = (np.eye(dimension) + contrast * observable) / dimension
            eligible, signed_sum = 0.0, 0.0
            for excluded, (pairs, by_parity) in receivers.items():
                probability = np.prod([laws[axis, exclude] for axis, exclude in zip(word, excluded)])
                if any(axis == exclude for axis, exclude in zip(word, excluded)):
                    require(probability < TOL, "An incorrect omission carried detectable weight")
                    continue
                parity = sum(pair.index(axis) for pair, axis in zip(pairs, word)) % 2
                for effect in by_parity[parity]:
                    sign = np.trace(effect @ observable).real
                    require(abs(abs(sign) - 1) < TOL,
                            "The chosen GHZ class fails to resolve the true Pauli eigenvalue")
                    require(np.max(np.abs(effect @ observable - sign * effect)) < TOL,
                            "A resolved payload effect is not the predicted Pauli eigenspace")
                    joint = probability * np.trace(effect @ payload).real / 2
                    eligible += joint
                    signed_sum += sign * joint
                cases += 1
            require(abs(eligible - 0.5) < TOL, "True-word eligibility is not one half")
            require(abs(signed_sum / eligible - contrast) < TOL,
                    "Eligible payload signs have the wrong conditional mean")
    return cases


def check_all(rng):
    laws = check_exclusion()
    sequential_cases, adaptive_coverage, adaptive_upper = check_sequential(rng)
    payload_cases = check_payload(laws)
    return {
        "cases": 3 + sequential_cases + payload_cases,
        "two_copy_marker_born_laws": laws.tolist(),
        "one_copy_exclusion_error": E_ONE,
        "two_copy_sequential_omission_lower_bound": (3 * E_ONE)**2 / 3,
        "sequential_cases": sequential_cases,
        "adaptive_two_site_coverage": adaptive_coverage,
        "adaptive_two_site_coverage_upper_bound": adaptive_upper,
        "payload_cases": payload_cases,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(check_all(np.random.default_rng(20261201)), indent=2))
