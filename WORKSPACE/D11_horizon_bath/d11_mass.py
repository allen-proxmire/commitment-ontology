"""Diagnosis after D11: the gap a row of half-joined places gives the massless step (static).
One joining place per L places at join fraction lam (path B: bridge 1 - lam, two links lam, lift term r sz kept).
The gap at k = 0 times L is the mass per unit density of joining places; averaged over the join it gives the mean
mass of a line with births at rate H and joining time Tj:  m = H Tj <mL>."""
import numpy as np, d11_run as D
def gap(lam, L):
    n = L + 1; tb_l = np.ones(n); tb_l[L//2] = lam          # lam per place: 1 settled
    s1 = np.minimum(tb_l[:-1], tb_l[1:]); s2 = 1.0 - tb_l[1:-1]
    eye = np.eye(2*n, dtype=complex).reshape(n, 2, 2*n)
    Hm = D.Hmul(eye, s1, s2).reshape(2*n, 2*n)
    # close the ring: link from the last place to the first (periodic, k = 0)
    M = np.array([[-0.25, -0.5j], [-0.5j, 0.25]])
    a, b = n-1, 0
    Hm[2*a:2*a+2, 2*b:2*b+2] += M; Hm[2*b:2*b+2, 2*a:2*a+2] += M.conj().T
    w = np.linalg.eigvalsh(Hm); return np.min(np.abs(w))
u = (np.arange(200) + 0.5) / 200; lam = D.smooth(u)
for L in (100, 200, 400):
    g = np.array([gap(l, L) for l in lam]); print("L = %d: mean over the join of (gap x places per joining place) = %.4f; largest %.4f at lam = %.2f" % (L, (g*(L+1)).mean(), (g*(L+1)).max(), lam[np.argmax(g)]))
mL = np.array([gap(l, 400) for l in lam]).mean() * 401
for H, Tj, He in ((0.0025, 32, 0.0021682), (0.005, 32, 0.0038562), (0.0025, 4, 0.0024593)):
    print("H = %.4f, Tj = %g: mean mass m = H_eff Tj <mL> = %.4f = %.2f H_eff" % (H, Tj, He*Tj*mL, Tj*mL))
