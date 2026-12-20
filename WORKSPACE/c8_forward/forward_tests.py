"""Desk comparators for C8: not a new rule or a full CO simulation.
N counts distinct delivered quanta in the specified comparator.
Units hbar=c=1. Rates and apparatus parameters are illustrative, not fits.
"""
import numpy as np
from scipy.linalg import expm, eigh

def near(x, y, tol=1e-10):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol, (x,y)

# --- 1. Weak broad contact + N distinct downstream deliveries.
# This is the classical/monitored Markov approximation, not ontic C8.
# State 0=no contact; state j+1=contact plus j deliveries; N+1=complete.
def chain(N, R, gamma, t):
    rates = np.r_[R, np.broadcast_to(gamma, (N,))]
    Q = np.zeros((N+2, N+2))
    for j, r in enumerate(rates):
        Q[j,j] = -r
        Q[j+1,j] = r
    initial = np.zeros(N+2)
    initial[0] = 1
    v = expm(t*Q)@initial
    near(v.sum(),1)
    assert v.min() > -1e-12
    F = v[-1]
    f = rates[-1]*v[-2]
    S = v[:-1].sum()
    k = np.r_[0, np.arange(N+1)]
    mean_count = k@v
    return F,f,S,mean_count

Gamma,V = 4., .2
R = 4*V**2/Gamma
assert V < Gamma/4
p = .5
N = 50
print("Broad contact / downstream first-completion comparator: N=50, Gamma=4, V=0.2, R=%.6f"%R)
print("branch A: gamma=1; branch B: gamma=4; same opening and energy per delivery")
print("t  F_A F_B P(A|no) P(A|yes) dP(A|no)/dt expected delivered counts A B")
for t in [10.,25.,50.,100.,200.]:
    A,fa,Sa,ka = chain(N,R,1.,t)
    B,fb,Sb,kb = chain(N,R,4.,t)
    Sno = p*Sa+(1-p)*Sb
    Fyes = p*A+(1-p)*B
    pn = p*Sa/Sno
    py = p*A/Fyes
    dp = pn*(1-pn)*(fb/Sb-fa/Sa)
    dt=1e-4
    def no_at(t):
        sa = chain(N,R,1.,t)[2]
        sb = chain(N,R,4.,t)[2]
        return p*sa/(p*sa+(1-p)*sb)
    near(dp,(no_at(t+dt)-no_at(t-dt))/(2*dt),2e-8)
    near(Sno*pn+Fyes*py,p)
    # No flux through remote regions. Complementary changes of conditional source.
    U=10.
    dEA=U*(pn-p)
    dEB=-dEA
    near(dEA+dEB,0.)
    print(f"{t:5.0f} {A:.8f} {B:.8f} {pn:.8f} {py:.8f} {dp:+.8f} {ka:.5f} {kb:.5f}")
print("No-click derivative and outcome-average identities passed.")
print("Mean completion times: A %.2f, B %.2f"%(1/R+N,1/R+N/4))
# A branch that has a downstream unavailable transition; opening contact same.
g = np.ones(N)
g[24] = 0.
F,f,S,k = chain(N,R,g,2000.)
near(F,0.)
near(k,24.)
near(S,1.)
print(f"Stalled branch: F={F:.1f}, mean delivered={k:.1f}, opening still R={R:.2f}")

# --- 1b. Same completion statistics do not fix the no-result instrument.
# A two-dimensional record-correlated input; the flag identifies surviving
# branches but does not reveal the microscopic state of the environment.
t=50.
FA,fa,SA,ka=chain(N,R,1.,t)
FB,fb,SB,kb=chain(N,R,4.,t)
D=np.diag(np.sqrt([SA,SB]))
Z=np.diag([1.,-1.])
psi=np.array([np.sqrt(p),np.sqrt(1-p)])
rho=np.outer(psi,psi)
effects=[np.diag([FA,0.]),np.diag([0.,FB])]
print("\nNo-result instrument ambiguity at t=50, same click effects:")
for eta in [0.,.25,.5]:
    Ms=[np.sqrt(1-eta)*D,np.sqrt(eta)*Z@D]
    E=sum(M.T.conj()@M for M in Ms)
    near(E,D@D)
    near(E+sum(effects),np.eye(2))
    out=sum(M@rho@M.T.conj() for M in Ms)
    q=np.trace(out).real
    out/=q
    near(q,p*SA+(1-p)*SB)
    near(out[0,0],p*SA/q)
    near(out[0,1],(1-2*eta)*np.sqrt(p*(1-p)*SA*SB)/q)
    print(f"eta={eta:.2f} no-click probability={q:.8f} P(A|no)={out[0,0]:.8f} off-diagonal={out[0,1]:.8f}")

# --- 2. Exact autonomous resonant hand-on model.
# Prefix j: j distinct donor/receiver pairs transferred, with N excitations in
# the full sector. H0=N*epsilon I. A conditional resonant exchange on each
# link gives H_int in this subspace; reverse by -H_int (no new excitation).
# Couplings are chosen for perfect transfer, not inferred or fitted in CO.
def ladder(N, Omega, eps=1.):
    H = np.zeros((N+1,N+1))
    for j in range(N):
        H[j+1,j] = H[j,j+1] = Omega/2*np.sqrt((j+1)*(N-j))
    H0 = eps*N*np.eye(N+1)
    near(H@H0-H0@H,0)
    w,v=eigh(H)
    T=np.pi/Omega
    U=(v*np.exp(-1j*w*T))@v.T
    psi=np.zeros(N+1,dtype=complex)
    psi[0]=1
    end=U@psi
    # Full transfer: each donor excitation ends on its own receiver.
    near(abs(end[-1])**2,1)
    near(abs(end.conj()@H@end-psi.conj()@H@psi),0,2e-8)
    near(np.linalg.norm(U.conj().T@end-psi),0,1e-10)
    # Coherent two-rail marked histories; exact reversal of detector within each.
    # A selective which-rail Lüders update destroys the off-diagonal.
    for p in [.2,.5]:
        initial=np.r_[np.sqrt(p)*psi,np.sqrt(1-p)*psi]
        evolved=np.r_[np.sqrt(p)*end,np.sqrt(1-p)*end]
        # unselective threshold-only projector does nothing at certain N.
        projected=evolved.copy()
        projected[:N]=0
        projected[N+1:2*N+1]=0
        near(np.linalg.norm(projected-evolved),0)
        back=np.r_[U.conj().T@projected[:N+1],U.conj().T@projected[N+1:]]
        pure_echo=abs(initial.conj()@back)**2
        # unobserved result of two orthogonal, rail-selective projections
        A=evolved.copy(); A[N+1:]=0
        B=evolved.copy(); B[:N+1]=0
        a=np.r_[U.conj().T@A[:N+1],U.conj().T@A[N+1:]]
        b=np.r_[U.conj().T@B[:N+1],U.conj().T@B[N+1:]]
        collapsed_echo=abs(initial.conj()@a)**2+abs(initial.conj()@b)**2
        near(pure_echo,1)
        near(collapsed_echo,p*p+(1-p)**2)
        print(f"N={N:2d} p={p:.1f} complete={abs(end[-1])**2:.10f} threshold-only echo={pure_echo:.10f} rail-update echo={collapsed_echo:.10f}")
print("\nAutonomous resonant exchange comparator: exact reversal; no broad opening modeled.")
for n in [1,5,50,80]:
    ladder(n,.7)
print("All desk checks passed.")
