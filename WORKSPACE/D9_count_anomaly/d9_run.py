"""D9: which number a mirror-gapping contact must break, and which contacts do it.

One generation as left-handed Weyl fields (colour dim, weak dim, Y, B, L), with nu^c.
A contact can gap the mirrors symmetrically only if every symmetry it keeps is anomaly-free.
Checked for: the particle count N = 3B + L (CO's net count, kept by C6), B + L, B - L, and the
overall phase of all sixteen left-handed fields (kept by any contact that depends only on how much
is at a place). Then: the lowest contacts that change B + L and keep Y, colour and B - L.
"""
from fractions import Fraction as F
import json
gen = [("Q", 3, 2, F(1, 6), F(1, 3), F(0)), ("u^c", 3, 1, F(-2, 3), F(-1, 3), F(0)), ("d^c", 3, 1, F(1, 3), F(-1, 3), F(0)),
       ("L", 1, 2, F(-1, 2), F(0), F(1)), ("e^c", 1, 1, F(1), F(0), F(-1)), ("nu^c", 1, 1, F(0), F(0), F(-1))]
charges = {"N = 3B + L (count)": lambda f: 3 * f[4] + f[5], "B + L": lambda f: f[4] + f[5], "B - L": lambda f: f[4] - f[5],
           "overall phase of all 16": lambda f: F(1)}
out = {}
for name, q in charges.items():
    n = lambda f: f[1] * f[2]
    out[name] = {
        "sum q (gravity^2)": str(sum(n(f) * q(f) for f in gen)),
        "sum q^3": str(sum(n(f) * q(f)**3 for f in gen)),
        "SU(2)^2 q": str(sum(f[1] * q(f) for f in gen if f[2] == 2)),
        "SU(3)^2 q": str(sum(f[2] * q(f) * 1 for f in gen if f[1] == 3)),
        "Y^2 q": str(sum(n(f) * f[3]**2 * q(f) for f in gen)),
    }
# contacts: products of left-handed fields (a contact of four fields, colour contracted with epsilon)
contacts = {"Q Q Q L": ["Q", "Q", "Q", "L"], "u^c u^c d^c e^c": ["u^c", "u^c", "d^c", "e^c"],
            "Q Q u^c* e^c*": None, "nu^c nu^c (pair)": ["nu^c", "nu^c"]}
get = {f[0]: f for f in gen}
cs = {}
for name, fl in contacts.items():
    if fl is None:  # Q Q (u^c)^dagger (e^c)^dagger: dagger flips charges
        Y = 2 * get["Q"][3] - get["u^c"][3] - get["e^c"][3]; B = 2 * get["Q"][4] - get["u^c"][4] - get["e^c"][4]; L = 2 * get["Q"][5] - get["u^c"][5] - get["e^c"][5]
    else:
        Y = sum(get[x][3] for x in fl); B = sum(get[x][4] for x in fl); L = sum(get[x][5] for x in fl)
    cs[name] = {"Y": str(Y), "delta B": str(B), "delta L": str(L), "delta (B-L)": str(B - L), "delta (B+L)": str(B + L)}
out["contacts"] = cs
print(json.dumps(out, indent=1)); import os
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "d9_out.json"), "w"), indent=1)
