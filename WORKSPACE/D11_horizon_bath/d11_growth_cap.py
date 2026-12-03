"""Desk: how fast a line grows when only settled links may split (a clause of runs D11 and D12).
Each settled link splits at rate H; a new place blocks its two links for the joining time Tj.
Prints the measured e-fold rate times Tj, and the share of places in mid-join, as H*Tj grows."""
import numpy as np
def grow(H, Tj, N0=200, target=200000, dt=0.5, seed=1):
    rng = np.random.default_rng(seed); tb = np.full(N0, -1e9); t = 0.0; hist = []
    while tb.size < target:
        s = (t - tb) >= Tj
        pick = np.nonzero((rng.random(tb.size - 1) < H*dt) & s[:-1] & s[1:])[0]
        if pick.size: tb = np.insert(tb, pick + 1, t)
        t += dt; hist.append((t, tb.size))
    h = np.array(hist); sel = h[:, 1] > 20*N0
    return np.polyfit(h[sel, 0], np.log(h[sel, 1]), 1)[0], ((t - tb) < Tj).mean()
for HT in (0.16, 0.5, 1.06, 2, 5, 20, 100):
    Tj = 200; g, mid = grow(HT/Tj, Tj)
    print("H*Tj %6.2f : growth rate * Tj = %.3f   places in mid-join %.2f   growth rate / H = %.2f" % (HT, g*Tj, mid, g*Tj/HT))
