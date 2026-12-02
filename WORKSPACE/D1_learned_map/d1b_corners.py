"""D1b: the copies test redone, each species kept to its own corner cell of the zone.

Model A: the step's positive-energy Euclidean two-point function, as in D1 (L = 32, r = 1/2, m = 0.2).
Model B: eight continuum species, one per corner cell (k assigned to the nearest corner c in
{0, pi}^3, distance folded), each with the step's own quadratic expansion about its corner:
    E_c^2 = M0^2 + (1 + r M0) q_u^2 + (1 - r M0) q_f^2,   M0 = m + 2 r n,
q_u the momentum along unflipped directions, q_f along flipped ones (n of them).
Each species carries a weight w_c (expected near 1). Compared: the light species alone
over the whole zone (D1's map), the light species alone in its own cell, and all eight.
Weights fitted on t = 3..6, scored on t = 1..2 (held out) and t = 3..6 (in sample).
"""
import json
import numpy as np
from scipy.optimize import least_squares

L, R, m = 32, 0.5, 0.2
k1 = 2 * np.pi * np.fft.fftfreq(L)
K = np.meshgrid(k1, k1, k1, indexing="ij")
S2 = sum(np.sin(k)**2 for k in K)
W = sum(1 - np.cos(k) for k in K)
XS = [(d, 0, 0) for d in range(0, 13)] + [(d, d, 0) for d in range(1, 8)] + [(d, d, d) for d in range(1, 6)]
T_FIT, T_HOLD = np.arange(3, 7), np.arange(1, 3)


def corr(field, ts):
    out = np.empty((len(ts), len(XS)))
    for i, t in enumerate(ts):
        g = np.real(np.fft.ifftn(field(t))) * 2
        out[i] = [g[x] for x in XS]
    return out


E_A = np.sqrt(S2 + (m + R * W)**2)
corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
fold = lambda x: np.angle(np.exp(1j * x))
dq = {c: [fold(K[j] - np.pi * c[j]) for j in range(3)] for c in corners}
dist = np.stack([sum(d**2 for d in dq[c]) for c in corners])
owner = np.argmin(dist, axis=0)


def species_E(c):
    n = sum(c); M0 = m + 2 * R * n
    qf2 = sum(dq[c][j]**2 for j in range(3) if c[j]); qu2 = sum(dq[c][j]**2 for j in range(3) if not c[j])
    return np.sqrt(M0**2 + (1 + R * M0) * qu2 + (1 - R * M0) * qf2)


masks = [(owner == i) for i in range(8)]
with np.errstate(invalid='ignore'):
    Es = [np.where(masks[i], species_E(c), np.inf) for i, c in enumerate(corners)]  # each species only in its own cell
assert all(np.all(np.isfinite(Es[i][masks[i]])) for i in range(8))
comp = lambda i, ts: corr(lambda t: np.exp(-Es[i] * t), ts)
A_fit, A_hold = corr(lambda t: np.exp(-E_A * t), T_FIT), corr(lambda t: np.exp(-E_A * t), T_HOLD)


def err(GA, GB):
    e = np.abs(GB - GA) / np.abs(GA)
    return [float(np.median(e)), float(np.max(e))]


out = {}
# D1's map: light species over the whole zone, unfitted (m_B = m, c_B = sqrt(1 + r m))
E_whole = np.sqrt(m**2 + (1 + R * m) * sum(d**2 for d in dq[(0, 0, 0)]))
out["light_whole_zone"] = {"in_sample": err(A_fit, corr(lambda t: np.exp(-E_whole * t), T_FIT)),
                           "held_out": err(A_hold, corr(lambda t: np.exp(-E_whole * t), T_HOLD))}
out["light_own_cell"] = {"in_sample": err(A_fit, comp(0, T_FIT)), "held_out": err(A_hold, comp(0, T_HOLD))}
C_fit = [comp(i, T_FIT) for i in range(8)]; C_hold = [comp(i, T_HOLD) for i in range(8)]
for label, w0 in (("eight_species_weights_1", np.ones(8)),):
    out[label] = {"in_sample": err(A_fit, sum(w * c for w, c in zip(w0, C_fit))),
                  "held_out": err(A_hold, sum(w * c for w, c in zip(w0, C_hold)))}
sol = least_squares(lambda w: ((sum(wi * c for wi, c in zip(w, C_fit)) - A_fit) / np.abs(A_fit)).ravel(), np.ones(8))
out["eight_species_fitted"] = {"weights": dict(zip(map(str, corners), map(float, sol.x))),
                               "in_sample": err(A_fit, sum(w * c for w, c in zip(sol.x, C_fit))),
                               "held_out": err(A_hold, sum(w * c for w, c in zip(sol.x, C_hold)))}
# share of the short-time correlator carried by the corner cells in model A itself
for t in (1, 3, 6):
    full = corr(lambda tt: np.exp(-E_A * tt), [t]); light = corr(lambda tt: masks[0] * np.exp(-E_A * tt), [t])
    out[f"corner_share_at_x0_t{t}"] = float(1 - light[0, 0] / full[0, 0])
# control: the light species against the step's own light cell only (no corners on either side)
A_cell_hold = corr(lambda t: masks[0] * np.exp(-E_A * t), T_HOLD)
out["control_light_cell_vs_step_light_cell_held_out"] = err(A_cell_hold, comp(0, T_HOLD))
out["control_by_t"] = {int(t): err(corr(lambda tt: masks[0] * np.exp(-E_A * tt), [t]), comp(0, [t]))[0] for t in T_HOLD}
print(json.dumps(out, indent=1))
json.dump(out, open("d1b_out.json", "w"), indent=1)
