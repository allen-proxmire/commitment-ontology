"""D8: an inner direction whose relations are weaker than space's.

B4's ring with every hop along the ring scaled by eta (both the sin part and the Wilson part;
the Wilson term's diagonal share along the ring scales too). Space hops unchanged, r = 1/2,
walls +-0.5. For eta = 1, 0.3, 0.1, 0.03, 0.01:
 - leftover mass at k = 0 against L (rate per place),
 - the wall state's speed along space at small k, and its handedness,
 - the edge of the one-handed region (wall weight along an axis),
 - the gap to the next state.
"""
import json
import numpy as np
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
A = [np.kron(sx, s) for s in (sx, sy, sz)]; B = np.kron(sz, s0)
G5 = 1j * A[0] @ A[1] @ A[2]; A4 = 1j * G5 @ B
r, M = 0.5, 0.5


def H(k, L, eta):
    n = 2 * L; ms = np.where(np.arange(n) < L, M, -M); Hm = np.zeros((4 * n, 4 * n), complex)
    kin = sum(np.sin(k[j]) * A[j] for j in range(3)); wil = r * sum(1 - np.cos(k[j]) for j in range(3))
    hop = eta * (A4 / (2j) - (r / 2) * B)
    for s in range(n):
        Hm[4*s:4*s+4, 4*s:4*s+4] = kin + (ms[s] + wil + eta * r) * B
        t = (s + 1) % n
        Hm[4*t:4*t+4, 4*s:4*s+4] += hop; Hm[4*s:4*s+4, 4*t:4*t+4] += hop.conj().T
    return Hm


def wall_pair(k, L, eta):
    Hm = H(k, L, eta); e, v = np.linalg.eigh(Hm)
    pos = np.where(e > 0)[0]; pos = pos[np.argsort(e[pos])][:2]
    P = v[:, pos]; g, c = np.linalg.eigh(P.conj().T @ np.kron(np.eye(2 * L), G5) @ P)
    psi = P @ c[0]; w = (np.abs(psi.reshape(2 * L, 4))**2).sum(1)
    near = w[L-2:L+2].sum() + w[:2].sum() + w[-2:].sum()
    return float(e[pos[0]]), float(abs(g[0])), float(near), float(np.sort(np.abs(e))[4])


out = {}
for eta in (1.0, 0.3, 0.1, 0.03, 0.01):
    row = {}
    Ls = [2, 3, 4, 5, 6, 8]
    mres = [float(np.sort(np.abs(np.linalg.eigvalsh(H(np.zeros(3), L, eta))))[0]) for L in Ls]
    good = [(L, m) for L, m in zip(Ls, mres) if m > 1e-14]
    row["leftover mass at k=0, L=" + ",".join(map(str, Ls))] = mres
    if len(good) >= 3:
        row["rate per place (fit)"] = float(-np.polyfit([x[0] for x in good], np.log([x[1] for x in good]), 1)[0])
    E, g, wall, gap = wall_pair(np.array([0.05, 0, 0]), 8, eta)
    row["k=0.05: speed |E|/|k|, |g5|, wall weight, next |E|"] = [E / 0.05, g, wall, gap]
    edge = {}
    for kk in (0.8, 1.0, 1.1, 1.2, 1.4):
        E, g, wall, gap = wall_pair(np.array([kk, 0, 0]), 8, eta)
        edge[f"{kk} (W={1-np.cos(kk):.2f})"] = {"E": round(E, 4), "|s|": round(float(np.sin(kk)), 4), "|g5|": round(g, 4), "wall": round(wall, 3)}
    row["along an axis, L=8"] = edge
    out[str(eta)] = row
print(json.dumps(out, indent=1)); json.dump(out, open("d8_out.json", "w"), indent=1)

# Second case: the walls scaled with the ring, M -> 0.5 eta (the domain-wall condition M < 2 r eta).
def H2(k, L, eta):
    global M
    M0 = M; M = 0.5 * eta
    try: return H(k, L, eta)
    finally: M = M0
out2 = {}
for eta in (1.0, 0.1, 0.01):
    L = 8; row = {}
    e0 = np.sort(np.abs(np.linalg.eigvalsh(H2(np.zeros(3), L, eta))))
    row["k=0: leftover mass, next |E| (ring-state gap), ratio gap/eta"] = [float(e0[0]), float(e0[4]), float(e0[4] / eta)]
    reg = {}
    for kk in (0.05, 0.1, 0.2, 0.45, 1.0):
        Hm = H2(np.array([kk, 0, 0]), L, eta); e, v = np.linalg.eigh(Hm)
        pos = np.where(e > 0)[0]; pos = pos[np.argsort(e[pos])][:2]
        P = v[:, pos]; g, c = np.linalg.eigh(P.conj().T @ np.kron(np.eye(2 * L), G5) @ P)
        psi = P @ c[0]; w = (np.abs(psi.reshape(2 * L, 4))**2).sum(1)
        reg[f"k={kk} (W={1-np.cos(kk):.4f})"] = {"E": round(float(e[pos[0]]), 5), "|s|": round(float(np.sin(kk)), 5),
                                                 "|g5|": round(float(abs(g[0])), 4), "wall": round(float(w[L-2:L+2].sum() + w[:2].sum() + w[-2:].sum()), 3)}
    row["along an axis"] = reg
    out2[str(eta)] = row
out["walls scaled, M = 0.5 eta"] = out2
print(json.dumps(out2, indent=1)); json.dump(out, open("d8_out.json", "w"), indent=1)
