# Short range and the grain at each quark: the fence starting half a grain from each quark.
# Uses the variational results of three_in_fence.py (Gaussian trial, massless quarks):
# baryon A=2.764, cL=2.627, cinv=2.397; meson A=2.257, cL=1.129, cinv=1.129.
# Below a grain the matching rides on vacuum-fed relations: a colour Coulomb term (alpha_s, an input).
# Grain ends: each quark sits in its own grain, the fence begins at the grain's edge,
# so each quark end takes a/2 off the fence: Delta E = -(n_q/2) sigma a = -(n_q/2) sqrt(sigma hbar c),
# taken as a constant (exact only while every leg is longer than a/2).
import math
hc = 0.19733
def E(A, cL, cinv, k, sig):
    a = (A - k*cinv)*hc
    return 2*math.sqrt(a*sig*cL)
spinw_B, spinw_M = (2*0.939+4*1.232)/6, (0.138+3*0.775)/4
print(f"targets (spin-weighted): baryon {spinw_B:.3f}, meson {spinw_M:.3f}, ratio {spinw_B/spinw_M:.2f}")
for sig in (0.9, 0.96):
    sa = math.sqrt(sig*hc)          # sigma*a in GeV
    for als in (0.0, 0.3, 0.5):
        Eb = E(2.764, 2.627, 2.397, 2/3*als, sig) - 1.5*sa
        Em = E(2.257, 1.129, 1.129, 4/3*als, sig) - 1.0*sa
        print(f"sigma={sig} GeV/fm (sigma*a={sa:.3f} GeV) alpha_s={als}: baryon {Eb:.3f} ({Eb/spinw_B:.2f}x), "
              f"meson {Em:.3f} ({Em/spinw_M:.2f}x), ratio {Eb/Em:.2f}")
# Bag pressure scale check: one quantum hbar c/a per grain cube, against the bag model's B ~ (0.145 GeV)^4
for sig in (0.9,):
    a = math.sqrt(hc/sig); per = (hc/a)/a**3
    B = 0.145**4/hc**3
    print(f"one quantum per grain cube: {per:.2f} GeV/fm^3; bag model B: {B:.3f} GeV/fm^3; ratio {per/B:.0f}")
