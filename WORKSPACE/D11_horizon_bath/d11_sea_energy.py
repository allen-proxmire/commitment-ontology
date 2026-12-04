"""D11, sea energy: how much energy do births leave in the sea when the joining time follows the expansion?

An open line of N0 places, the massless step (d11_run.py's Hmul, path Q), its lower half filled.  Each settled link
splits at rate H until the line holds a*N0 places; a new place enters decoupled with its lower state filled (one more
filled state) and joins over Tj.  When the last join has settled, the sea's energy above the lowest state of the final
line is read:  E - E0 = sum over upper states of E_k n_k + sum over lower states of |E_k| (1 - n_k).
Reported per place and per birth, split at |E| = 3 H_eff, beside a thermal sea at T = H_eff / 2 pi on the same line.
"""
import numpy as np, sys, json, time, os, pickle
import d11_run as d
d.PATH = 'Q'

def run(N0, a, H, Tj, seed, dt=0.25, order=14, ckpt=None, budget=None):
    """ckpt, budget: the state is saved to ckpt and the run stops (returns None) after budget seconds; a later call resumes it."""
    t_start = time.time()
    rng = np.random.default_rng(seed); n = N0
    eye = np.eye(2*n, dtype=complex).reshape(n, 2, 2*n)
    Hm = d.Hmul(eye, np.ones(n - 1), np.zeros(n - 2)).reshape(2*n, 2*n)
    w, vec = np.linalg.eigh(Hm); V = vec[:, :n].reshape(n, 2, n).copy()
    tb = np.full(n, -1e9); target = int(a*N0); k = 0; births = 0; size_sum = 0.0; t = 0.0
    if ckpt and os.path.exists(ckpt):
        V, tb, k, births, size_sum, st = pickle.load(open(ckpt, 'rb')); rng.bit_generator.state = st
    while True:
        if ckpt and budget and time.time() - t_start > budget:
            pickle.dump((V, tb, k, births, size_sum, rng.bit_generator.state), open(ckpt, 'wb'), protocol=4); return None
        t = k*dt
        if tb.size < target and H > 0:
            s = (t - tb) >= Tj
            pick = np.nonzero((rng.random(tb.size - 1) < H*dt) & s[:-1] & s[1:])[0][:target - tb.size]
            if pick.size:
                m = pick.size; tb = np.insert(tb, pick + 1, t)
                V = np.insert(V, pick + 1, np.zeros((m, 2, V.shape[2]), complex), axis=0)
                new = np.zeros((V.shape[0], 2, m), complex); new[pick + 1 + np.arange(m), 1, np.arange(m)] = 1.0   # lower state, sz = -1
                V = np.concatenate([V, new], axis=2); births += m
            size_sum += tb.size*dt
        elif H == 0 and t >= Tj: break
        elif H > 0 and (t - tb.max()) >= Tj: break
        s1, s2 = d.strengths(tb, (k + 0.5)*dt, Tj)
        V = d.step(V, s1, s2, dt, sign=-1, order=order); k += 1
    n = tb.size; assert V.shape[2] == n
    eye = np.eye(2*n, dtype=complex).reshape(n, 2, 2*n)
    Hm = d.Hmul(eye, np.ones(n - 1), np.zeros(n - 2)).reshape(2*n, 2*n)
    w, vec = np.linalg.eigh(Hm); A = vec.conj().T @ V.reshape(2*n, n)
    occ = (abs(A)**2).sum(1)                                   # filling of each state of the final line
    exc = np.where(w > 0, w*occ, -w*(1 - occ))                  # energy above the lowest state, state by state
    He = births/size_sum if births else 0.0
    out = dict(N0=N0, a=a, H=H, Tj=Tj, seed=seed, n=n, births=births, H_eff=He, t_end=t, norm_err=float(abs(occ.sum() - n)),
               excess=float(exc.sum()), per_place=float(exc.sum()/n), per_birth=float(exc.sum()/births) if births else 0.0,
               quanta_per_place=float((np.where(w > 0, occ, 1 - occ)).sum()/n))
    if He > 0:
        low = abs(w) < 3*He; T = He/(2*np.pi)
        out.update(per_place_low=float(exc[low].sum()/n), per_place_high=float(exc[~low].sum()/n),
                   thermal_per_place=float((abs(w)/(np.exp(abs(w)/T) + 1)).sum()/n))
    return out

if __name__ == '__main__':
    cfg = json.loads(sys.argv[1]); t0 = time.time()
    ck = 'ckpt_sea_%s.pkl' % cfg['name'] if cfg.get('budget') else None
    r = run(cfg['N0'], cfg.get('a', 4), cfg['H'], cfg['Tj'], cfg['seed'], cfg.get('dt', 0.25), cfg.get('order', 14), ck, cfg.get('budget'))
    if r is None: print(cfg['name'], 'paused', flush=True); sys.exit(3)
    if ck and os.path.exists(ck): os.remove(ck)
    r['seconds'] = time.time() - t0; json.dump(r, open('d11_sea_%s.json' % cfg['name'], 'w'))
    print(cfg['name'], ' '.join('%s %.4g' % (k, v) for k, v in r.items()), flush=True)
