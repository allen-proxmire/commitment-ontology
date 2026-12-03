"""D11: does a place on a line that grows by births see a bath at k_B T = hbar H / 2 pi?

A line of places, two components, the massless step H = sx sin k + sz r (1 - cos k), r = 1/2, its lower half filled.
Births: each settled link splits at rate H per unit time; a new place joins over a time Tj (the direct link fades as
1 - lam, the two links through the new place grow as lam; every place keeps its lift term r sz: path B of
F15/gradual_birth.py), lam a smooth step. A window of W places each side of one fixed place x is kept; places carried
beyond it are dropped (they are beyond x's horizon, W > 1/H).

Detector: the two-time functions at x from a base time t0,
  g<(s) = sum_c <psi+_xc(t0) psi_xc(t0+s)>,   g>(s) = sum_c <psi_xc(t0+s) psi+_xc(t0)>,
Fourier-transformed in s with a Gaussian window of width sig_s. The filled share at energy e is
  f(e) = F<(e) / (F<(e) + F>(e)).   A bath at temperature T gives f = 1/(exp(e/T) + 1), smoothed by the window.
g<(s) is obtained from single vectors: w = C(t0) e_x = U(t0) C0 U(t0)^+ e_x (back to 0, project, forward), then
U(t0+s, t0) w read at x.
"""
import numpy as np, sys, json, time
r = 0.5

def smooth(u):
    u = np.clip(u, 0.0, 1.0)
    return u**4 * (35 - 84*u + 70*u**2 - 20*u**3)

PATH = 'B'   # 'B': bridge 1 - lam (F15's path B); 'Q': bridge 1 - lam^2, which keeps the k = 0 states at zero energy
def strengths(tb, t, Tj):
    lam = smooth((t - tb) / Tj) if Tj > 0 else np.ones_like(tb)
    s1 = np.minimum(lam[:-1], lam[1:])            # link i, i+1
    s2 = 1.0 - (lam[1:-1] if PATH == 'B' else lam[1:-1]**2)   # bridge i, i+2 over a joining place i+1
    return s1, s2

def Hmul(v, s1, s2):
    """v: (n, 2, cols). Returns H v."""
    out = np.empty_like(v)
    out[:, 0] = r * v[:, 0]; out[:, 1] = -r * v[:, 1]
    def M(x):   # M = -i sx/2 - (r/2) sz
        y = np.empty_like(x); y[:, 0] = -0.5*r*x[:, 0] - 0.5j*x[:, 1]; y[:, 1] = -0.5j*x[:, 0] + 0.5*r*x[:, 1]; return y
    def Md(x):  # M^+
        y = np.empty_like(x); y[:, 0] = -0.5*r*x[:, 0] + 0.5j*x[:, 1]; y[:, 1] = 0.5j*x[:, 0] + 0.5*r*x[:, 1]; return y
    a = s1[:, None, None]
    out[:-1] += a * M(v[1:]); out[1:] += a * Md(v[:-1])
    if s2.size and s2.any():
        b = s2[:, None, None]
        out[:-2] += b * M(v[2:]); out[2:] += b * Md(v[:-2])
    return out

def step(v, s1, s2, dt, sign=-1, order=10):
    """exp(sign * i H dt) v by Taylor series."""
    term = v.copy(); out = v.copy(); c = sign * 1j * dt
    for k in range(1, order + 1):
        term = Hmul(term, s1, s2) * (c / k); out += term
    return out

def schedule(H, Tj, W, K, dt, rng):
    """Births and exits at each step boundary. Returns the log and the chain (tb) at each requested step."""
    n = 2*W + 1; tb = np.full(n, -1e9); ix = W; log = []; births = 0; size_sum = 0.0
    for k in range(K):
        t = k * dt
        settled = (t - tb) >= Tj
        pick = np.nonzero((rng.random(tb.size - 1) < H * dt) & settled[:-1] & settled[1:])[0]
        pos = pick + 1 + np.arange(pick.size)                   # positions of the newborns after insertion
        if pick.size:
            tb = np.insert(tb, pick + 1, t); ix += int((pick < ix).sum()); births += pick.size
        nL = max(0, ix - W); nR = max(0, (tb.size - 1 - ix) - W)
        popL = tb[:nL].copy(); popR = tb[tb.size - nR:].copy() if nR else tb[:0].copy()
        if nL: tb = tb[nL:]; ix -= nL
        if nR: tb = tb[:tb.size - nR]
        log.append((pos, popL, popR)); size_sum += tb.size
    return log, births / (size_sum * dt)

