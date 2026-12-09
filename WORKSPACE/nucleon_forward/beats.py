# Beats in a mean life: a whole of mass M repeats at M c^2/hbar (C4) and lives hbar/Gamma, so it makes M/Gamma repeats
# (M/(2 pi Gamma) if a repeat is counted per cycle rather than per radian).
# Masses and widths in MeV, PDG values (rounded); f0(500) and K0*(700) from their pole ranges.
import math
rows = [("f0(500)", (400, 550), (400, 700)), ("K0*(700)", (630, 730), (520, 680)),
        ("rho(770)", 775.3, 149.1), ("Delta(1232)", 1232, 117), ("K*(892)", 891.7, 51.4),
        ("omega(782)", 782.7, 8.68), ("phi(1020)", 1019.5, 4.25),
        ("W", 80370, 2085), ("Z", 91188, 2495.5), ("top quark (coloured: no whole of its own)", 172600, 1420),
        ("neutron", 939.57, 7.5e-25)]
for name, M, G in rows:
    if isinstance(M, tuple):
        lo, hi = M[0]/G[1], M[1]/G[0]
        print(f"{name:45s} M/Gamma = {lo:.1f} to {hi:.1f}   per cycle: {lo/2/math.pi:.2f} to {hi/2/math.pi:.2f}")
    else:
        print(f"{name:45s} M/Gamma = {M/G:.3g}   per cycle: {M/G/2/math.pi:.3g}")
# The budget at a break: a whole of mass W at rest breaks into two wholes m1, m2.
W, m1, m2 = 3.0, 0.938, 0.140
E1 = (W*W + m1*m1 - m2*m2)/(2*W); E2 = W - E1; p = math.sqrt(E1*E1 - m1*m1)
tick = m1*m1/E1 + m2*m2/E2; travel = p*p/E1 + p*p/E2
print(f"break W={W} -> {m1}+{m2}: ticking {tick:.4f} + travelling {travel:.4f} = {tick+travel:.4f} (W = {W})")
