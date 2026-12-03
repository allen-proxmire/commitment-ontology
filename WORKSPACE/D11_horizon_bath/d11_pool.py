"""Pooled reading of the sixteen-seed run (third registration): groups R1..R4, each with per-seed F< and Ftot."""
import json, sys, numpy as np, d11_run as D
PRE = sys.argv[1] if len(sys.argv) > 1 else 'R'      # 'R': third registration; 'S': fourth (overlapping joins)
if PRE == 'S':
    import glob
    G = [json.load(open(p)) for p in sorted(glob.glob('d11_S_4*.json'))]
else:
    G = [json.load(open('d11_%s%d.json' % (PRE, i))) for i in (1, 2, 3, 4)]
Hgrid = G[0]['cfg']['Hgrid']; es = np.array(G[0]['e_over_H']) * Hgrid; sig_e = 1.0 / G[0]['sig_s']
Fl = np.array([x for g in G for x in g['Fl_per_seed']]); Ft = np.array([x for g in G for x in g['Ft_per_seed']])
He = np.array([x for g in G for x in g['H_eff_seeds']]); n = Fl.shape[0]; assert n == 16; H = He.mean(); Tb = H / (2*np.pi)
def fit(idx):
    f = Fl[idx].sum(0) / Ft[idx].sum(0); T, rms = D.fit_T(es, f, sig_e, 1.0 * Hgrid); return T, rms, f
T, rms, f = fit(np.arange(n))
jk = np.array([fit(np.delete(np.arange(n), i))[0] for i in range(n)]); errT = np.sqrt((n - 1) / n * ((jk - jk.mean())**2).sum())
mb = D.model(es, Tb, sig_e)
def band(lo, hi):
    sel = (es >= lo * Hgrid - 1e-12) & (es <= hi * Hgrid + 1e-12)
    ex = float((f - mb)[sel].mean()); ei = np.array([(((Fl[i] - f * Ft[i]) / Ft.sum(0)) * n)[sel].mean() for i in range(n)])
    return ex, float(ei.std(ddof=1) / np.sqrt(n))
out = {'seeds': n, 'H_eff': float(H), 'T_over_bath': float(T / Tb), 'T_error_over_bath': float(errT / Tb), 'rms_misfit': float(rms),
       'outer_band_excess': band(1.5, 2.0), 'inner_band_excess': band(0.5, 1.0), 'Ftot_min': float(Ft.sum(0).min() / n), 'Ftot_max': float(Ft.sum(0).max() / n),
       'e_over_Hgrid': (es / Hgrid).tolist(), 'f_pooled': f.tolist(), 'f_bath': mb.tolist()}
json.dump(out, open('d11_pool_out.json' if PRE == 'R' else 'd11_pool_%s_out.json' % PRE, 'w'))
print("seeds %d, H_eff %.5f" % (n, H)); print("T / (H_eff/2pi) = %.3f +- %.3f (jackknife), rms misfit %.4f" % (out['T_over_bath'], out['T_error_over_bath'], rms))
print("outer band (1.5-2) excess %.4f +- %.4f; inner band (0.5-1) excess %.4f +- %.4f" % (out['outer_band_excess'] + out['inner_band_excess']))
print("total weight between %.3f and %.3f" % (out['Ftot_min'], out['Ftot_max']))
for x in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
    i = int(np.argmin(np.abs(es / Hgrid - x))); print("  e = %.2f: share %.4f, bath %.4f" % (x, f[i], mb[i]))
