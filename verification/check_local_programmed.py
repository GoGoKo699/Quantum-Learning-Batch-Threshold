"""Check the tilted-trine local sharp receiver and exact kernel certificates.

The cofactor calculation uses integer arithmetic in Z[sqrt(3), i].
The finite POVM/Born checks use NumPy matrices and the stated tolerance.
"""
from __future__ import annotations

from itertools import permutations, product
from math import sqrt

import numpy as np

TOL = 3e-11
I = np.eye(2, dtype=complex)
PAULIS = (np.array([[0, 1], [1, 0]], complex),
          np.array([[0, -1j], [1j, 0]], complex),
          np.diag([1, -1]).astype(complex))
OMEGA = np.exp(2j * np.pi / 3)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


# Ring elements (a+b sqrt(3)) + i(c+d sqrt(3)), all integers.
def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e+3*b*f-c*g-3*d*h, a*f+b*e-c*h-d*g,
            a*g+3*b*h+c*e+3*d*f, a*h+b*g+c*f+d*e)


def conj(x):
    return (x[0], x[1], -x[2], -x[3])


def ring_sum(items):
    total = (0, 0, 0, 0)
    for item in items:
        total = add(total, item)
    return total


ZERO, ONE, TWO, IM = (0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0), (0, 0, 1, 0)
WBAR2 = (-1, 0, 0, -1)  # 2 * conjugate(omega)
WBAR_SQ2 = conj(WBAR2)


