"""D1: learned-map calibration of the free walk against continuum Dirac.

Model A: CO's step, H(k) = sum_j alpha_j sin k_j + beta (m + r sum_j (1 - cos k_j)), r = 1/2,
units hbar = c = l = 1. Positive-energy Euclidean two-point function on an L^3 torus:
    G_A(x, t) = (2/V) sum_k exp(i k.x) exp(-E_A(k) t),  E_A = sqrt(sum sin^2 k_j + M(k)^2)
Model B: continuum Dirac on the same momentum grid (k folded into (-pi, pi]):
    G_B(x, t) = Z (2/V) sum_k exp(i k.x) exp(-sqrt(m_B^2 + c_B^2 |k|^2) t)
Map: (m, r) -> (m_B, c_B, Z). Fitted on long times and distances (training set),
scored on short ones (held out). Prediction to check: m_B = m, c_B^2 = 1 + r m, Z = 1
(from E_A^2 = m^2 + k^2 (1 + r m) + O(k^4)).
Second stage: on the held-out set, allow B extra heavy species at the zone corners and
count how many a fit needs (penalty per species).
"""
import json
import numpy as np
from scipy.optimize import least_squares

L, R = 32, 0.5
k1 = 2 * np.pi * np.fft.fftfreq(L)            # in (-pi, pi]
KX, KY, KZ = np.meshgrid(k1, k1, k1, indexing="ij")
K2 = KX**2 + KY**2 + KZ**2
S2 = np.sin(KX)**2 + np.sin(KY)**2 + np.sin(KZ)**2
W = 3 - np.cos(KX) - np.cos(KY) - np.cos(KZ)
V = L**3

# sample points: displacements along an axis, a face diagonal and the body diagonal
XS = [(d, 0, 0) for d in range(0, 13)] + [(d, d, 0) for d in range(1, 8)] + [(d, d, d) for d in range(1, 6)]
T_TRAIN = np.arange(12, 31, 2)
T_TEST = np.arange(1, 7)


def corr(E, ts, Z=1.0):
    out = np.empty((len(ts), len(XS)))
    for i, t in enumerate(ts):
        g = np.real(np.fft.ifftn(np.exp(-E * t))) * 2 * Z   # ifftn already divides by V
        out[i] = [g[x] for x in XS]
    return out


def E_walk(m, r=R):
    return np.sqrt(S2 + (m + r * W)**2)


def E_dirac(mB, cB):
    return np.sqrt(mB**2 + cB**2 * K2)


def fit_map(m):
    GA_tr = corr(E_walk(m), T_TRAIN)

    def res(p):
        mB, cB, lnZ = p
        return ((corr(E_dirac(mB, cB), T_TRAIN, np.exp(lnZ)) - GA_tr) / np.abs(GA_tr)).ravel()

    sol = least_squares(res, [m * 1.1, 1.0, 0.0])
    mB, cB, lnZ = sol.x
    return mB, cB, np.exp(lnZ), np.sqrt(np.mean(sol.fun**2))


def rel_err(GA, GB):
    e = np.abs(GB - GA) / np.abs(GA)
    return float(np.median(e)), float(np.max(e))


results = {"L": L, "r": R, "masses": {}}
for m in (0.1, 0.2, 0.4):
    mB, cB, Z, rms = fit_map(m)
    pred = (m, np.sqrt(1 + R * m), 1.0)
    # held out: short times, with the fitted map and with the predicted (unfitted) map
    GA_te = corr(E_walk(m), T_TEST)
    fitted = rel_err(GA_te, corr(E_dirac(mB, cB), T_TEST, Z))
    predicted_tr = rel_err(corr(E_walk(m), T_TRAIN), corr(E_dirac(*pred[:2]), T_TRAIN, 1.0))
    per_t = [rel_err(GA_te[i:i+1], corr(E_dirac(mB, cB), T_TEST[i:i+1], Z))[0] for i in range(len(T_TEST))]
    results["masses"][str(m)] = {
        "fitted": {"m_B": mB, "c_B": cB, "Z": Z, "train_rms_rel": rms},
        "predicted": {"m_B": pred[0], "c_B": pred[1], "Z": 1.0},
        "train_err_with_predicted_map_median_max": predicted_tr,
        "heldout_err_fitted_map_median_max": fitted,
        "heldout_median_err_by_t": dict(zip(map(int, T_TEST), per_t)),
    }

# Stage 2 (m = 0.2): extra heavy species on the held-out set.
# Corner species with n components at pi: rest energy m + 2 r n, multiplicity 3, 3, 1.
m = 0.2
mB, cB, Z, _ = fit_map(m)
GA_te = corr(E_walk(m), T_TEST)
base = corr(E_dirac(mB, cB), T_TEST, Z)
corners = []
for n in (1, 2, 3):
    for c in [(a, b, d) for a in (0, 1) for b in (0, 1) for d in (0, 1) if a + b + d == n]:
        # fold distance to the corner into (-pi, pi]
        dq = [np.angle(np.exp(1j * ((KX, KY, KZ)[j] - np.pi * c[j]))) for j in range(3)]
        corners.append((n, dq[0]**2 + dq[1]**2 + dq[2]**2))


def species_corr(M, q2, ts):
    return corr(np.sqrt(M**2 + q2), ts)


stage2 = {}
for nmax in (0, 1, 2, 3):
    use = [(n, q2) for n, q2 in corners if n <= nmax]
    if not use:
        stage2[nmax] = {"species": 0, "heldout_median_max": rel_err(GA_te, base)}
        continue
    comps = [species_corr(m + 2 * R * n, q2, T_TEST) for n, q2 in use]

    def res(w):
        GB = base + sum(wi * ci for wi, ci in zip(w, comps))
        return ((GB - GA_te) / np.abs(GA_te)).ravel()

    sol = least_squares(res, np.ones(len(comps)) * 0.1)
    stage2[nmax] = {"species": len(use), "weights": [float(w) for w in sol.x],
                    "heldout_median_max": rel_err(GA_te, base + sum(w * c for w, c in zip(sol.x, comps)))}
results["stage2_m0.2"] = stage2

print(json.dumps(results, indent=1, default=float))
with open("d1_out.json", "w") as f:
    json.dump(results, f, indent=1, default=float)
