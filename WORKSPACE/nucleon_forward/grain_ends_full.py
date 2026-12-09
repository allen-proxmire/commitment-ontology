# The fence starting half a grain from each quark, kept inside the variational average.
# Two forms for the baryon: (T) the Y's total length cut by 1.5 a, sigma*max(0, L_Y - 1.5a);
# (P) each leg cut by a/2, sigma*sum_i max(0, l_i - a/2)  (legs from the junction; when an angle
# is 120 deg or more the junction sits on that quark and the two sides are the legs).
# Meson: sigma*max(0, r - a). Massless quarks, Gaussian trial (three_in_fence.py); Coulomb term at all r.
import numpy as np, math
rng = np.random.default_rng(2); N = 200_000; hc = 0.19733
rho = rng.normal(0, np.sqrt(0.5), (N, 3)); lam = rng.normal(0, np.sqrt(0.5), (N, 3))
r1 = rho/np.sqrt(2)+lam/np.sqrt(6); r2 = -rho/np.sqrt(2)+lam/np.sqrt(6); r3 = -2*lam/np.sqrt(6)
a_ = np.linalg.norm(r2-r3, axis=1); b_ = np.linalg.norm(r3-r1, axis=1); c_ = np.linalg.norm(r1-r2, axis=1)
area = 0.5*np.linalg.norm(np.cross(r2-r1, r3-r1), axis=1)
L = np.sqrt((a_**2+b_**2+c_**2)/2 + 2*np.sqrt(3)*area)
x = (b_**2+c_**2-a_**2 + 4*area/np.sqrt(3))/(2*L)     # leg from quark 1 to the junction
y = (c_**2+a_**2-b_**2 + 4*area/np.sqrt(3))/(2*L)
z = (a_**2+b_**2-c_**2 + 4*area/np.sqrt(3))/(2*L)
cA = (b_**2+c_**2-a_**2)/(2*b_*c_); cB = (c_**2+a_**2-b_**2)/(2*c_*a_); cC = (a_**2+b_**2-c_**2)/(2*a_*b_)
zero = np.zeros(N)
legs = np.stack([x, y, z], 1)
legs = np.where((cA <= -0.5)[:, None], np.stack([zero, c_, b_], 1), legs)
legs = np.where((cB <= -0.5)[:, None], np.stack([c_, zero, a_], 1), legs)
legs = np.where((cC <= -0.5)[:, None], np.stack([b_, a_, zero], 1), legs)
LB = legs.sum(1); invB = 1/a_+1/b_+1/c_
rM = np.linalg.norm(rng.normal(0, 1/np.sqrt(2), (N, 3)), axis=1); invM = 1/rM
PB, PM = 2.764, 2.257
def minimise(P, inv1, k, cost):
    best = (9e9, 0)
    for b in np.linspace(0.15, 1.5, 271):
        e = (P - k*inv1.mean())*hc/b + cost(b)
        if e < best[0]: best = (e, b)
    return best
tB, tM = (2*0.939+4*1.232)/6, (0.138+3*0.775)/4
print(f"share of legs shorter than a/2 at beta=0.45 fm, a=0.47 fm: {(legs*0.45 < 0.235).mean():.2f}")
for sig in (0.9, 0.96):
    a = math.sqrt(hc/sig)
    for als in (0.0, 0.3, 0.5):
        eT, _ = minimise(PB, invB, 2/3*als, lambda b: sig*np.maximum(0, LB*b - 1.5*a).mean())
        eP, _ = minimise(PB, invB, 2/3*als, lambda b: sig*np.maximum(0, legs*b - a/2).sum(1).mean())
        em, _ = minimise(PM, invM, 4/3*als, lambda b: sig*np.maximum(0, rM*b - a).mean())
        print(f"sigma={sig} alpha_s={als}: baryon total-cut {eT:.3f} ({eT/tB:.2f}x) per-leg {eP:.3f} ({eP/tB:.2f}x); "
              f"meson {em:.3f} ({em/tM:.2f}x); ratio total {eT/em:.2f}, per-leg {eP/em:.2f}")
