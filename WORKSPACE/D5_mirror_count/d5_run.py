"""D5: anomaly count for one generation, with and without a right-handed neutrino.

All fields as left-handed Weyl: (name, colour dim, weak dim, Y, B-L).
Symmetric mass generation can gap a set of chiral fermions only if every anomaly of the
symmetry kept vanishes. Exact arithmetic.
"""
from fractions import Fraction as F
import json
gen = [("Q", 3, 2, F(1, 6), F(1, 3)), ("u^c", 3, 1, F(-2, 3), F(-1, 3)), ("d^c", 3, 1, F(1, 3), F(-1, 3)),
       ("L", 1, 2, F(-1, 2), F(-1)), ("e^c", 1, 1, F(1), F(1)), ("nu^c", 1, 1, F(0), F(1))]
out = {}
for label, fields in (("with nu^c (16)", gen), ("without nu^c (15)", gen[:-1])):
    n = lambda f: f[1] * f[2]
    col = lambda f: (1 if f[0] == "Q" else -1 if f[1] == 3 else 0)  # SU(3)^3: 3 counts +1, 3bar -1 (per weak component)
    r = {
        "Weyl fermions": sum(n(f) for f in fields),
        "weak doublets (Witten: must be even)": sum(f[1] for f in fields if f[2] == 2),
        "sum Y (gravity^2 Y)": sum(n(f) * f[3] for f in fields),
        "sum Y^3": sum(n(f) * f[3]**3 for f in fields),
        "SU(2)^2 Y": sum(f[1] * f[3] for f in fields if f[2] == 2),
        "SU(3)^2 Y": sum(f[2] * f[3] for f in fields if f[1] == 3),
        "SU(3)^3": sum(f[2] * col(f) for f in fields),
        "sum (B-L) (gravity^2 (B-L))": sum(n(f) * f[4] for f in fields),
        "sum (B-L)^3": sum(n(f) * f[4]**3 for f in fields),
        "Y^2 (B-L)": sum(n(f) * f[3]**2 * f[4] for f in fields),
        "Y (B-L)^2": sum(n(f) * f[3] * f[4]**2 for f in fields),
        "SU(2)^2 (B-L)": sum(f[1] * f[4] for f in fields if f[2] == 2),
        "SU(3)^2 (B-L)": sum(f[2] * f[4] for f in fields if f[1] == 3),
    }
    out[label] = {k: str(v) for k, v in r.items()}
print(json.dumps(out, indent=1)); json.dump(out, open("d5_out.json", "w"), indent=1)
