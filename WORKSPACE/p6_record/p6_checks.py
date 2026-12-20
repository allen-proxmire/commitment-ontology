"""Desk comparators for P6. Python 3, NumPy and SciPy; no fit/no random sampling."""
import numpy as np
from scipy.special import i0e

print("P6 POSITIVE LOCAL RECORD: desk checks (not a proposed law)")
# Orthogonal rail records at rate gamma, either arm; dimensionless exposure m.
print("\n1. Poisson which-way records")
for m in (0.01, -np.log(.97), 1., 4*np.pi):
    print(f"mean count={m:.9g}; visibility={np.exp(-m):.9g}; "
          f"relative SD of occupied-rail draw={1/np.sqrt(m):.9g}")
print("If each light draw is delta*hbar (extra hypothesis), "
      "mean count per optical period = 4*pi, independent of delta.")
wavelength = 1546.12e-9
length = 1000.
# Assuming same rate in optical medium and transit time >= L/c.
cycles = length/wavelength
bound = -np.log(.97)/(4*np.pi*cycles)
print(f"Fiber comparison, minimum optical cycles={cycles:.9g}; "
      f"delta/(a/hbar) <= {bound:.9g} (conditional)")
print("Background in both channels: signal mean=1, a=1, window=1")
for b in (0., 1., 10., 100.):
    exponent = (np.sqrt(b+1)-np.sqrt(b))**2
    print(f"background={b:g}; V={np.exp(-exponent):.9g}; "
          f"excess signal/occupied-channel SD={1/np.sqrt(b+1):.9g}")
# General diagonal Markov count model: coherence attenuation generator.
la = np.array([3., 0., 2.])
lb = np.array([0., 3., 2.])
gamma = .5*np.sum((np.sqrt(la)-np.sqrt(lb))**2)
assert np.isclose(gamma, 3.)
print(f"Separate rate 3 plus common rate 2 => decoherence rate {gamma:g}")

print("\n2. Bell-state remote nonselective measurement")
I = np.eye(2)
za = np.diag([1., 0.])
zb = np.diag([0., 1.])
xp = np.ones((2, 2))/2
xm = I-xp
bell = np.array([1.,0.,0.,1.])/np.sqrt(2)
rho = np.outer(bell, bell)
p = 1-np.exp(-.4)
local = [np.sqrt(1-p)*I, np.sqrt(p)*za, np.sqrt(p)*zb]
def probs(remote):
    after = sum(np.kron(I, r) @ rho @ np.kron(I, r).T for r in remote)
    return np.array([np.trace(np.kron(k,I) @ after @ np.kron(k,I).T)
                     for k in local])
pz, px = probs([za,zb]), probs([xp,xm])
print("order: null, A, B")
print("remote Z:", np.round(pz,9))
print("remote X:", np.round(px,9))
assert np.allclose(pz,px) and np.isclose(pz.sum(),1)
assert np.allclose(sum(k.T@k for k in local),I)

print("\n3. Independent segment counts as actual null-energy source")
for m in (.03, 1., 10., 100.):
    # independent Poisson counts; E_j/E = n_j/m
    mismatch = 1-i0e(2*m)
    print(f"mean count={m:g}; P(nonzero junction residual)={mismatch:.9g}; "
          f"RMS energy jump/E={np.sqrt(2/m):.9g}")
    assert mismatch > 0
print("Identical shared count gives zero jump but random total E_j; "
      "fixed total photon E needs an additional constraint or compensator.")

print("\n4. Free EM: signed vacuum-subtracted local energy")
# Single travelling mode; all other modes vacuum. Dimensionless rho/(hbar*omega/V).
eta = .25
N = 6
a = np.diag(np.sqrt(np.arange(1,N)), 1)
adag = a.T
psi = np.zeros(N); psi[0] = 1; psi[2] = eta
psi /= np.linalg.norm(psi)
theta = np.linspace(0, 2*np.pi, 400, endpoint=False)
def local_energy(t):
    op = adag@a - .5*(np.exp(2j*t)*(a@a)+np.exp(-2j*t)*(adag@adag))
    return np.vdot(psi, op@psi).real
u = np.array([local_energy(t) for t in theta])
formula = (2*eta**2-np.sqrt(2)*eta*np.cos(2*theta))/(1+eta**2)
assert np.allclose(u,formula)
assert u.min()<0<u.mean()
assert np.isclose(u.mean(),np.vdot(psi,adag@a@psi))
print(f"eta={eta}; min local rho={u.min():.9g}; max={u.max():.9g}; "
      f"spatial mean={u.mean():.9g} (in hbar*omega/V units)")
print(f"Traceless EM: min rho+S={2*u.min():.9g}; total E/(hbar*omega)={u.mean():.9g}")
print("All assertions passed.")
