"""a0 = c H0 / 2 pi and the "simple" law set against SPARC's radial acceleration relation.  Desk check, not registered.
Data: SPARC mass models (Lelli, McGaugh, Schombert 2016), MassModels_Lelli2016c.mrt, read from a public copy
(github.com/jobovy/sparc-rotation-curves, commit 7e44a84); not copied here.  usage: a0_sparc.py <path to the .mrt file>
g_obs = V^2/R;  g_bar = (Vgas|Vgas| + Yd Vdisk^2 + Yb Vbul^2)/R, Yd = 0.5, Yb = 0.7 at 3.6 micron (the SPARC papers' values).
Cut: e_V/V < 10% (the galaxy table with inclinations and quality flags is not at hand, so those cuts are not applied).
The race posit's law (WORKSPACE/a0_relations.md): sigma(g) g = g_bar, sigma = x/(1+x), x = g/a0, so g = [g_bar + sqrt(g_bar^2 + 4 g_bar a0)]/2."""
import sys, numpy as np
from scipy.optimize import minimize_scalar
kpc = 3.0857e19; c = 2.998e8; Mpc = 3.0857e22
rows = []
for line in open(sys.argv[1]):
    p = line.split()
    if len(p) == 10:
        try: rows.append([float(x) for x in p[1:8]] + [hash(p[0]) % 10**9])
        except ValueError: pass
d = np.array(rows); D, R, V, eV, Vg, Vd, Vb, gal = d.T
keep = (eV/V < 0.10) & (V > 0) & (R > 0); print("points %d of %d, galaxies %d" % (keep.sum(), len(d), len(set(gal[keep]))))
def gbar(Yd=0.5, Yb=0.7): return (Vg*abs(Vg) + Yd*Vd**2 + Yb*Vb**2)*1e6/(R*kpc)
gobs = V**2*1e6/(R*kpc); sig_log = 2*eV/V/np.log(10)
simple = lambda gb, a0: 0.5*(gb + np.sqrt(gb*gb + 4*gb*a0))
rar = lambda gb, a0: gb/(1 - np.exp(-np.sqrt(gb/a0)))
def stats(f, a0, Yd=0.5, Yb=0.7):
    gb = gbar(Yd, Yb); k = keep & (gb > 0); r = np.log10(gobs[k]) - np.log10(f(gb[k], a0))
    return r.mean(), r.std(), np.sqrt((r**2).mean()), np.median(r), k.sum(), r, np.log10(gb[k])
def best(f, Yd=0.5, Yb=0.7):
    return minimize_scalar(lambda la: stats(f, 10**la, Yd, Yb)[2], bounds=(-10.6, -9.4), method='bounded').x
print("\nfixed laws, Yd = 0.5, Yb = 0.7:   mean offset (dex), scatter (dex), rms (dex), median offset")
for H0 in (67.4, 68.25, 73.0):
    a0 = c*H0*1e3/Mpc/(2*np.pi); s = stats(simple, a0); print("  simple, a0 = c H0/2pi, H0 = %.2f (a0 = %.3e):  %+.3f  %.3f  %.3f  %+.3f" % (H0, a0, s[0], s[1], s[2], s[3]))
s = stats(simple, 1.2e-10); print("  simple, a0 = 1.2e-10:                           %+.3f  %.3f  %.3f  %+.3f" % s[:4])
s = stats(rar, 1.2e-10); print("  McGaugh et al. 2016 form, g+ = 1.2e-10:         %+.3f  %.3f  %.3f  %+.3f" % s[:4])
print("\nbest a0 (least rms of log residuals) as the stellar mass-to-light ratio moves:")
for Yd, Yb in ((0.4, 0.56), (0.5, 0.7), (0.6, 0.84)):
    for name, f in (('simple', simple), ('McGaugh', rar)):
        a = 10**best(f, Yd, Yb); s = stats(f, a, Yd, Yb); print("  Yd %.2f Yb %.2f  %-7s a0 = %.3e   rms %.3f   divisor c H0/a0 (H0 = 68.25): %.2f" % (Yd, Yb, name, a, s[2], c*68.25e3/Mpc/a))
print("\nwhat Yd would c H0/2pi (H0 = 68.25) need (simple law, Yb = 1.4 Yd)?")
a0 = c*68.25e3/Mpc/(2*np.pi)
r = minimize_scalar(lambda y: stats(simple, a0, y, 1.4*y)[2], bounds=(0.2, 1.2), method='bounded'); s = stats(simple, a0, r.x, 1.4*r.x)
print("  Yd = %.3f, rms %.3f, mean offset %+.3f" % (r.x, s[2], s[0]))
print("\nresiduals of the simple law at a0 = c H0/2pi (H0 = 68.25) by acceleration (median offset in dex, points):")
s = stats(simple, a0); r, lg = s[5], s[6]
for lo, hi in ((-12.5, -11.5), (-11.5, -11.0), (-11.0, -10.5), (-10.5, -10.0), (-10.0, -9.5), (-9.5, -8.0)):
    m_ = (lg >= lo) & (lg < hi); print("  log g_bar %.1f to %.1f: %+.3f  (%d)" % (lo, hi, np.median(r[m_]), m_.sum()))