def det3(matrix):
    terms = []
    for p in permutations(range(3)):
        sign = (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        term = mul(mul(matrix[0][p[0]], matrix[1][p[1]]), matrix[2][p[2]])
        terms.append(term if sign == 1 else neg(term))
    return ring_sum(terms)


def exact_kernel_checks():
    checks = 0
    for sign in (1, -1):
        # These are the paper's B_±, with rows 2 and 3 multiplied by two.
        if sign == 1:
            rows = [[ONE, neg(ONE), ONE, neg(ONE)],
                    [TWO, mul(TWO, IM), WBAR2, mul(IM, WBAR2)],
                    [ZERO, TWO, ZERO, WBAR_SQ2]]
        else:
            rows = [[ONE, ONE, ONE, ONE],
                    [TWO, neg(mul(TWO, IM)), WBAR2, neg(mul(IM, WBAR2))],
                    [TWO, ZERO, WBAR_SQ2, ZERO]]
        v = []
        for col in range(4):
            minor = det3([[row[k] for k in range(4) if k != col] for row in rows])
            v.append(minor if col % 2 == 0 else neg(minor))
        for row in rows:
            require(ring_sum(mul(a, b) for a, b in zip(row, v)) == ZERO,
                    "Exact cofactor kernel condition failed")
            checks += 1
        p = ring_sum(mul(z, conj(z)) for z in v[:2])
        q = ring_sum(mul(z, conj(z)) for z in v[2:])
        require(p == (144, -48*sign, 0, 0), "Exact marker-zero cofactor norm failed")
        require(q == (144, 48*sign, 0, 0), "Exact marker-one cofactor norm failed")
        require(mul((2, -sign, 0, 0), q) == p, "Exact ratio failed")
        checks += 3
    return checks


def marker(t, j):
    return np.array([sqrt(t), sqrt(1-t)*OMEGA**j])


def forbidden_rows(t, signs):
    rows = []
    for j, (sig, sign) in enumerate(zip(PAULIS, signs)):
        vals, vecs = np.linalg.eigh(sig)
        eigenvector = vecs[:, np.argmin(np.abs(vals+sign))]
        rows.append(np.kron(marker(t, j), eigenvector).conj())
    return np.array(rows)


def kernel_projector(t, signs):
    rows = forbidden_rows(t, signs)
    _, sing, vh = np.linalg.svd(rows)
    require(sing[-1] > TOL, "Lost rank in the forbidden vectors")
    w = vh[-1].conj()
    require(np.linalg.norm(rows@w) < TOL, "Kernel vector fails annihilation")
    return np.outer(w, w.conj()), float(np.vdot(w[:2], w[:2]).real)


def p_formula(t, sign):
    ratio = 2-sign*sqrt(3)
    return ratio*(1-t)/(t+ratio*(1-t))


def effects(t):
    qplus, pplus = kernel_projector(t, (1,)*3)
    qminus, pminus = kernel_projector(t, (-1,)*3)
    mix = (pminus-0.5)/(pminus-pplus)
    require(-TOL <= mix <= 1+TOL, "Seed mixture infeasible inside interval")
    mix = min(1.0, max(0.0, mix))
    U = np.diag([1, OMEGA])
    C = (I-1j*sum(PAULIS))/2
    for j, sig in enumerate(PAULIS):
        require(np.max(np.abs(C@sig@C.conj().T-PAULIS[(j+1)%3])) < TOL,
                "Payload rotation does not cycle Pauli axes")
    result = {s: np.zeros((4, 4), complex) for s in product((-1, 1), repeat=3)}
    for sign, seed, weight in ((1, qplus, mix), (-1, qminus, 1-mix)):
        for shift in range(3):
            V = np.kron(np.linalg.matrix_power(U, shift), np.linalg.matrix_power(C, shift))
            for P in (I, *PAULIS):
                signs = tuple(sign*round(float(np.trace(sig@P@sig@P.conj().T).real/2))
                              for sig in PAULIS)
                W = np.kron(I, P)@V
                result[signs] += (weight/3)*(W@seed@W.conj().T)
                # 4 times orbit average of 12 terms gives weight/3.
    return result


def conditioned_effects(t, measurement):
    evaluated = []
    for j in range(3):
        V = np.kron(marker(t, j).reshape(2, 1), I)
        evaluated.append({s: V.conj().T@E@V for s, E in measurement.items()})
    return evaluated


def tensor(ops):
    result = np.ones((1, 1), complex)
    for op in ops:
        result = np.kron(result, op)
    return result


def check_all(_rng):
    exact = exact_kernel_checks()
    lo, hi = 0.5-sqrt(3)/6, 0.5+sqrt(3)/6
    tilts = (lo, lo+1e-6, 0.25, 0.5, 0.75, hi-1e-6, hi)
    max_residual = 0.0
    local_cases = 0
    outside_cases = 0
    for t in (*tilts, 0.01, lo-1e-6, hi+1e-6, 0.99):
        for s in product((-1, 1), repeat=3):
            _, p = kernel_projector(t, s)
            parity = int(np.prod(s))
            err = abs(p-p_formula(t, parity))
            max_residual = max(max_residual, err)
            require(err < TOL, "Kernel projector has wrong marker marginal")
            if t < lo or t > hi:
                require((p > 0.5) == (t < lo), "Outside interval trace obstruction failed")
                outside_cases += 1
        if t < lo or t > hi:
            continue
        meas = effects(t)
        completeness = np.max(np.abs(sum(meas.values())-np.eye(4)))
        max_residual = max(max_residual, float(completeness))
        require(completeness < TOL, "Programmed POVM is incomplete")
        for s, E in meas.items():
            require(np.min(np.linalg.eigvalsh(E)) >= -TOL, "Nonpositive effect")
            row_residual = np.max(np.abs(E@forbidden_rows(t, s).conj().T))
            max_residual = max(max_residual, float(row_residual))
            require(row_residual < TOL, "Forbidden eigenvector not annihilated")
            local_cases += 1
        for j, evaluated in enumerate(conditioned_effects(t, meas)):
            for u in (1, -1):
                target = (I+u*PAULIS[j])/2
                actual = sum(E for s, E in evaluated.items() if s[j] == u)
                err = np.max(np.abs(target-actual))
                max_residual = max(max_residual, float(err))
                require(err < TOL, "Late-decoded local observable not sharp")
                local_cases += 1

    # Explicit Born probabilities, not only the operator identities.
    # Enumerate coarse-grained sign choices for every word of up to 3 sites.
    t = 0.75
    evaluated = conditioned_effects(t, effects(t))
    sign_effects = [{u: sum(E for s, E in e.items() if s[j] == u) for u in (1, -1)}
                    for j, e in enumerate(evaluated)]
    payload_cases = 0
    for n in range(1, 4):
        for word in product(range(3), repeat=n):
            observable = tensor(PAULIS[j] for j in word)
            for contrast in (-0.37, 0.42):
                rho = (np.eye(2**n)+contrast*observable)/2**n
                normalization = 0.0
                parity_mean = 0.0
                for signs in product((-1, 1), repeat=n):
                    E = tensor(sign_effects[j][u] for j, u in zip(word, signs))
                    prob = float(np.trace(E@rho).real)
                    require(prob >= -TOL, "Negative signal probability")
                    parity = int(np.prod(signs))
                    expected = (1+contrast*parity)/2**n
                    err = abs(prob-expected)
                    max_residual = max(max_residual, err)
                    require(err < TOL, "Decoded parity law changed")
                    normalization += prob
                    parity_mean += parity*prob
                    payload_cases += 1
                require(abs(normalization-1) < TOL and abs(parity_mean-contrast) < TOL,
                        "Parity expectation failed")
    # Independent direct marker identification check at all included tilts.
    for t in tilts:
        delta = sqrt(3*t*(1-t))
        means = [float(np.vdot(marker(t,j), PAULIS[1]@marker(t,j)).real) for j in range(3)]
        require(np.max(np.abs(np.array(means)-[0, delta, -delta])) < TOL,
                "Incorrect axis identification means")
        require(delta**2 >= 0.5-TOL, "Uniform identification separation failed")
    return {"cases": exact+local_cases+outside_cases+payload_cases+len(tilts),
            "exact_cofactor_cases": exact, "local_receiver_cases": local_cases,
            "outside_interval_cases": outside_cases, "payload_born_cases": payload_cases,
            "marker_identification_cases": len(tilts),
            "tilt_interval": [lo, hi], "tilts_tested": list(tilts),
            "original_tilt_seed_populations": [p_formula(0.75,1), p_formula(0.75,-1)],
            "max_absolute_residual": max_residual,
            "method": "Exact integer cofactor/ring certificates; numerical PSD, completeness, kernel and late-sign marginals; explicit product Born laws at both signed contrasts"}
