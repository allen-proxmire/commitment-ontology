"""D6: what exchanges the two walls of the inner ring.

B4's ring Hamiltonian H(k) (3 space directions x ring of 2L places, mass +M on places 0..L-1,
-M on L..2L-1, r = 1/2). Checks:
 (a) ring parity: Pi = (ring reflection s -> L-1-s) x beta, with k -> -k. Pi H(k) Pi^+ = H(-k)?
 (b) Pi maps a wall state to the other wall and flips gamma5.
 (c) ring reflection alone, or space parity alone: symmetries?
 (d) charge conjugation C H(k) C^+ = -H(-k)^*: site-local, or only with the ring reflection?
 (e) the product C.Pi: does it keep each wall?
"""
import json
import numpy as np
from scipy.linalg import null_space
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
A = [np.kron(sx, s) for s in (sx, sy, sz)]; B = np.kron(sz, s0)
G5 = 1j * A[0] @ A[1] @ A[2]; A4 = 1j * G5 @ B
r, M, L = 0.5, 0.5, 12; n = 2 * L


def H(k):
    ms = np.where(np.arange(n) < L, M, -M); Hm = np.zeros((4 * n, 4 * n), complex)
    kin = sum(np.sin(k[j]) * A[j] for j in range(3)); wil = r * sum(1 - np.cos(k[j]) for j in range(3))
    hop = A4 / (2j) - (r / 2) * B
    for s in range(n):
        Hm[4*s:4*s+4, 4*s:4*s+4] = kin + (ms[s] + wil + r) * B
        t = (s + 1) % n
        Hm[4*t:4*t+4, 4*s:4*s+4] += hop; Hm[4*s:4*s+4, 4*t:4*t+4] += hop.conj().T
    return Hm


R = np.zeros((n, n)); [R.__setitem__(((L - 1 - s) % n, s), 1) for s in range(n)]
Pi = np.kron(R, B)
rng = np.random.default_rng(3); ks = rng.uniform(-np.pi, np.pi, (50, 3))
out = {}
out["(a) max |Pi H(k) Pi^+ - H(-k)|"] = float(max(np.abs(Pi @ H(k) @ Pi.T - H(-k)).max() for k in ks))
out["(c) ring reflection alone, best 4x4 matrix: max |(R x 1) H(k) (R x 1)^+ - H(k)|"] = float(max(np.abs(np.kron(R, np.eye(4)) @ H(k) @ np.kron(R, np.eye(4)).T - H(k)).max() for k in ks))
out["(c) space parity alone: max |(1 x beta) H(k) (1 x beta) - H(-k)|"] = float(max(np.abs(np.kron(np.eye(n), B) @ H(k) @ np.kron(np.eye(n), B) - H(-k)).max() for k in ks))
# is there ANY 4x4 X with (R x X) H(k) (R x X)^+ = H(k) for all k (reflection without k -> -k)?  needs
# X a_j = a_j X, X beta = beta X, X A4 = -A4 X
eq = [np.kron(np.eye(4), a.T) - np.kron(a, np.eye(4)) for a in A + [B]] + [np.kron(np.eye(4), A4.T) + np.kron(A4, np.eye(4))]
out["(c) 4x4 matrices making ring reflection alone a symmetry"] = int(null_space(np.vstack(eq)).shape[1])

# (b) wall states at small k
k = np.array([0.05, 0.02, -0.03]); e, v = np.linalg.eigh(H(k)); pos = np.where(e > 0)[0][:2]
P = v[:, pos]; G5b = np.kron(np.eye(n), G5); g, c = np.linalg.eigh(P.conj().T @ G5b @ P)
psi = P @ c[:, 0]; w = (np.abs(psi.reshape(n, 4))**2).sum(1)
wallA = float(w[L-4:L+4].sum()); wallB = float(w[:4].sum() + w[-4:].sum())
phi = Pi @ psi; w2 = (np.abs(phi.reshape(n, 4))**2).sum(1)
out["(b) state: g5, weight at wall (L-1|L), at wall (2L-1|0)"] = [float(g[0]), wallA, wallB]
out["(b) its image: g5, weight at wall (L-1|L), at wall (2L-1|0)"] = [float(np.real(np.vdot(phi, G5b @ phi))), float(w2[L-4:L+4].sum()), float(w2[:4].sum() + w2[-4:].sum())]
out["(b) image is an eigenstate of H(-k) with the same energy"] = float(np.linalg.norm(H(-k) @ phi - e[pos[0]] * phi))

