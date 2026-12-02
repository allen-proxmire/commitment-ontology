"""D4: Gioia-Thorngren's Weyl-doublet charges (arXiv:2503.07708) on CO's step.

Their construction: a particle-hole (BdG) doubled Hamiltonian of the form 1_tau (x) h(k), which needs
h(k) = -h(-k)^* up to a fixed unitary C (charge conjugation); then
    S0 = tau^z (fermion number, on-site),  S1(k) = cos k_z tau^z + sin k_z tau^x  (not on-site)
both commute with it, both square to 1 (quantized), and they do not commute. At a light node at
k_z = K the pair reduces to tau^z and cos K tau^z + sin K tau^x, which span su(2) unless K = 0, pi.

On CO's step, h(k) = s.alpha + (m + r W) beta (+ b Sigma_z, a fixed direction at each place),
r = 1/2. Checks:
 (a) a unitary C with C h(k) C^+ = -h(-k)^*, with and without b;
 (b) [S1, H_BdG] = 0, S1^2 = 1, [S0, S1] != 0;
 (c) b = 0: light node at k = 0 only, where S1 = S0 (no su(2));
 (d) b > 0, m = 0: Weyl nodes at k_z = +-K; their handedness; S0, S1 at the nodes span su(2);
 (e) which states the low-energy doublet pairs: their fermion number.
"""
import json
import numpy as np
from scipy.linalg import null_space

s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
A = [np.kron(sx, s) for s in (sx, sy, sz)]; B = np.kron(sz, s0)
G5 = 1j * A[0] @ A[1] @ A[2]; SZ = -1j * A[0] @ A[1]
r = 0.5
out = {}


def h(k, m=0.0, b=0.0):
    s = np.sin(k); M = m + r * np.sum(1 - np.cos(k))
    return sum(s[j] * A[j] for j in range(3)) + M * B + b * SZ


# (a) solve C X C^+ = -Xbar for the generators: C alpha_j = alpha_j^* C, C beta = -beta^* C, C SZ = -SZ^* C
eqs = []
for X, sign in [(A[0], 1), (A[1], 1), (A[2], 1), (B, -1), (SZ, -1)]:
    # C X - sign X^* C = 0, as a linear map on vec(C) (row-major)
    eqs.append(np.kron(np.eye(4), X.T) - sign * np.kron(X.conj(), np.eye(4)))
ns = null_space(np.vstack(eqs))
C = ns[:, 0].reshape(4, 4); C = C / np.sqrt(np.abs(np.trace(C @ C.conj().T)) / 4)
out["(a) solutions for C"] = int(ns.shape[1])
out["(a) C unitary"] = bool(np.allclose(C @ C.conj().T, np.eye(4)))
rng = np.random.default_rng(2)
ks = rng.uniform(-np.pi, np.pi, (500, 3))
out["(a) max |C h C^+ + h(-k)^*|, m=0.3, b=0.4"] = float(max(np.abs(C @ h(k, 0.3, 0.4) @ C.conj().T + h(-k, 0.3, 0.4).conj()).max() for k in ks))

# BdG in the basis (c_k, C-rotated c_{-k}^dagger): H_BdG = diag(h(k), -h(-k)^*) -> 1_tau (x) h(k)
tz = np.kron(sz, np.eye(4)); tx = np.kron(sx, np.eye(4))
W = np.kron(np.diag([1, 0]), np.eye(4)) + np.kron(np.diag([0, 1]), C)


def HBdG(k, m=0.0, b=0.0):
    raw = np.block([[h(k, m, b), np.zeros((4, 4))], [np.zeros((4, 4)), -h(-k, m, b).conj()]])
    return W @ raw @ W.conj().T


S1 = lambda k: np.cos(k[2]) * tz + np.sin(k[2]) * tx
out["(b) max |[S1, H_BdG]|"] = float(max(np.abs(S1(k) @ HBdG(k, 0.3, 0.4) - HBdG(k, 0.3, 0.4) @ S1(k)).max() for k in ks))
out["(b) max |S1^2 - 1|"] = float(max(np.abs(S1(k) @ S1(k) - np.eye(8)).max() for k in ks))
out["(b) |[S0, S1]| at k_z = 1"] = float(np.abs(tz @ S1(np.array([0, 0, 1.])) - S1(np.array([0, 0, 1.])) @ tz).max())

# (c) b = 0, m = 0: zero-energy points on a 64^3 grid
k1 = 2 * np.pi * np.arange(64) / 64 - np.pi
E0 = [(abs(np.linalg.eigvalsh(h(np.array([x, y, z])))).min(), (x, y, z)) for x in k1[::4] for y in k1[::4] for z in k1[::4]]
out["(c) b=0: points with min|E| < 1e-9 (coarse grid)"] = [list(map(float, p)) for e, p in E0 if e < 1e-9]
out["(c) b=0: S1 - S0 at k = 0"] = float(np.abs(S1(np.zeros(3)) - tz).max())

# (d) b > 0, m = 0: nodes on the k_z axis where sin^2 K + r^2 (1 - cos K)^2 = b^2
res = {}
for b in (0.1, 0.3):
    from scipy.optimize import brentq
    K = float(brentq(lambda z: np.sin(z)**2 + r**2 * (1 - np.cos(z))**2 - b**2, 1e-9, np.pi / 2))
    assert np.abs(np.linalg.eigvalsh(h(np.array([0, 0, K]), 0, b))).min() < 1e-12
    # handedness of each node: sign of det of the 2x2 velocity matrix in the zero-energy pair
    hand = {}
    for kz in (K, -K):
        k0 = np.array([0, 0, kz]); ev, V = np.linalg.eigh(h(k0, 0, b)); P = V[:, np.argsort(np.abs(ev))[:2]]
        d = 1e-6; vel = []
        for j in range(3):
            dk = np.zeros(3); dk[j] = d
            vel.append((P.conj().T @ (h(k0 + dk, 0, b) - h(k0 - dk, 0, b)) @ P) / (2 * d))
        paul = [sx, sy, sz]
        Vm = np.array([[np.real(np.trace(vel[j] @ p)) / 2 for p in paul] for j in range(3)])
        hand[f"{kz:+.4f}"] = int(np.sign(np.linalg.det(Vm)))
    # low-energy generators at the nodes: S1(+-K) restricted; do tz and S1(K) close into su(2)?
    g1 = tz; g2 = S1(np.array([0, 0, K]))
    g3 = (g1 @ g2 - g2 @ g1) / 2j
    lin_indep = np.linalg.matrix_rank(np.array([g.ravel() for g in (g1, g2, g3)])) == 3
    res[str(b)] = {"K": K, "handedness at +K, -K": hand, "tau^z, S1(K), [.,.] independent (su(2) spans)": bool(lin_indep),
                   "cos K": float(np.cos(K))}
out["(d) b > 0, m = 0"] = res

# (e) the doublet: S0 = tau^z is fermion number (+1 on particles, -1 on the conjugated holes); the su(2) at a
# node rotates a particle state into a hole state of the same node
k0 = np.array([0, 0, res["0.3"]["K"]]); ev, V = np.linalg.eigh(HBdG(k0, 0, 0.3)); zero = V[:, np.abs(ev) < 1e-6]
nums = np.linalg.eigvalsh(zero.conj().T @ tz @ zero)
out["(e) fermion number (tau^z) on the zero-energy doublet at +K, b=0.3"] = [float(x) for x in nums]
print(json.dumps(out, indent=1))
json.dump(out, open("d4_out.json", "w"), indent=1)
