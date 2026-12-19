"""Desk test of a conditional-mean engagement source, not a simulation of CO's C8.
Run with Python 3 (standard library only). All energies are in arbitrary units.
"""
from fractions import Fraction as F

M = F(100)       # rest energy, Mc^2
photon = F(1)    # incoming photon energy, independent of its path label
detector = F(10) # detector's initial energy, including its support if needed

# Local energies (A, B, D): an idealized, stationary two-path mass. Photon
# absorption converts photon energy into detector energy in the same region.
# Both orthogonal record outcomes have the same total detector energy.
def source(p):
    return (p * M, (1 - p) * M, photon + detector)

def residual(before, after, ordinary_net_flux=(0, 0, 0)):
    # Integrate local continuity over each region through the engagement.
    # Positive ordinary_net_flux means energy entering a region.
    return tuple(a - b - f for b, a, f in zip(before, after, ordinary_net_flux))

def fmt(xs):
    return "(" + ", ".join(str(x) for x in xs) + ")"

print("Regions: A, B, D; mass energy=100, photon=1, detector=10")
print("Photon at D before/after:", photon, 0)
print("Detector at D before/after:", detector, detector + photon)
for p in (F(1, 10), F(1, 2), F(9, 10)):
    before = source(p)
    ra = residual(before, source(F(1)))
    rb = residual(before, source(F(0)))
    mean = tuple(p * a + (1 - p) * b for a, b in zip(ra, rb))
    assert sum(ra) == sum(rb) == 0
    assert mean == (0, 0, 0)
    assert ra[0] == -ra[1] != 0 and rb[0] == -rb[1] != 0
    assert ra[2] == rb[2] == 0
    print(f"p={p}: A outcome {fmt(ra)}, B outcome {fmt(rb)}, mean {fmt(mean)}")

# Earliest-admissible updates at different distances from the detector.
# A first, then B; C8 permits later updates and does not require this history.
p = F(1, 2)
initial, final = source(p), source(F(1))
middle = (final[0], initial[1], initial[2])
assert sum(middle) - sum(initial) == M / 2
print("Staggered source totals (including D):",
      fmt((sum(initial), sum(middle), sum(final))))

# Between births, P and R obey dP+div(J_P)=-D_draw and dR=D_draw.
# If their energy is alpha*P+beta*R and its current is alpha*J_P,
# its local balance residual has the sign of (beta-alpha)*D_draw.
# Nonnegative draws at both sites cannot produce opposite residual signs.
# Use rational examples to illustrate the analytic sign argument in the note.
for alpha in map(F, (-2, -1, 0, 1, 2)):
    for beta in map(F, (-2, -1, 0, 1, 2)):
        for da in map(F, (0, 1, 2)):
            for db in map(F, (0, 1, 2)):
                ca, cb = (beta - alpha) * da, (beta - alpha) * db
                assert ca * cb >= 0
print("Fixed linear stock-energy conversion sign check: passed.")
