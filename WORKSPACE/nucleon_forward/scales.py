# Desk numbers for the forward list: CO's own scales against a nucleon's.
import math
hbarc = 0.1973269804          # GeV fm
ell_fm = 2.4e-31 * 1e15       # hop upper bound, fm (MATTER: l <~ 2.4e-31 m)
ell_cand_fm = 1.0e-32 * 1e15  # candidate hop, fm
gap = 0.66                    # P_max - P_b in units of hbar (assumed, P2)
mp, rp = 0.93827, 0.8409      # proton mass GeV, charge radius fm
for name, ell in [("bound", ell_fm), ("candidate", ell_cand_fm)]:
    cap = gap * hbarc / ell                    # GeV a place may hold above vacuum
    rho = mp / (4/3*math.pi*rp**3)             # GeV per fm^3, proton average
    per_place = rho * ell**3                   # GeV per place
    print(f"hop {name}: l={ell:.1e} fm  capacity/place={cap:.2e} GeV  "
          f"proton/place={per_place:.2e} GeV  ratio={per_place/cap:.1e}")
# One beat's light-reach (reduced Compton length) against size
for name, m, r in [("proton", 0.93827, 0.8409), ("pion+", 0.13957, 0.659),
                   ("kaon+", 0.49368, 0.560)]:
    reach = hbarc / m
    print(f"{name}: c/omega={reach:.3f} fm  radius={r} fm  radius/reach={r/reach:.2f}")
