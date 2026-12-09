# A straight fence spinning end over end, massless ends at light's speed.
# Energy per length sigma in its own frame; a piece at radius r moves at v = c r/R.
# E = 2 * int_0^R sigma dr / sqrt(1 - r^2/R^2) = pi sigma R
# J = 2 * int_0^R sigma (r^2/R) dr / sqrt(1 - r^2/R^2) / c = pi sigma R^2 / 2  (hbar c = 1 units)
# => J = E^2 / (2 pi sigma), slope alpha' = 1/(2 pi sigma)
import math
from scipy.integrate import quad
R, s = 1.0, 1.0
E = 2*quad(lambda r: s/math.sqrt(1-r*r), 0, R)[0]
J = 2*quad(lambda r: s*r*r/math.sqrt(1-r*r), 0, R)[0]
print("check: E/(pi s R) =", round(E/math.pi,6), " J/(pi s R^2/2) =", round(J/(math.pi/2),6), " J*2pi s/E^2 =", round(J*2*math.pi*s/E**2,6))
for sig in (0.18, 0.19):  # GeV^2
    print(f"sigma={sig} GeV^2 -> alpha'={1/(2*math.pi*sig):.3f} GeV^-2")
# measured: rho family (J=1 rho 775, J=3 rho3 1689), a family (J=2 a2 1318, J=4 a4 1967)
for name,(j1,m1),(j2,m2) in [("rho -> rho3",(1,0.7753),(3,1.6888)),("a2 -> a4",(2,1.3182),(4,1.967)),
                              ("rho -> a2 (alternating)",(1,0.7753),(2,1.3182))]:
    print(f"{name}: slope {(j2-j1)/(m2**2-m1**2):.3f} GeV^-2")
