"""Check of d11_run's single-vector method against a direct evolution of every filled state (small case, births on)."""
import numpy as np, d11_run as D
def both(H, Tj, W, t0, S, dt, seed):
    # run the module's method but capture w by re-deriving it here from the same log
    rng = np.random.default_rng(seed); K0 = int(round(t0/dt)); KS = int(round(S/dt))
    log, He = D.schedule(H, Tj, W, K0 + KS, dt, rng)
    n0 = 2*W + 1; eye = np.eye(2*n0, dtype=complex).reshape(n0, 2, 2*n0)
    Hm = D.Hmul(eye, np.ones(n0-1), np.zeros(n0-2)).reshape(2*n0, 2*n0); wv, vec = np.linalg.eigh(Hm)
    Phi = vec[:, :n0].reshape(n0, 2, n0); tb = np.full(n0, -1e9); ix = W
    for k in range(K0 + 1):
        pos, popL, popR = log[k]; t = k*dt
        if pos.size:
            base = pos - np.arange(pos.size); tb = np.insert(tb, base, t); ix += int((base <= ix).sum())
            Phi = np.insert(Phi, base, 0, axis=0)
            new = np.zeros((Phi.shape[0], 2, pos.size), complex)
            for j, p in enumerate(pos): new[p, 1, j] = 1
            Phi = np.concatenate([Phi, new], axis=2)
        if popL.size: tb = tb[popL.size:]; ix -= popL.size; Phi = Phi[popL.size:]
        if popR.size: tb = tb[:tb.size-popR.size]; Phi = Phi[:Phi.shape[0]-popR.size]
        if k < K0:
            s1, s2 = D.strengths(tb, (k+0.5)*dt, Tj); Phi = D.step(Phi, s1, s2, dt, sign=-1)
    P = Phi.reshape(-1, Phi.shape[2]); C = P @ P.conj().T
    wb = np.stack([C[:, 2*ix], C[:, 2*ix+1]], axis=1).reshape(-1, 2, 2)
    return wb, ix, log, int(sum(l[0].size for l in log[:K0+1])), tb.size
if __name__ == '__main__':
    H, Tj, W, t0, S, dt, seed = 0.02, 8.0, 30, 150.0, 40.0, 0.5, 3
    wb, ix, log, nb, n = both(H, Tj, W, t0, S, dt, seed)
    # the module's g<(s) from its own w, against g<(s) from the brute-force w evolved the same way
    gl, gt, He = D.run(H, Tj, W, t0, S, dt, seed, 10.0)
    print("births to t0: %d, places in the window at t0: %d" % (nb, n))
    print("g<(0): module %.12f, direct %.12f" % (gl[0].real, (wb[ix, 0, 0] + wb[ix, 1, 1]).real))
    # evolve the direct w forward with the module's stepping and compare the whole g<(s)
    rng = np.random.default_rng(seed); K0 = int(round(t0/dt)); KS = int(round(S/dt)); log2, _ = D.schedule(H, Tj, W, K0 + KS, dt, rng)
    tb = np.full(2*W+1, -1e9); i2 = W
    for k in range(K0 + 1):
        pos, popL, popR = log2[k]
        if pos.size: base = pos - np.arange(pos.size); tb = np.insert(tb, base, k*dt); i2 += int((base <= i2).sum())
        if popL.size: tb = tb[popL.size:]; i2 -= popL.size
        if popR.size: tb = tb[:tb.size-popR.size]
    V = wb.copy(); g = [V[i2, 0, 0] + V[i2, 1, 1]]
    for j in range(KS):
        k = K0 + j
        if j > 0:
            pos, popL, popR = log2[k]
            if pos.size: base = pos - np.arange(pos.size); tb = np.insert(tb, base, k*dt); i2 += int((base <= i2).sum()); V = np.insert(V, base, 0, axis=0)
            if popL.size: tb = tb[popL.size:]; i2 -= popL.size; V = V[popL.size:]
            if popR.size: tb = tb[:tb.size-popR.size]; V = V[:V.shape[0]-popR.size]
        s1, s2 = D.strengths(tb, (k+0.5)*dt, Tj); V = D.step(V, s1, s2, dt, sign=-1); g.append(V[i2, 0, 0] + V[i2, 1, 1])
    print("largest difference in g<(s) over the window: %.2e" % np.max(np.abs(np.array(g) - gl)))
