"""D3: an exact chiral symmetry of the massless step, after Gioia and Thorngren (arXiv:2503.07708).

The step's generator at m = 0: H(k) = s(k).alpha + M(k) beta, s_j = sin k_j, M = r W(k),
W = sum_j (1 - cos k_j), r = 1/2, E^2 = s^2 + M^2. Gamma5 = i a1 a2 a3 commutes with alpha_j and
anticommutes with beta (B4's conventions). Candidate generator: gamma5 projected onto H's two
energy bands,
    S(k) = P+ g5 P+ + P- g5 P-  =  g5 (s^2 + M (s.alpha) beta) / E^2,   P+- = (1 +- H/E)/2.
Checks: [S, H] = 0 at every k (so S commutes with the flow step U = exp(-i tau H)); S -> g5 at
the light node k -> 0; S = 0 at all seven corners; S^2 = (s^2/E^2) 1 (not quantized); real-space
range of S (how fast its kernel falls with distance). Also: its range with a mass m.
Note: since H^2 = E^2, P+ O P+ + P- O P- commutes with H (and U) for any O; those two checks are
consistency checks of the code, not results.
"""
import json
import numpy as np

s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
A = [np.kron(sx, s) for s in (sx, sy, sz)]; B = np.kron(sz, s0)
G5 = 1j * A[0] @ A[1] @ A[2]
assert all(np.allclose(G5 @ a, a @ G5) for a in A) and np.allclose(G5 @ B, -B @ G5)
r = 0.5
out = {}


def parts(k, m=0.0):
    s = np.sin(k); M = m + r * np.sum(1 - np.cos(k))
    return s, M


def H(k, m=0.0):
    s, M = parts(k, m)
    return sum(s[j] * A[j] for j in range(3)) + M * B


def S_closed(k, m=0.0):
    s, M = parts(k, m); E2 = s @ s + M**2
    return G5 @ ((s @ s) * np.eye(4) + M * sum(s[j] * A[j] for j in range(3)) @ B) / E2


def S_proj(k, m=0.0):
    h = H(k, m); e, v = np.linalg.eigh(h)
    Pp = v[:, e > 0] @ v[:, e > 0].conj().T; Pm = np.eye(4) - Pp
    return Pp @ G5 @ Pp + Pm @ G5 @ Pm


rng = np.random.default_rng(1)
ks = rng.uniform(-np.pi, np.pi, (2000, 3))
out["max_|[S,H]|_random_k"] = float(max(np.abs(S_closed(k) @ H(k) - H(k) @ S_closed(k)).max() for k in ks))
out["max_|S_closed - S_projected|"] = float(max(np.abs(S_closed(k) - S_proj(k)).max() for k in ks))
out["max_|S^2 - s^2/E^2|"] = float(max(np.abs(S_closed(k) @ S_closed(k) - (np.sin(k) @ np.sin(k)) / (np.sin(k) @ np.sin(k) + parts(k)[1]**2) * np.eye(4)).max() for k in ks))
out["|S - g5| near the node"] = {str(e): float(np.abs(S_closed(np.array([e, 0.3 * e, -0.7 * e])) - G5).max()) for e in (1e-1, 1e-2, 1e-3)}
corners = [np.pi * np.array(c, float) for c in [(a, b, d) for a in (0, 1) for b in (0, 1) for d in (0, 1)] if any(c)]
out["max_|S| at the seven corners"] = float(max(np.abs(S_closed(c + 1e-12)).max() for c in corners))
out["max_|U S U^+ - S|, tau_f = 0.4"] = float(max(np.abs((lambda U: U @ S_closed(k) @ U.conj().T)(
    (lambda e, v: v @ np.diag(np.exp(-1j * 0.4 * e)) @ v.conj().T)(*np.linalg.eigh(H(k)))) - S_closed(k)).max() for k in ks[:300]))


# real-space range: kernel S(x) = (1/V) sum_k e^{ikx} S(k) on an N^3 torus, its norm along an axis and a body diagonal
def kernel_decay(Sfun, N):
    k1 = 2 * np.pi * np.fft.fftfreq(N); Sk = np.empty((N, N, N, 4, 4), complex)
    for a, kx in enumerate(k1):
        for b, ky in enumerate(k1):
            for c, kz in enumerate(k1):
                k = np.array([kx, ky, kz])
                Sk[a, b, c] = Sfun(k) if (a or b or c) else G5   # S(0) set to its limit g5
    Sx = np.fft.ifftn(Sk, axes=(0, 1, 2))
    nrm = np.linalg.norm(Sx.reshape(N, N, N, 16), axis=-1)
    axis = [float(nrm[d, 0, 0]) for d in range(N // 2)]
    diag = [float(nrm[d, d, d]) for d in range(N // 2)]
    return axis, diag


N = 48
ax, dg = kernel_decay(S_closed, N)
d = np.arange(4, 20)
out["S_kernel_axis"] = ax; out["S_kernel_diag"] = dg
out["axis power-law slope, d = 4..19"] = float(np.polyfit(np.log(d), np.log(np.array(ax)[d]), 1)[0])
out["axis exponential slope, d = 4..19"] = float(np.polyfit(d, np.log(np.array(ax)[d]), 1)[0])
out["diag power-law slope, d = 2..11"] = float(np.polyfit(np.log(np.arange(2, 12)), np.log(np.array(dg)[2:12]), 1)[0])
# finite-size check of the far tail
ax2, _ = kernel_decay(S_closed, 32)
out["axis kernel N=32 vs N=48 at d = 4, 8, 12"] = [[ax2[i], ax[i]] for i in (4, 8, 12)]

# with mass m = 0.2: S(k) is analytic everywhere, but S(0) = 0 (the mass breaks chirality); range only
axm, _ = kernel_decay(lambda k: S_closed(k, 0.2), N)
out["massive m=0.2: axis kernel d = 2, 6, 10, 14"] = [axm[i] for i in (2, 6, 10, 14)]
out["massive m=0.2: axis exponential slope d = 4..19"] = float(np.polyfit(d, np.log(np.array(axm)[d]), 1)[0])
print(json.dumps({k: v for k, v in out.items() if not k.startswith("S_kernel")}, indent=1))
json.dump(out, open("d3_out.json", "w"), indent=1)
