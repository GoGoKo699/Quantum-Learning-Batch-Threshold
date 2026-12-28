"""Direct singleton-instrument, varying-partition bound and fourth-moment checks."""
from fractions import Fraction
from functools import reduce
from itertools import product
from math import exp, sqrt

import numpy as np

TOL = 3e-11
A, B = 1/sqrt(3), sqrt(2/3)
OMEGA = np.exp(2j*np.pi/3)
I = np.eye(2)
P = tuple(np.array([[A, B*OMEGA**(-j)], [B*OMEGA**j, -A]]) for j in range(3))


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def tensor(operators):
    return reduce(np.kron, operators)


def marker(t, j):
    return np.array([sqrt(t), sqrt(1-t)*OMEGA**j])


def instrument(t):
    """Build actual two-qubit to one-qubit Kraus matrices."""
    p = (6*t-1)/4
    pairs = (np.array([[1, 0, 0, 0], [0, B, A, 0]]),
             np.array([[0, 0, 0, 1], [0, -A, B, 0]]))
    inverse = np.diag([1/sqrt(t), 1/sqrt(1-t)])
    return {(h, q): sqrt((p, 1-p)[h]/4)*pair @ np.kron(inverse, Q)
            for h, pair in enumerate(pairs) for q, Q in enumerate((I, *P))}


def streamed_basis(m):
    """Output rows of the controlled-X circuit followed by control Hadamard."""
    circuit = np.eye(2**m)
    labels = list(product((0, 1), repeat=m))
    for i in range(1, m):
        permutation = [labels.index(x[:i]+(x[i] ^ x[0],)+x[i+1:]) for x in labels]
        circuit = circuit[permutation]
    hadamard = np.array([[1, 1], [1, -1]])/sqrt(2)
    circuit = np.kron(hadamard, np.eye(2**(m-1))) @ circuit
    return [(1-2*y[0], (0,)+y[1:], row) for y, row in zip(labels, circuit)]


def receiver():
    require(np.linalg.norm(P[0] @ P[1]-1j*P[2]) < TOL, "Payload frame orientation")
    peak = 0.0
    count = 0
    tilts = [1/6, .20, .50, .81, 5/6]
    for t in tilts:
        kraus = instrument(t)
        residual = np.linalg.norm(sum(K.conj().T @ K for K in kraus.values())-np.eye(4))
        require(residual < TOL, "Kraus completeness")
        peak = max(peak, residual)
        local = {(key, j): K @ np.kron(marker(t, j)[:, None], I)
                 for key, K in kraus.items() for j in range(3)}
        for m in (1, 2):
            basis = streamed_basis(m)
            for word in product(range(3), repeat=m):
                norm = np.zeros((2**m, 2**m), complex)
                moment = np.zeros_like(norm)
                for keys in product(kraus, repeat=m):
                    inputs = tensor(local[key, j] for key, j in zip(keys, word))
                    for z, x, row in basis:
                        amp = row @ inputs
                        effect = np.outer(amp.conj(), amp)
                        gamma = 1
                        for (h, q), j, bit in zip(keys, word, x):
                            sign = 1 if q in (0, 1+j) else -1
                            gamma *= sign*OMEGA**(-(-1)**(h+bit)*j)
                        score = z/gamma.real
                        require(abs(score) <= 2+TOL, "Group score range")
                        norm += effect
                        moment += score*effect
                target = tensor(P[j] for j in word)
                residual = max(np.linalg.norm(norm-np.eye(2**m)),
                               np.linalg.norm(moment-target))
                require(residual < TOL, "Streamed POVM or decoded operator")
                peak = max(peak, residual)
                count += 1
    return {"cases": count, "tilts": tilts, "sites": [1, 2],
            "max_frobenius_residual": float(peak)}


def signed_sums(terms):
    signs = np.array(list(product((-1, 1), repeat=len(terms))))
    return np.einsum("si,ijk->sjk", signs, np.stack(terms))


def domination():
    tilts = [1/6, .20, .81, 5/6, .99]
    smallest = 1.0
    for t in tilts:
        q = 1-t
        u = A+B*sqrt(min(t, q)/max(t, q))
        v = B*sqrt(max(t, q)/min(t, q))-A
        if t < q:
            u, v = v, u
        H = np.kron(np.diag([t*u, q*v]), I/2)
        D = np.kron(np.diag([t, q]), I/2)
        d = 1-np.trace(H)
        require(d > 0, "Trace improvement")
        terms = [np.kron(np.outer(marker(t, j), marker(t, j).conj()), P[j])/6
                 for j in range(3)]
        single = signed_sums(terms)
        double = signed_sums([np.kron(x, y) for x, y in product(terms, repeat=2)])
        k = 2
        alpha = d/(2*k)
        gamma = exp(k*alpha**2)*((1-alpha)*D+alpha*H)
        require(np.trace(gamma) <= exp(-d*d/(4*k))+TOL, "Tensor trace bound")
        for upper, tables in ((H, single), (gamma, single), (np.kron(H, D), double),
                              (np.kron(D, H), double), (np.kron(gamma, gamma), double)):
            slack = float(np.linalg.eigvalsh(upper-tables).min())
            require(slack >= -TOL, "Signed table domination")
            smallest = min(smallest, slack)
    return {"cases": len(tilts)*(8+512), "tilts": tilts, "max_group_size": 2,
            "min_eigenvalue_slack": smallest, "tables_per_tilt": [8, 512]}


def fourth_moment():
    x = Fraction(1, 4)
    terms = []
    for j in range(3):
        phi = np.array([1, sqrt(x)*OMEGA**j])
        terms.append(np.kron(np.outer(phi, phi.conj()), P[j])/3)
    raw = sum(abs(np.trace(reduce(np.matmul, seq))) for seq in product(terms, repeat=4))
    u, v = 1+x, 1-x+x*x
    bound = 2*(3*u**4+12*u*u*v+6*v*v)/81
    require(bound == Fraction(2263, 3456), "Rational fourth moment")
    require(abs(raw-float(bound)) < TOL, "Absolute trace over local quadruples")
    return {"cases": 81, "x": str(x), "absolute_trace_sum": float(raw),
            "rational_bound": str(bound)}


def check_all(_rng):
    results = {"instrument": receiver(), "signed_tables": domination(),
               "fourth_moment": fourth_moment()}
    return {"cases": sum(v["cases"] for v in results.values()), **results}
