"""Desk tests of CO C6 energy transport and causal source completions.
Python 3 + numpy. Units ħ=c=ell=1. No new CO rules or full C8 model.
"""
import numpy as np
from fractions import Fraction as F

# 1D periodic Wilson-Dirac stand-in. H(k)=alpha sin k + beta(m+r(1-cos k)).
n, m, r = 48, 0.2, 0.5
alpha = np.array([[0,1],[1,0]], complex)
beta = np.diag([1., -1.]).astype(complex)
H = np.zeros((2*n,2*n),complex)
for x in range(n):
    i=slice(2*x,2*x+2)
    j=slice(2*((x+1)%n),2*((x+1)%n)+2)
    H[i,i] = (m+r)*beta
    hop = alpha/(2j)-r*beta/2
    H[i,j] += hop
    H[j,i] += hop.conj().T
assert np.allclose(H,H.conj().T)
terms=[]
for x in range(n):
    mask = np.repeat(np.arange(n)==x,2)
    terms.append((H*mask[:,None]+H*mask[None,:])/2)
terms=np.array(terms)
assert np.allclose(terms.sum(axis=0),H)
eig,Q=np.linalg.eigh(H)
# Verify spectrum against CO dispersion.
k=2*np.pi*np.arange(n)/n
e=np.sqrt(np.sin(k)**2+(m+r*(1-np.cos(k)))**2)
assert np.max(np.abs(eig-np.sort(np.r_[-e,e])))<1e-12

x=np.arange(n); a=12
psi=np.zeros(2*n,complex)
psi[0::2]=np.exp(-((x-a)/3)**2/2+0.35j*x)
# Positive-band projection, a one-particle excitation, not full filled sea.
coef=Q.conj().T@psi
coef[eig<0]=0
coef/=np.linalg.norm(coef)

def profile_and_flow(psi):
    vectors=np.einsum("ijk,k->ij",terms,psi)
    loc=np.real(vectors@psi.conj())
    # Current i->j = i<[H_i,H_j]> = -2 Im <H_i psi|H_j psi>
    J=-2*np.imag(vectors.conj()@vectors.T)
    d=2*np.imag(vectors.conj()@(H@psi))
    return loc,J,d

ts=np.linspace(0,3,601)
Es=[]; outs=[]; max_res=0.; max_far=0.
for t in ts:
    st=Q@(coef*np.exp(-1j*eig*t))
    loc,J,d=profile_and_flow(st)
    Es.append(loc); outs.append(J.sum(axis=1))
    max_res=max(max_res,float(np.max(np.abs(d+J.sum(axis=1)))))
    sep=abs(x[:,None]-x[None,:]); sep=np.minimum(sep,n-sep)
    max_far=max(max_far,float(np.max(np.abs(J[sep>2]))))
Es=np.array(Es); outs=np.array(outs)
# Simpson time integral independently compared with exact unitary endpoints.
dt=ts[1]-ts[0]
integral=dt/3*(outs[0]+outs[-1]+4*outs[1:-1:2].sum(axis=0)+2*outs[2:-1:2].sum(axis=0))
max_int=float(np.max(np.abs(Es[-1]-Es[0]+integral)))
spread=float(np.ptp(Es.sum(axis=1)))
assert max_res<1e-12 and max_far<1e-12 and max_int<1e-9 and spread<1e-12
print("C6 1D finite-range energy identity (48 sites, m=.2, r=.5)")
print(f"total energy = {Es[0].sum():.12f}")
print(f"maximum total drift = {spread:.3e}")
print(f"maximum local differential residual = {max_res:.3e}")
print(f"maximum integrated local residual = {max_int:.3e}")
print(f"maximum current beyond two bonds = {max_far:.3e}")

