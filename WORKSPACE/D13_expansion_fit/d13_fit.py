"""D13 fits.  usage: d13_fit.py validate | all  [path to Pantheon+ 4_DISTANCES_AND_COVAR]
validate: M0 on BAO alone; M0 and M3 on BAO + CMB (against DESI's published figures).  all: every model on both data sets."""
import sys, json, numpy as np
from scipy.optimize import minimize
import d13_model as m

START = {'M0': [()], 'M1': [()],
         'M2': [(0.7, 0.8), (0.3, 0.3), (1.5, 0.5), (0.5, 1.5), (2.0, 1.0), (0.2, 0.1)] + [(a, b) for a in (0.1, 0.4, 1.0, 2.5, 2.95) for b in (0.06, 0.2, 0.6, 2.0, 2.9)],
         'M3': [(-0.9, -0.3), (-0.5, -1.5), (-0.7, -1.0), (-1.1, 0.3), (-0.3, -2.0)]}
def fit(model, use, fixed_ob=None):
    best = None
    for ex in START[model]:
        for h0 in ((0.68, 0.64) if len(START[model]) < 10 else (0.67,)):
            if fixed_ob is None:
                x0 = [h0, 0.142, 0.0222] + list(ex); f = lambda x: m.chi2(x, model, use)
            else:
                x0 = [h0, 0.142] + list(ex); f = lambda x: m.chi2([x[0], x[1], fixed_ob] + list(x[2:]), model, use)
            r = minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-7, maxiter=20000, maxfev=20000))
            r = minimize(f, r.x, method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-9, maxiter=20000, maxfev=20000))
            if best is None or r.fun < best.fun: best = r
    x = list(best.x) if fixed_ob is None else [best.x[0], best.x[1], fixed_ob] + list(best.x[2:])
    parts = m.chi2_parts(x, model, use); om = (x[1] + m.nu_massive(1.0))/x[0]**2
    return dict(model=model, use=list(use), chi2=float(best.fun), p=[float(v) for v in x], Om=float(om), H0=100*x[0], hrd=float(x[0]*parts['rd']),
                parts={k: parts[k] for k in use}, rd=parts['rd'])
def errors(res):
    """1 sigma from the numerical Hessian of chi2 at the best fit (h, Omega_m and the model's own parameters)"""
    model, use = res['model'], tuple(res['use']); x = np.array(res['p']); n = len(x); st = np.array([5e-4, 1e-4, 2e-5] + [0.005]*(n - 3))
    f = lambda y: m.chi2(y, model, use); Hs = np.zeros((n, n)); f0 = f(x)
    for i in range(n):
        for j in range(i, n):
            ei = np.eye(n)[i]*st[i]; ej = np.eye(n)[j]*st[j]
            Hs[i, j] = Hs[j, i] = (f(x + ei + ej) - f(x + ei - ej) - f(x - ei + ej) + f(x - ei - ej))/(4*st[i]*st[j])
    ok = bool(np.all(np.linalg.eigvalsh(Hs) > 0)) and f0 < 1e29 and all(f(x + s*np.eye(n)[i]*st[i]) < 1e29 for i in range(n) for s in (1, -1))
    if not ok: return dict(sig=[float('nan')]*n, sig_Om=float('nan'), note='at a bound or not a clean minimum')
    cov = 2*np.linalg.inv(Hs); om = lambda y: (y[1] + m.nu_massive(1.0))/y[0]**2
    g = np.array([(om(x + np.eye(n)[i]*st[i]) - om(x - np.eye(n)[i]*st[i]))/(2*st[i]) for i in range(n)])
    return dict(sig=[float(np.sqrt(max(cov[i, i], 0))) for i in range(n)], sig_Om=float(np.sqrt(max(g @ cov @ g, 0))))
def show(r, e=None):
    s = "%s %-12s chi2 %8.3f  H0 %.2f  Om %.4f  h*rd %.2f  rd %.2f  parts %s" % (r['model'], '+'.join(r['use']), r['chi2'], r['H0'], r['Om'], r['hrd'], r['rd'], {k: round(v, 2) for k, v in r['parts'].items()})
    if len(r['p']) > 3: s += "  own %s" % np.round(r['p'][3:], 3)
    if e: s += "  +- H0 %.2f Om %.4f%s" % (100*e['sig'][0], e['sig_Om'], ('  own +- %s' % np.round(e['sig'][3:], 2)) if len(r['p']) > 3 else '')
    print(s, flush=True)

if __name__ == '__main__':
    stage = sys.argv[1]; out = {}
    if stage == 'validate':
        r = fit('M0', ('bao',), fixed_ob=0.02223); show(r); out['M0_bao'] = r
        for mod in ('M0', 'M3'):
            r = fit(mod, ('bao', 'cmb')); e = errors(r); show(r, e); out[mod + '_D1'] = dict(r, err=e)
        print("w0wa - LCDM on BAO+CMB: dchi2 = %.2f   (DESI: -8.0; w0 = -0.43 +- 0.22, wa = -1.72 +- 0.64; BAO alone Om = 0.2975, h rd = 101.54)" % (out['M3_D1']['chi2'] - out['M0_D1']['chi2']))
        json.dump(out, open('d13_validate.json', 'w'), indent=1)
    else:
        m.load_sn(sys.argv[2]); print("supernovae kept:", m.SN['n'])
        for use, tag in ((('bao', 'cmb'), 'D1'), (('bao', 'cmb', 'sn'), 'D2')):
            for mod in ('M0', 'M1', 'M2', 'M3'):
                r = fit(mod, use); e = errors(r); show(r, e); out[mod + '_' + tag] = dict(r, err=e)
            for mod, k in (('M1', 0), ('M2', 2), ('M3', 2)):
                d = out[mod + '_' + tag]['chi2'] - out['M0_' + tag]['chi2']; print("   %s - M0 on %s: dchi2 = %+.2f   dAIC = %+.2f" % (mod, tag, d, d + 2*k))
        json.dump(out, open('d13_all.json', 'w'), indent=1)