# (d) charge conjugation. Site-local: C a_j = a_j^* C, C beta = -beta^* C, C A4 = A4^* C
eq = [np.kron(np.eye(4), a.T) - np.kron(a.conj(), np.eye(4)) for a in A + [A4]] + [np.kron(np.eye(4), B.T) + np.kron(B.conj(), np.eye(4))]
out["(d) site-local C: solutions"] = int(null_space(np.vstack(eq)).shape[1])
# with the ring reflection: C a_j = a_j^* C, C beta = -beta^* C, C A4 = -A4^* C
eq = [np.kron(np.eye(4), a.T) - np.kron(a.conj(), np.eye(4)) for a in A] + [np.kron(np.eye(4), X.T) + np.kron(X.conj(), np.eye(4)) for X in (B, A4)]
ns = null_space(np.vstack(eq)); out["(d) C with the ring reflection: solutions"] = int(ns.shape[1])
C = ns[:, 0].reshape(4, 4); C /= np.sqrt(abs(np.trace(C @ C.conj().T)) / 4); Cb = np.kron(R, C)
out["(d) max |(R x C) H(k) (R x C)^+ + H(-k)^*|"] = float(max(np.abs(Cb @ H(k) @ Cb.conj().T + H(-k).conj()).max() for k in ks))
# (e) the product of the two: site-local (R^2 = 1), so it keeps each wall
CP = Cb @ Pi
out["(e) C.Pi is site-local (no reflection left)"] = bool(np.allclose(CP, np.kron(np.eye(n), C @ B)))
out["(e) max |(C.Pi) H(k) (C.Pi)^+ + H(k)^*|"] = float(max(np.abs(CP @ H(k) @ CP.conj().T + H(k).conj()).max() for k in ks))
print(json.dumps(out, indent=1)); json.dump(out, open("d6_out.json", "w"), indent=1)

# (f) a spin-blind directed hop around the ring, eps * (S - S^+)/(2i) x 1: odd under the ring reflection.
# (Pi with time reversal, and Pi with gamma5, survive it; found in the post-run check, not computed here.)
def Hd(k, eps, LL=L):
    nn = 2 * LL; ms = np.where(np.arange(nn) < LL, M, -M); Hm = np.zeros((4 * nn, 4 * nn), complex)
    kin = sum(np.sin(k[j]) * A[j] for j in range(3)); wil = r * sum(1 - np.cos(k[j]) for j in range(3))
    hop = A4 / (2j) - (r / 2) * B + eps * np.eye(4) / (2j)
    for s in range(nn):
        Hm[4*s:4*s+4, 4*s:4*s+4] = kin + (ms[s] + wil + r) * B
        t = (s + 1) % nn
        Hm[4*t:4*t+4, 4*s:4*s+4] += hop; Hm[4*s:4*s+4, 4*t:4*t+4] += hop.conj().T
    return Hm
f = {}
for eps in (0.0, 0.1, 0.3):
    Pi_break = float(max(np.abs(Pi @ Hd(k, eps) @ Pi.T - Hd(-k, eps)).max() for k in ks[:10]))
    rows = {}
    for kk in (0.05, 0.3):
        kv = np.array([kk, 0, 0]); e, v = np.linalg.eigh(Hd(kv, eps)); idx = np.argsort(np.abs(e))[:4]
        Pm = v[:, idx]; g, c = np.linalg.eigh(Pm.conj().T @ G5b @ Pm)
        for j in (0, 3):
            psi = Pm @ c[:, j]; w = (np.abs(psi.reshape(n, 4))**2).sum(1)
            # the lowest four are two degenerate pairs: energy magnitude from H^2
            E = float(np.sqrt(np.real(np.vdot(psi, Hd(kv, eps) @ Hd(kv, eps) @ psi))))
            s_axis = np.arange(n); centre = (L - 0.5) if w[L-4:L+4].sum() > 0.5 else -0.5
            d = np.minimum(np.abs(s_axis - centre), n - np.abs(s_axis - centre))
            rows[f"k={kk}, g5={g[j]:+.3f}"] = {"|E|": round(E, 6), "wall": "L-1|L" if centre > 0 else "2L-1|0", "width (rms places)": round(float(np.sqrt((w * d**2).sum())), 4)}
    mleft = {}
    for LL in (6, 8, 10):
        e = np.linalg.eigvalsh(Hd(np.zeros(3), eps, LL)); mleft[LL] = float(np.sort(np.abs(e))[0])
    f[str(eps)] = {"max |Pi H Pi^+ - H(-k)|": Pi_break, "wall states": rows, "leftover mass at k=0, L=6,8,10": mleft}
out["(f) directed hop around the ring"] = f
print(json.dumps(out["(f) directed hop around the ring"], indent=1)); json.dump(out, open("d6_out.json", "w"), indent=1)
