"""Two screens for a join path, before any run.
1. The gap at k = 0 with one half-joined place per L places (d11_mass.py's measure): must stay closed.
2. One join on a ring, the sea carried through it: the energy left and the pairs left, in all and at long wavelength
   (states of the grown ring with |E| < 0.2), against the joining time.
Paths: B, bridge 1 - lam; Q, bridge 1 - lam^2 (links lam, every lift term kept at r)."""
import numpy as np, sys, d11_run as D
def Hring(lam, L, path, anti=False):
    n = L + 1; l = np.ones(n); l[L//2] = lam
    s1 = np.minimum(l[:-1], l[1:]); s2 = 1.0 - (l[1:-1] if path == 'B' else l[1:-1]**2)
    eye = np.eye(2*n, dtype=complex).reshape(n, 2, 2*n); Hm = D.Hmul(eye, s1, s2).reshape(2*n, 2*n)
    M = np.array([[-0.25, -0.5j], [-0.5j, 0.25]]) * (-1 if anti else 1); a, b = n-1, 0
    Hm[2*a:2*a+2, 2*b:2*b+2] += M; Hm[2*b:2*b+2, 2*a:2*a+2] += M.conj().T
    return Hm
def one_join(L, T, path, dt=0.25):
    n = L + 1; H0 = Hring(0.0, L, path, anti=True); w, v = np.linalg.eigh(H0)
    # lam = 0: the new place is decoupled with levels -r, +r; antiperiodic ring has no zero level: fill the lower half
    occ = v[:, :n]; steps = max(1, int(round(T/dt))); h = T/steps; I = np.eye(2*n)
    for i in range(steps):
        lam = float(D.smooth((i + 0.5)/steps)); Hm = Hring(lam, L, path, anti=True)
        occ = np.linalg.solve(I + 0.5j*h*Hm, (I - 0.5j*h*Hm) @ occ)
    Hf = Hring(1.0, L, path, anti=True); wf, vf = np.linalg.eigh(Hf); q, _ = np.linalg.qr(occ)
    E = np.trace(q.conj().T @ Hf @ q).real - wf[:n].sum()
    up = vf[:, n:]; nk = (np.abs(up.conj().T @ q)**2).sum(axis=1)          # filling of each upper state
    return E, nk.sum(), nk[wf[n:] < 0.2].sum(), int((wf[n:] < 0.2).sum())
if __name__ == '__main__':
    u = (np.arange(100) + 0.5)/100; lam = D.smooth(u)
    for path in ('B', 'Q'):
        g = np.array([np.min(np.abs(np.linalg.eigvalsh(Hring(l, 200, path)))) for l in lam])
        print("path %s: gap at k = 0 times L, mean over the join %.2e, largest %.2e" % (path, (g*201).mean(), (g*201).max()))
    L = 240
    for path in ('B', 'Q'):
        print("path %s, one join on a ring of %d:" % (path, L))
        for T in (4, 8, 16, 32, 64):
            E, npair, nlow, nst = one_join(L, T, path)
            print("  joining time %3d: energy left %.3e, pairs left %.3e, of which at |E| < 0.2 (%d states) %.3e" % (T, E, npair, nst, nlow), flush=True)
