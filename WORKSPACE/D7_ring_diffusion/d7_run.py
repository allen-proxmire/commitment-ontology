"""D7: a field sourced on one wall and spread across the inner ring by a diffusion.

Static form: ratio hopping in steady state makes the carried quantity harmonic on the web
(possibility: ln P harmonic). Take a field phi held at its source value A(k) on the wall at s = 0
and harmonic everywhere else on a ring of 2L places (3 space directions periodic, momentum k).
Lattice Laplacian: phi(s+1) + phi(s-1) - 2 phi(s) = W2(k) phi(s), W2 = 2 sum_j (1 - cos k_j).
Exact solution: phi(s) = A cosh(kap (L - s)) / cosh(kap L), cosh kap = 1 + W2/2.
Transfer to the far wall (s = L): T(k) = 1 / cosh(kap L).
Compared with Grabowska-Kaplan's gradient flow, T_GK = exp(-W2 t), t the flow time at the far wall.
Real-time version: d phi/dt = D (lattice Laplacian) with the source oscillating at omega:
the s-profile decays with cosh kap = 1 + W2/2 + i omega/(2D) (per place, D in places^2 per tick).
Checked by direct linear solve.
"""
import json
import numpy as np


def solve(L, W2, extra=0.0):
    n = 2 * L; M = np.zeros((n - 1, n - 1), complex); b = np.zeros(n - 1, complex)
    for i in range(n - 1):            # unknowns s = 1..2L-1; s = 0 held at A = 1
        M[i, i] = -2 - W2 - extra
        if i > 0: M[i, i - 1] = 1
        if i < n - 2: M[i, i + 1] = 1
    b[0] -= 1; b[-1] -= 1             # s = 0 is next to both s = 1 and s = 2L-1 (ring)
    return np.linalg.solve(M, b)       # phi(s), s = 1..2L-1


out = {"static": {}, "real_time": {}}
for L in (8, 16):
    rows = []
    for kk in (0.0, 0.05, 0.1, 0.2, 0.5, 1.0, np.pi):
        W2 = 2 * (1 - np.cos(kk))     # k along one axis
        phi = solve(L, W2); T_num = float(abs(phi[L - 1]))
        kap = np.arccosh(1 + W2 / 2); T_ex = float(1 / np.cosh(kap * L))
        rows.append({"k": float(kk), "T_far_numeric": T_num, "T_exact": T_ex, "|k| L": float(kk * L),
                     "GK exp(-W2 t), t = L^2/4": float(np.exp(-W2 * L**2 / 4))})
    out["static"][f"L={L}"] = rows
# real time: oscillating source, D = 1 (places^2 per tick), k = 0
for L in (8,):
    rows = []
    for om in (0.0, 0.01, 0.1, 1.0):
        phi = solve(L, 0.0, extra=1j * om / 1.0)
        rows.append({"omega (per tick, D=1)": om, "|T_far|": float(abs(phi[L - 1]))})
    out["real_time"][f"L={L}, k=0"] = rows
print(json.dumps(out, indent=1)); json.dump(out, open("d7_out.json", "w"), indent=1)
