"""Does a single history pin a body's place? One dimension across, a screen of local absorbers
at distance L. A body at x scatters a small part eps of each incoming quantum. A quantum is
taken up at screen point y with amplitude a(y|x). Given the record of arrivals y_1..y_n, the
body's place distribution is updated by |a(y|x)|^2 (the update conditions the body on what
was resolved):   P_c(x) = P(x) |a(y|x)|^2 / sum_x P(x) |a(y|x)|^2.
Case A: the absorbers take up the scattered part only: a = eps*exp(i k r(y,x)): |a| has no x in it
        beyond the slow 1/r: what narrowing there is, is geometric, on the scale of L.
Case B: the absorbers take up the whole of the quantum's wave, direct part plus scattered part:
        a = 1 + eps*exp(i k (r(y,x) - L)): the arrival pattern carries the body's place."""
import numpy as np
rng = np.random.default_rng(7)
lam = 1.0; k = 2*np.pi/lam; L = 200.0; eps = 0.05
xs = np.linspace(-6, 6, 2401)            # candidate places of the body, in wavelengths
ys = np.linspace(-300, 300, 6001)        # screen
x_true = 1.3
def amp(y, x, case):
    r = np.sqrt(L**2 + (y - x)**2)
    s = eps*np.exp(1j*k*(r - L))*np.sqrt(L/r)
    return s if case == "A" else 1 + s
def run(case, n):
    logp = -0.5*(xs/2.0)**2              # prior: spread of 2 wavelengths
    py = np.abs(amp(ys, x_true, case))**2; py /= py.sum()
    for y in rng.choice(ys, size=n, p=py):
        logp += np.log(np.abs(amp(y, xs, case))**2)
    logp -= n*np.log((np.abs(amp(ys[:, None], xs[None, :], case))**2).sum(0))   # chance of an arrival, normalised over the screen for each place
    p = np.exp(logp - logp.max()); p /= p.sum()
    m = (p*xs).sum(); return m, np.sqrt((p*(xs-m)**2).sum())
print("true place %.2f wavelengths; start spread 2.00" % x_true)
for case in ("A", "B"):
    for n in (1000, 10000, 100000):
        m, s = run(case, n)
        print("case %s, %6d arrivals: mean %+.3f, spread %.4f wavelengths" % (case, n, m, s))
F = 0.5*(eps*k)**2
print("case B against 1/sqrt(F n) with F = (eps k)^2 / 2 per arrival: %.4f at n = 100000 (the toy's own F is about 4%% lower)" % (1/np.sqrt(F*1e5)))
print("in scattered quanta (n_sc = eps^2 n): spread = (lambda / 2 pi) sqrt(2 / n_sc)")
