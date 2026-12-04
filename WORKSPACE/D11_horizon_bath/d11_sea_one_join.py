"""One join alone on a still open line (path Q): the energy it leaves in the sea against its length T.
Beside d11_sea_energy.py: there every birth joins over T_j on a growing line; here a single place joins a line at rest."""
import numpy as np, sys
import d11_run as d
d.PATH = 'Q'
def one(N, T, dt=0.5, order=14):
    eye = np.eye(2*N, dtype=complex).reshape(N, 2, 2*N)
    w, vec = np.linalg.eigh(d.Hmul(eye, np.ones(N - 1), np.zeros(N - 2)).reshape(2*N, 2*N)); V = vec[:, :N].reshape(N, 2, N).copy()
    p = N//2; tb = np.insert(np.full(N, -1e9), p, 0.0)
    V = np.insert(V, p, np.zeros((1, 2, N), complex), axis=0)
    new = np.zeros((N + 1, 2, 1), complex); new[p, 1, 0] = 1.0; V = np.concatenate([V, new], axis=2)
    for k in range(int(round(T/dt))):
        s1, s2 = d.strengths(tb, (k + 0.5)*dt, T); V = d.step(V, s1, s2, dt, sign=-1, order=order)
    n = N + 1; eye = np.eye(2*n, dtype=complex).reshape(n, 2, 2*n)
    w, vec = np.linalg.eigh(d.Hmul(eye, np.ones(n - 1), np.zeros(n - 2)).reshape(2*n, 2*n))
    occ = (abs(vec.conj().T @ V.reshape(2*n, n))**2).sum(1)
    return float(np.where(w > 0, w*occ, -w*(1 - occ)).sum())
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 480; prev = None
    for T in (10, 20, 40, 80, 160, 320, 640):
        e = one(N, T, 0.25 if T <= 20 else 0.5)
        print("line %d  T %4d  energy left %.4e" % (N, T, e) + ("   slope %.2f" % (np.log(prev/e)/np.log(2)) if prev else ""), flush=True); prev = e
