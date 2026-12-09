# Three massless quarks in a Y fence (and a quark-antiquark pair on a line),
# variational with a Gaussian trial state (an upper bound on the lowest level).
# H = sum_i |p_i| + sigma * L_Y  (+ optional colour Coulomb, an extra input)
# Units: hbar = c = 1, lengths in fm via hbar c = 0.19733 GeV fm.
import numpy as np
rng = np.random.default_rng(1)
hbarc = 0.19733
N = 400_000

def steiner(a, b, c):
    """Length of the shortest network joining three points (Y, or two sides if an angle >= 120 deg)."""
    ab = np.linalg.norm(a-b, axis=1); bc = np.linalg.norm(b-c, axis=1); ca = np.linalg.norm(c-a, axis=1)
    def cosang(x, y, z):  # angle opposite side z, between sides x and y
        return (x**2 + y**2 - z**2) / (2*x*y)
    cA = cosang(ab, ca, bc); cB = cosang(ab, bc, ca); cC = cosang(bc, ca, ab)
    area = 0.5*np.linalg.norm(np.cross(b-a, c-a), axis=1)
    LY = np.sqrt((ab**2 + bc**2 + ca**2)/2 + 2*np.sqrt(3)*area)
    big = -0.5
    L = LY.copy()
    L = np.where(cA <= big, ab+ca, L); L = np.where(cB <= big, ab+bc, L); L = np.where(cC <= big, bc+ca, L)
    return L, ab, bc, ca

# baryon: psi ~ exp(-(rho^2+lam^2)/(2 beta^2)); sample at beta = 1, scale after
rho = rng.normal(0, np.sqrt(0.5), (N, 3)); lam = rng.normal(0, np.sqrt(0.5), (N, 3))
r1 = rho/np.sqrt(2) + lam/np.sqrt(6); r2 = -rho/np.sqrt(2) + lam/np.sqrt(6); r3 = -2*lam/np.sqrt(6)
L, ab, bc, ca = steiner(r1, r2, r3)
cL = L.mean()                                  # <L_Y> = cL * beta
cinv = (1/ab + 1/bc + 1/ca).mean()             # <sum 1/r_ij> = cinv / beta
s = 1/np.sqrt(3)                               # each quark's momentum spread = s / beta
cP = 3*2*np.sqrt(2/np.pi)*s                    # <sum |p_i|> = cP / beta
# meson: psi ~ exp(-r^2/(2 beta^2)) in the relative coordinate
r = rng.normal(0, 1/np.sqrt(2), (N, 3))   # |psi|^2 ~ exp(-r^2/beta^2): spread beta/sqrt(2) per component
rr = np.linalg.norm(r, axis=1)
mL = rr.mean(); minv = (1/rr).mean()
mP = 2*2*np.sqrt(2/np.pi)*(1/np.sqrt(2))       # each quark |p| for relative-coordinate Gaussian

def best(cP, cL, cinv, sigma, k):
    # E(beta) = (cP - k*cinv)/beta * hbarc + sigma*cL*beta   (beta in fm, sigma in GeV/fm)
    A = (cP - k*cinv)*hbarc
    if A <= 0: return float('nan'), float('nan')
    b = np.sqrt(A/(sigma*cL)); return 2*np.sqrt(A*sigma*cL), b

print(f"baryon: <L_Y> = {cL:.3f} beta, <sum|p|> = {cP:.3f}/beta, <sum 1/r> = {cinv:.3f}/beta")
print(f"meson:  <r> = {mL:.3f} beta, <sum|p|> = {mP:.3f}/beta, <1/r> = {minv:.3f}/beta")
for sigma in (0.9, 0.96):     # GeV/fm  (0.18-0.19 GeV^2)
    for a_s in (0.0, 0.3, 0.5):
        Eb, bb = best(cP, cL, cinv, sigma, (2/3)*a_s)
        Em, bm = best(mP, mL, minv, sigma, (4/3)*a_s)
        rms_b = bb*np.sqrt( ((r1**2).sum(1)).mean() )   # rms quark radius from centre
        print(f"sigma={sigma} GeV/fm alpha_s={a_s}: baryon E={Eb:.3f} GeV (rms r={rms_b:.2f} fm), meson E={Em:.3f} GeV, ratio {Eb/Em:.2f}")