# Pre-existing orthogonal equal-energy markers: branch B is a translation.
# This tests conditional expectation, not dynamics of a C8 detector.
EA=Es[0]
EB=np.roll(EA,n//2)
zone=np.minimum(abs(x-a),n-abs(x-a))<=6
print("\nConditional marker updates: p, A change in zone near A, B change in zone near A, total A/B residual")
for p in (0.1,0.5,0.9):
    mean=p*EA+(1-p)*EB
    dA,dB=EA-mean,EB-mean
    assert np.max(abs(p*dA+(1-p)*dB))<1e-14
    assert max(abs(dA.sum()),abs(dB.sum()))<1e-12
    assert abs(dA[zone].sum())>1e-3 and abs(dB[zone].sum())>1e-3
    print(f"{p:.1f} | {dA[zone].sum():+.9f} | {dB[zone].sum():+.9f} | {dA.sum():+.2e}, {dB.sum():+.2e}")

# Plane-wave energy flux epsilon v_g and quasimomentum k on the lattice.
print("\nDispersion: m, k, epsilon*v_g, (epsilon*v_g)/k")
for mm in (0.001,0.2):
    for kk in (0.02,0.5,1.2):
        ev=np.sin(kk)*(np.cos(kk)+r*(mm+r*(1-np.cos(kk))))
        print(f"{mm:g} | {kk:g} | {ev:.9f} | {ev/kk:.9f}")

# Causal mathematical completion in 1+1 dimensions:
# F^nu=delta impulse (Q_E,Q_p) at (t0,x0).
# Solve Box V=F retarded. X emits two signed null pulses:
# pulse weights w_s = -(Q_E+s Q_p)/2, momentum s*w_s, speed s.
# Material change is a free moving positive/negative source at speed v.
def moment(t,events,v):
    e=p=d=F(0); ex=px=dx=F(0)
    for t0,x0,QE in events:
        if t<=t0: continue
        Qp=v*QE
        age=t-t0
        e+=QE; p+=Qp; d+=QE*(x0+v*age)
        for s in (-1,1):
            w=-(QE+s*Qp)/2
            pos=x0+s*age
            ex+=w; px+=s*w; dx+=pos*w
        assert e+ex==p+px==d+dx==0
    return (e,p,d),(ex,px,dx)
print("\n1+1 retarded correction: signed energy/momentum/dipole balance")
cases=0
for v in (F(0),F(3,5)):
  for p in (F(1,10),F(1,2),F(9,10)):
    for q in (1-p,-p):
      for delay in (F(0),F(3)):
        gamma=F(1) if v==0 else F(5,4)
        QE=q*100*gamma
        ev=[(F(2),F(0)+v*2,QE),(F(2)+delay,F(8)+v*(2+delay),-QE)]
        for t in (F(1),F(5,2),F(6),F(20)):
          moment(t,ev,v); cases+=1
print(f"Exact moment checks passed: {cases} histories/time slices.")
v=F(3,5)
ev=[(F(2),v*2,F(125,2)),(F(5),8+v*5,F(-125,2))]
for t in (F(3),F(6)):
    print(f"t={t}: matter, correction = {moment(t,ev,v)}")
print("At positive source event QE=62.5, Qp=37.5: pulse energy left=-12.5, right=-50.")

# Steering witness: same local density operator but different distributions
# of instantaneous deterministic branch expectation of local energy.
print("\nInstantaneous conditional source: remote basis, mean, variance")
for basis,values in (("path",(F(0),F(100))),("eraser",(F(50),F(50)))):
    mu=sum(values)/2
    var=sum((val-mu)**2 for val in values)/2
    print(basis,mu,var)

# Ideal path-preserving binary quantum instrument, strength D.
print("\nReadable source record strength D, remaining visibility V, D^2+V^2")
for D in (0,.25,.5,.75,1):
    KA=np.sqrt(np.array([(1+D)/2,(1-D)/2]))
    KB=KA[::-1]
    V=float(KA@KB)
    assert abs(V*V+D*D-1)<1e-12
    print(f"{D:.2f} | {V:.9f} | {D*D+V*V:.9f}")
# Causality scope: exponential of a finite-range Hamiltonian has tails.
# Localized full-walk basis state (not projected into positive band).
delta=np.zeros(2*n,complex); delta[2*a]=1
step=.4
out=Q@((Q.conj().T@delta)*np.exp(-1j*eig*step))
print("\nC6 exponential-step tail from a localized full-walk basis state, tau_f=0.4")
for d in (1,2,3,4,5):
    prob=float(np.sum(np.abs(out[2*(a+d):2*(a+d)+2])**2))
    print(f"distance {d}: {prob:.6e}")
assert np.sum(np.abs(out[2*(a+2):2*(a+2)+2])**2)>1e-8
print("All desk checks passed.")
