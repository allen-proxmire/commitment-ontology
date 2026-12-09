# The grain and the tube as one width. Tube of one unit of colour flux in a vacuum pressing with B:
#   e(A) = g^2 C_F/(2A) + B A  ->  A* = sqrt(g^2 C_F/(2B)),  sigma = sqrt(2 g^2 C_F B),  g^2 = 4 pi alpha_s
# Grain: a^2 = hbar c / sigma.  Then A* = g^2 C_F a^2 exactly, R/a = 2 sqrt(alpha_s C_F), and at A*
# the field and the volume each hold half of sigma.
import math
hc = 0.19733; CF = 4/3
for als in (0.19, 0.3, 0.5):
    g2 = 4*math.pi*als
    for sig in (0.18,):                       # GeV^2
        B = sig**2/(2*g2*CF)                  # GeV^4
        A = math.sqrt(g2*CF/(2*B))            # GeV^-2
        a2 = 1/sig
        R = math.sqrt(A/math.pi)*hc; a = math.sqrt(a2)*hc
        print(f"alpha_s={als}: A/a^2={A/a2:.3f} (g^2 C_F={g2*CF:.3f}), R={R:.2f} fm, a={a:.2f} fm, R/a={R/a:.2f} "
              f"(2 sqrt(alpha_s C_F)={2*math.sqrt(als*CF):.2f}), field share {g2*CF/(2*A)/sig:.2f}, volume share {B*A/sig:.2f}")
print("R = a at alpha_s =", round(1/(4*CF), 4))
# a thin ring against its own width: smallest torus has circumference about 2 pi R
for als in (0.19, 0.3, 0.5):
    print(f"alpha_s={als}: ring no smaller than its tube: circumference >= 2 pi R = {2*math.pi*2*math.sqrt(als*CF):.1f} grains")
