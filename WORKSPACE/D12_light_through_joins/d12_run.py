"""D12: does light cross places in mid-join cleanly?  (G11's control, redone on the step with the gradual join.)

A line of N0 places, the massless step H = sx sin k + sz r (1 - cos k), r = 1/2 (d11_run.py's Hmul and step).
One positive-energy packet at k0, moving right from the quarter point.  Each settled link splits at rate H per unit time until the line
holds a*N0 places; a new place appears with zero amplitude and joins over Tj on path Q (links through it at lam,
direct link at 1 - lam^2, lam a smooth step, every lift term kept).  Tj = 0: the place is linked whole at once
(born empty, G11's excluded rule: the control).  After the last join has settled the line is even again and the
packet is read in k: weight in the positive band at 0 < k < pi/2 ("clean"), the rest ("stray"), mean k of the clean part.
"""
import numpy as np, sys, json
sys.path.insert(0, '../D11_horizon_bath')
import d11_run as d
d.PATH = 'Q'
r = d.r

def bands(n):
    k = 2*np.pi*np.fft.fftfreq(n)
    hz = r*(1 - np.cos(k)); hx = np.sin(k); E = np.sqrt(hx**2 + hz**2); E[0] = 1.0
    return k, hx/E, hz/E

def packet(n, k0, sx_, x0):
    k, nx, nz = bands(n)
    g = np.exp(-(k - k0)**2 * sx_**2) * np.exp(-1j*k*x0)          # |psi(x)|^2 of width sx_
    # positive-energy spinor of n.sigma: (1 + nz, nx) unnormalised
    u0 = 1 + nz; u1 = nx; nrm = np.sqrt(u0**2 + u1**2); nrm[nrm == 0] = 1
    v = np.stack([np.fft.ifft(g*u0/nrm), np.fft.ifft(g*u1/nrm)], axis=1)
    return v / np.sqrt((abs(v)**2).sum())

def read(v):
    n = v.shape[0]; k, nx, nz = bands(n)
    f = np.fft.fft(v, axis=0) / np.sqrt(n); a, b = f[:, 0], f[:, 1]
    tot = abs(a)**2 + abs(b)**2
    pos = 0.5*(tot + nz*(abs(a)**2 - abs(b)**2) + nx*2*np.real(np.conj(a)*b))   # <P+>, P+ = (1 + n.sigma)/2
    pos[0] = 0.5*tot[0]; neg = tot - pos
    clean_m = (k > 0) & (k < np.pi/2)
    clean = pos[clean_m].sum()
    kc = float((pos[clean_m]*k[clean_m]).sum()/clean) if clean > 0 else 0.0
    ks = float(np.sqrt((pos[clean_m]*(k[clean_m] - kc)**2).sum()/clean)) if clean > 0 else 0.0
    # added after the registered run: measures that a small tail does not dominate
    kk = k[clean_m]; o = np.argsort(kk); c = np.cumsum(pos[clean_m][o])/clean
    q16, q50, q84 = (float(kk[o][np.searchsorted(c, q)]) for q in (0.16, 0.5, 0.84))
    tail = float(pos[clean_m][(kk < 0.5*q50) | (kk > 1.5*q50)].sum())
    return dict(norm=float(tot.sum()), clean=float(clean), neg=float(neg.sum()), kspread=ks, q16=q16, q50=q50, q84=q84, tail=tail,
                back=float(pos[k < 0].sum()), high=float(tot[abs(k) >= np.pi/2].sum()),
                kclean=kc,
                kabs=float((tot*abs(k)).sum()/tot.sum()))

def run(N0, a, H, Tj, k0, sx_, seed, dt=0.125, x0frac=0.25):
    rng = np.random.default_rng(seed)
    v = packet(N0, k0, sx_, N0*x0frac)[:, :, None]; tb = np.full(N0, -1e9); target = int(a*N0)
    r0 = read(v[:, :, 0]); t = 0.0; kstep = 0; births = 0; size_sum = 0.0; t_grow = None
    while True:
        t = kstep*dt
        if tb.size < target:
            settled = (t - tb) >= Tj
            pick = np.nonzero((rng.random(tb.size - 1) < H*dt) & settled[:-1] & settled[1:])[0]
            pick = pick[:target - tb.size]
            if pick.size:
                tb = np.insert(tb, pick + 1, t)
                v = np.insert(v, pick + 1, np.zeros((pick.size, 2, 1), complex), axis=0); births += pick.size
            size_sum += tb.size*dt
            if tb.size >= target: t_grow = t
        elif (t - tb.max()) >= Tj:
            break
        s1, s2 = d.strengths(tb, (kstep + 0.5)*dt, Tj)
        v = d.step(v, s1, s2, dt, sign=-1); kstep += 1
    out = read(v[:, :, 0]); p = abs(v[:, :, 0])**2
    out.update(t_end=t, t_grow=t_grow, H_eff=births/max(size_sum, 1e-300), edge=float(p[:50].sum() + p[-50:].sum()),
               k0_read=r0['kclean'], kspread0=r0['kspread'], hw0=0.5/sx_, clean0=r0['clean'], n=int(tb.size))
    return out

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); res = {}
    for Tj in cfg['Tj']:
        rows = [run(cfg['N0'], cfg['a'], cfg['H'], Tj, cfg['k0'], cfg['sx'], s, cfg.get('dt', 0.125), cfg.get('x0frac', 0.25)) for s in cfg['seeds']]
        res[str(Tj)] = rows
        print('   median k/(k0/a) %.3f   half-width (16-84%%)/(start/a) %.2f   half-width/median %.3f   tail outside half to 1.5 of median %.5f'
              % (np.mean([x['q50'] for x in rows])/(cfg['k0']/cfg['a']), np.mean([0.5*(x['q84']-x['q16'])/(x['hw0']/cfg['a']) for x in rows]),
                 np.mean([0.5*(x['q84']-x['q16'])/x['q50'] for x in rows]), np.mean([x['tail'] for x in rows])), flush=True)
        m = lambda q: np.mean([x[q] for x in rows])
        st = np.array([x['norm'] - x['clean'] for x in rows])
        print("Tj %5s  clean %.4f  stray %.5f +- %.5f (neg %.5f back %.5f high %.5f)  k_clean/(k0/a) %.3f  spread/(spread0/a) %.2f  mean|k|/pi %.4f  norm %.6f  edge %.1e  H_eff/H %.2f"
              % (Tj, m('clean'), st.mean(), st.std(ddof=1)/np.sqrt(st.size), m('neg'), m('back'), m('high'),
                 m('kclean')/(cfg['k0']/cfg['a']), m('kspread')/(m('kspread0')/cfg['a']), m('kabs')/np.pi, m('norm'), m('edge'), m('H_eff')/cfg['H']), flush=True)
    json.dump(dict(cfg=cfg, res=res), open(cfg['name'] + '_res.json', 'w'), indent=1)
