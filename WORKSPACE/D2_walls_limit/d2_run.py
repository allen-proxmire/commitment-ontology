"""D2: CO's mass walls as the ring grows, against the Creutz-Horvath-Neuberger overlap Hamiltonian.

Model A: B4's step on 3 space directions x an inner ring of 2L places with mass walls +-0.5,
r = 1/2 in all four directions (B4's H, copied). For each 3-momentum k: the four lowest |E|
states, their handedness <g5>, their weight within 4 places of a wall, and |E| against
|s(k)| = sqrt(sum_j sin^2 k_j).

Model B: the overlap Hamiltonian of Creutz, Horvath and Neuberger (hep-lat/0110009),
    D_w = A(k) + i gamma.s(k),  A(k) = -M + r W(k),  W = sum_j (1 - cos k_j),
    V = D_w (D_w^+ D_w)^(-1/2),  D = 1 + V,  h = gamma_0 D,  q5 = gamma_5 (1 - D/2),
with q5^2 + h^2/4 = 1. Kernel mass chosen to match the walls: M = 0.5, r = 1/2, so both
put the edge of the light region at A = 0, i.e. W(k) = 1. Energies scaled by |A(0)| = M so
both give |E| -> |k| at small k. Free fermions only.
"""
import json
import numpy as np

s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
A = [np.kron(sx, s) for s in (sx, sy, sz)]; B = np.kron(sz, s0)
G5 = 1j * A[0] @ A[1] @ A[2]; A4 = 1j * G5 @ B
r, M = 0.5, 0.5


def H(k, L):
    n = 2 * L; ms = np.where(np.arange(n) < L, M, -M); Hm = np.zeros((4 * n, 4 * n), complex)
    kin = sum(np.sin(k[j]) * A[j] for j in range(3)); wil = r * sum(1 - np.cos(k[j]) for j in range(3))
    hop = A4 / (2j) - (r / 2) * B
    for s in range(n):
        Hm[4*s:4*s+4, 4*s:4*s+4] = kin + (ms[s] + wil + r) * B
        t = (s + 1) % n
        Hm[4*t:4*t+4, 4*s:4*s+4] += hop; Hm[4*s:4*s+4, 4*t:4*t+4] += hop.conj().T
    return Hm


def walls(k, L):
    Hm = H(k, L); e, v = np.linalg.eigh(Hm)
    # |E| comes in degenerate pairs: take the lowest positive-energy pair and diagonalise G5 inside it
    pos = np.where(e > 0)[0]; pos = pos[np.argsort(e[pos])][:2]
    P = v[:, pos]; G5big = np.kron(np.eye(2 * L), G5)
    g, c = np.linalg.eigh(P.conj().T @ G5big @ P)
    res = []
    for j in range(2):
        psi = P @ c[:, j]; u = psi.reshape(2 * L, 4); w = (np.abs(u)**2).sum(1)
        Ej = float(np.real(np.vdot(psi, Hm @ psi)))
        near = np.sum(w[L-4:L+4]) + np.sum(w[:4]) + np.sum(w[-4:])
        res.append((Ej, g[j], near))
    res.sort(key=lambda x: -abs(x[1]))
    gap = np.sort(np.abs(e))[4]
    return res, gap


# Euclidean gammas for the overlap kernel: gamma_i hermitian, gamma_0 = beta, gamma_5 = G5
GE = [1j * B @ a for a in A]   # gamma_i = -i beta alpha_i up to sign; hermitian, anticommuting with beta
for g in GE:
    assert np.allclose(g, g.conj().T) and np.allclose(g @ B + B @ g, 0)


def chn(k):
    sv = np.sin(k); Ak = -M + r * np.sum(1 - np.cos(k))
    Dw = Ak * np.eye(4) + 1j * sum(sv[j] * GE[j] for j in range(3))
    ev, U = np.linalg.eigh(Dw.conj().T @ Dw)
    V = Dw @ U @ np.diag(ev**-0.5) @ U.conj().T
    D = np.eye(4) + V; h = B @ D; q5 = G5 @ (np.eye(4) - D / 2)
    assert np.allclose(h, h.conj().T, atol=1e-10) and np.allclose(h @ q5, q5 @ h, atol=1e-10)
    assert np.allclose(q5 @ q5 + h @ h / 4, np.eye(4), atol=1e-10)
    _, Uh = np.linalg.eigh(h + 1e-4 * q5)   # h is doubly degenerate: split by q5, which commutes with it
    eh = np.real(np.diag(Uh.conj().T @ h @ Uh)); q = np.real(np.diag(Uh.conj().T @ q5 @ Uh))
    i = np.argmin(np.abs(eh))
    return M * abs(eh[i]), abs(q[i]), Ak


# path G -> X -> M -> R -> G, plus the light region's edge
path = []
for a, b in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((1, 1, 0), (1, 1, 1)), ((1, 1, 1), (0, 0, 0))):
    for f in np.linspace(0, 1, 9)[:-1]:
        path.append(np.pi * ((1 - f) * np.array(a) + f * np.array(b)))
path.append(np.zeros(3))
path[0] = np.array([0.05, 0, 0]); path[-1] = np.array([0.05, 0.05, 0.05]) / np.sqrt(3) * np.sqrt(3)

out = {"path": [], "convergence": {}}
for k in path:
    row = {"k": [float(x) for x in k], "W": float(np.sum(1 - np.cos(k))), "|s|": float(np.sqrt(np.sum(np.sin(k)**2)))}
    for L in (8, 16, 24):
        res, gap = walls(k, L)
        row[f"L{L}"] = {"E": [round(x[0], 5) for x in res], "|g5|": [round(abs(x[1]), 5) for x in res],
                        "wall_weight": [round(x[2], 4) for x in res], "next_|E|": round(float(gap), 4)}
    Ec, qc, Ak = chn(k)
    row["CHN"] = {"E_scaled": round(Ec, 5), "|q5|": round(qc, 5), "A": round(float(Ak), 4)}
    out["path"].append(row)

# convergence in L of the lowest |E| and of handedness, at three points inside the light region
for k in (np.array([0.3, 0, 0]), np.array([0.6, 0.6, 0]), np.array([0.9, 0.5, 0.2])):
    rows = []
    for L in range(4, 25, 2):
        res, _ = walls(k, L); rows.append((L, res[0][0], 1 - abs(res[0][1])))
    Ls = np.array([x[0] for x in rows]); dg = np.array([x[2] for x in rows])
    good = dg > 1e-13
    kap = float(-np.polyfit(Ls[good][-5:], np.log(dg[good][-5:]), 1)[0]) if good.sum() >= 3 else None
    out["convergence"][str(list(k))] = {"W": float(np.sum(1 - np.cos(k))), "|s|": float(np.sqrt(np.sum(np.sin(k)**2))),
                                        "rows(L, E, 1-|g5|)": [[int(a), float(b), float(c)] for a, b, c in rows],
                                        "decay_rate_of_1-|g5|_per_place": kap}

print(json.dumps(out, indent=1))
json.dump(out, open("d2_out.json", "w"), indent=1)