def run(H, Tj, W, t0, S, dt, seed, sig_s):
    rng = np.random.default_rng(seed)
    K0 = int(round(t0 / dt)); KS = int(round(S / dt)); K = K0 + KS
    log, H_eff = schedule(H, Tj, W, K, dt, rng)
    # the chain's birth times at each step are rebuilt by replaying the log
    def apply_fwd(tb, ix, v, k, stash=None):
        pos, popL, popR = log[k]; t = k * dt
        if pos.size:
            base = pos - np.arange(pos.size)                       # insertion points in the pre-insert array
            tb = np.insert(tb, base, t); ix += int((base <= ix).sum())
            if v is not None:
                new = np.zeros((pos.size,) + v.shape[1:], complex)
                if stash is not None and k in stash: new = stash[k]
                v = np.insert(v, base, new, axis=0)
        nL = popL.size; nR = popR.size
        if nL: tb = tb[nL:]; ix -= nL; v = v[nL:] if v is not None else None
        if nR: tb = tb[:tb.size - nR]; v = v[:v.shape[0] - nR] if v is not None else None
        return tb, ix, v
    # chain at t0
    tb = np.full(2*W + 1, -1e9); ix = W
    for k in range(K0 + 1): tb, ix, _ = apply_fwd(tb, ix, None, k)
    # note: events of step k are applied before evolving step k -> k+1; chain "during step k" includes log[k]
    tb0, ix0 = tb.copy(), ix
    # --- backward: e_x at t0 (before the events of step K0) back to t = 0
    # undo the events of step K0 first so that the base state is "end of step K0-1"
    def undo(tb, ix, v, k, stash):
        pos, popL, popR = log[k]
        if popR.size: tb = np.concatenate([tb, popR]); v = np.concatenate([v, np.zeros((popR.size,) + v.shape[1:], complex)])
        if popL.size: tb = np.concatenate([popL, tb]); ix += popL.size; v = np.concatenate([np.zeros((popL.size,) + v.shape[1:], complex), v])
        if pos.size:
            a = v[pos].copy(); a[:, 0] = 0.0                       # a decoupled place has its lower state (sz = -1) filled
            stash[k] = a
            keep = np.ones(tb.size, bool); keep[pos] = False
            ix -= int((pos < ix).sum()); tb = tb[keep]; v = v[keep]
        return tb, ix, v
    stash = {}
    v = np.zeros((tb.size, 2, 2), complex); v[ix, 0, 0] = 1; v[ix, 1, 1] = 1
    e_at_t0 = v.copy(); tb_b, ix_b = tb.copy(), ix
    # the base time is taken after the events of step K0; newborns of step K0 are decoupled at that instant
    for k in range(K0, -1, -1):
        if k < K0:
            s1, s2 = strengths(tb_b, (k + 0.5) * dt, Tj)
            v = step(v, s1, s2, dt, sign=+1)                        # U^+ : backward in time
        tb_b, ix_b, v = undo(tb_b, ix_b, v, k, stash)
    assert tb_b.size == 2*W + 1 and ix_b == W
    # --- project on the filled states of the first line (open ends), all links whole
    n0 = 2*W + 1; Hm = np.zeros((2*n0, 2*n0), complex)
    eye = np.eye(2*n0, dtype=complex).reshape(n0, 2, 2*n0)
    Hm = Hmul(eye, np.ones(n0 - 1), np.zeros(n0 - 2)).reshape(2*n0, 2*n0)
    wv, vec = np.linalg.eigh(Hm); occ = vec[:, :n0]
    flat = v.reshape(2*n0, 2); flat = occ @ (occ.conj().T @ flat); v = flat.reshape(n0, 2, 2)
    # --- forward to t0
    tb_f = np.full(n0, -1e9); ix_f = W
    for k in range(K0 + 1):
        tb_f, ix_f, v = apply_fwd(tb_f, ix_f, v, k, stash)
        if k < K0:
            s1, s2 = strengths(tb_f, (k + 0.5) * dt, Tj); v = step(v, s1, s2, dt, sign=-1)
    assert tb_f.size == tb0.size and ix_f == ix0
    w = v                                                            # C(t0) e_x, two columns
    # --- forward from t0, reading at x
    V = np.concatenate([w, e_at_t0], axis=2)                         # columns: w_0, w_1, e_0, e_1
    gl = np.zeros(KS + 1, complex); gt = np.zeros(KS + 1, complex)
    gl[0] = V[ix_f, 0, 0] + V[ix_f, 1, 1]; gt[0] = V[ix_f, 0, 2] + V[ix_f, 1, 3]
    for j in range(KS):
        k = K0 + j
        if j > 0: tb_f, ix_f, V = apply_fwd(tb_f, ix_f, V, k)
        s1, s2 = strengths(tb_f, (k + 0.5) * dt, Tj); V = step(V, s1, s2, dt, sign=-1)
        gl[j + 1] = V[ix_f, 0, 0] + V[ix_f, 1, 1]; gt[j + 1] = V[ix_f, 0, 2] + V[ix_f, 1, 3]
    return gl, gt, H_eff

def spectrum(gl, gt, dt, sig_s, es):
    s = np.arange(gl.size) * dt; win = np.exp(-0.5 * (s / sig_s)**2); wt = np.full(s.size, dt); wt[0] = 0.5 * dt
    Fl = np.array([2 * np.real(np.sum(wt * win * np.exp(1j*e*s) * gl)) for e in es])
    Ft = np.array([2 * np.real(np.sum(wt * win * np.exp(1j*e*s) * gt)) for e in es])
    return Fl, Ft

def model(es, T, sig_e):
    """Fermi filled share at temperature T, smoothed by the window's Gaussian of width sig_e."""
    x = np.linspace(-8, 8, 801); k = np.exp(-0.5 * x**2); k /= k.sum()
    out = []
    for e in es:
        ee = e - sig_e * x
        f = 0.5 * (1 - np.sign(ee)) if T <= 0 else 1.0 / (np.exp(np.clip(ee / T, -700, 700)) + 1.0)
        out.append((k * f).sum())
    return np.array(out)

def fit_T(es, f, sig_e, Tmax):
    Ts = np.linspace(0.0, Tmax, 401); err = [np.sum((model(es, T, sig_e) - f)**2) for T in Ts]
    i = int(np.argmin(err)); return Ts[i], np.sqrt(err[i] / es.size)

if __name__ == '__main__':
    cfg = json.loads(sys.argv[1]); name = cfg['name']; PATH = cfg.get('path', 'B')
    H, Tj, seeds = cfg['H'], cfg['Tj'], cfg['seeds']; dt = cfg.get('dt', 0.5)
    Href = cfg.get('Href', H if H > 0 else 1/400)
    W = int(round(cfg.get('Wh', 1.5) / Href)); t0 = cfg.get('t0h', 5.0) / Href; sig_s = cfg.get('sigh', 12.0) / Href; S = 3.5 * sig_s
    GL = []; GT = []; HE = []; t1 = time.time()
    for sd in seeds:
        gl, gt, he = run(H, Tj, W, t0, S, dt, sd, sig_s); GL.append(gl); GT.append(gt); HE.append(he)
    Hm = float(np.mean(HE)) if H > 0 else 0.0; Hu = Hm if H > 0 else Href
    Hu = cfg.get('Hgrid', Hu)                                      # a fixed energy grid, so that groups of seeds can be pooled
    es = np.linspace(-2.0, 2.0, 81) * Hu; sig_e = 1.0 / sig_s
    res = {'name': name, 'cfg': cfg, 'W': W, 't0': t0, 'sig_s': sig_s, 'S': S, 'H_eff': Hm, 'H_eff_seeds': HE, 'seconds': time.time() - t1}
    per = []
    fper = []
    for gl, gt in zip(GL, GT):
        Fl, Ft = spectrum(gl, gt, dt, sig_s, es); T, rms = fit_T(es, Fl / Ft, sig_e, 1.0 * Hu); per.append(T); fper.append((Fl / Ft).tolist())
    res['f_per_seed'] = fper; res['Fl_per_seed'] = [spectrum(a_, b_, dt, sig_s, es)[0].tolist() for a_, b_ in zip(GL, GT)]; res['Ft_per_seed'] = [spectrum(a_, b_, dt, sig_s, es)[1].tolist() for a_, b_ in zip(GL, GT)]
    gl = np.mean(GL, axis=0); gt = np.mean(GT, axis=0); Fl, Ft = spectrum(gl, gt, dt, sig_s, es); f = Fl / Ft
    T, rms = fit_T(es, f, sig_e, 1.0 * Hu)
    res.update({'T_fit': T, 'T_fit_over_H': T / Hu, 'expected_T_over_H': 1 / (2*np.pi), 'ratio_to_H_over_2pi': T / (Hu / (2*np.pi)),
                'rms_misfit': rms, 'T_per_seed_over_H': [x / Hu for x in per], 'g_less_0': float(np.real(gl[0])), 'g_tot_0': float(np.real(gt[0])),
                'e_over_H': (es / Hu).tolist(), 'f': f.tolist(), 'f_model_at_fit': model(es, T, sig_e).tolist(),
                'f_model_H_over_2pi': model(es, Hu / (2*np.pi), sig_e).tolist(), 'f_model_T0': model(es, 0.0, sig_e).tolist(),
                'Ftot': Ft.tolist()})
    mb = model(es, Hu / (2*np.pi), sig_e); sel = (es >= 1.5 * Hu); selm = (es <= -1.5 * Hu)
    tails = []
    for gl1, gt1 in zip(GL, GT):
        Fl1, Ft1 = spectrum(gl1, gt1, dt, sig_s, es); f1 = Fl1 / Ft1; tails.append(float(np.mean((f1 - mb)[sel])))
    res.update({'tail_excess': float(np.mean((f - mb)[sel])), 'tail_excess_neg': float(np.mean((mb - f)[selm])), 'tail_excess_per_seed': tails})
    json.dump(res, open('d11_%s.json' % name, 'w'))
    print(name, 'H_eff %.5g' % Hm, 'T_fit/H %.4f (1/2pi = %.4f), ratio %.3f, rms %.2e, per seed' % (T / Hu, 1/(2*np.pi), T / (Hu/(2*np.pi)), rms),
          np.round(res['T_per_seed_over_H'], 4), 'tail excess %.2e' % res['tail_excess'], np.round(tails, 5), 'g<(0) %.4f gtot(0) %.4f' % (res['g_less_0'], res['g_tot_0']), '%.0f s' % res['seconds'], flush=True)
