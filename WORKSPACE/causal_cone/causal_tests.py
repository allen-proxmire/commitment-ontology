"""C6 free Wilson flow: strict-cone, CAR, filled-sea and local-circuit comparisons.
Requires Python 3, NumPy and SciPy. Units hbar=c=ell=1; no fit.
"""
import numpy as np
from scipy.linalg import expm
from scipy.special import ive
from math import factorial

I2=np.eye(2); X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1.,-1.])
A=[np.kron(X,q) for q in (X,Y,Z)]
B=np.kron(Z,I2); I4=np.eye(4)
r=.5; m=.2; t=.4; N=48
import os
N=int(os.environ.get("CO_CUBE_N","48"))
# 3D cubic Fourier kernel, both bands, finite periodic box.
k=2*np.pi*np.fft.fftfreq(N)
s=[np.sin(k).reshape(tuple(N if j==i else 1 for j in range(3))) for i in range(3)]
c=[np.cos(k).reshape(tuple(N if j==i else 1 for j in range(3))) for i in range(3)]
M=m+r*sum(1-v for v in c)
E=np.sqrt(sum(v*v for v in s)+M*M)
H=sum(v[...,None,None]*a for v,a in zip(s,A))+M[...,None,None]*B
Q=H/E[...,None,None]
Pm=(I4-Q)/2
U=np.cos(t*E)[...,None,None]*I4-1j*np.sin(t*E)[...,None,None]*Q
assert np.max(np.abs(U@U.conj().swapaxes(-1,-2)-I4))<1e-12
UP=np.exp(1j*t*E)[...,None,None]*Pm
ker=np.fft.ifftn(U,axes=(0,1,2)); ukp=np.fft.ifftn(UP,axes=(0,1,2))
p0=Pm.mean(axis=(0,1,2))
assert abs(np.sum(np.abs(ker)**2)/4-1)<1e-12
print(f"Full three-dimensional free C6 (periodic {N}^3, both bands)")
print("m=.2, r=.5, t=.4; speed c=1. P_avg=Frobenius(U_x0)^2/4.")
print("distance    P_avg          opnorm(U_x0)      max density-commutator norm  sea response")
for n in range(1,7):
    block=ker[n,0,0]; C=ukp[n,0,0]
    sigma=np.linalg.svd(block,compute_uv=False)[0]
    assert sigma>0 and sigma<1
    # For singular vectors f,g, overlap |s|=sigma. Rank-one density
    # commutator has this norm on the one-particle sector (and CAR Fock).
    cn=sigma*np.sqrt(1-sigma*sigma)
    # Actual filled-sea response to sender local phase on fixed first spin.
    # Receiver may project on eigenvector of changed site covariance.
    f=np.eye(4)[:,0]; u=block@f; v=C@f; p=np.vdot(f,p0@f).real
    resp=0.
    for phase in (np.pi/2,-np.pi/2,np.pi):
        a=np.exp(1j*phase)-1
        D=a*np.outer(u,v.conj())+a.conjugate()*np.outer(v,u.conj())+abs(a)**2*p*np.outer(u,u.conj())
        resp=max(resp,np.max(np.abs(np.linalg.eigvalsh(D))))
    print(f"{n:>8}  {np.linalg.norm(block)**2/4: .9e}  {sigma: .9e}  {cn: .9e}  {resp: .9e}")
    if n<=4: assert resp>1e-10
print("All listed distances are outside the nominal c=1 cone at t=.4.")
# Frobenius norm of block at small time using exact shortest path coefficient.
T=-r*B/2+1j*A[0]/2 # ifft convention H(+1) = +i alpha/2 -r beta/2
assert np.max(np.abs(T@T-((r*r-1)/4)*I4))<1e-14
print("\nLeading small-time axis tail (n=1..4), Frobenius ratio at t=.02:")
tt=.02
Ut=np.cos(tt*E)[...,None,None]*I4-1j*np.sin(tt*E)[...,None,None]*Q
K=np.fft.ifftn(Ut,axes=(0,1,2))
for n in range(1,5):
    leading=(-1j*tt)**n*np.linalg.matrix_power(T,n)/factorial(n)
    rel=np.linalg.norm(K[n,0,0]-leading)/np.linalg.norm(leading)
    assert rel<.05
    print(n, f"relative error={rel:.6g}")
# Confirm exact speed bound analytically in note; sample as check.
print(f"\nSampled 3D group speed maxima (r=.5, {N}^3 momentum grid):")
for mass in (0.,.0001,.2,1.,3.):
    mm=mass+r*sum(1-v for v in c); e=np.sqrt(sum(v*v for v in s)+mm**2)
    grad=[np.divide(v*(w+r*mm),e,out=np.zeros_like(e),where=e>1e-14) for v,w in zip(s,c)]
    mx=np.sqrt(sum(v*v for v in grad)).max()
    assert mx<=1+1e-14
    print(f"m={mass:g}: {mx:.12f}")
# Independent direct finite 1D covariance check for the phase-pulse formula.
L=16; H1=np.zeros((L*2,L*2),complex)
T1=-r*Z/2+1j*X/2
for j in range(L):
    sl=slice(2*j,2*j+2); nxt=slice(2*((j+1)%L),2*((j+1)%L)+2)
    H1[sl,sl]=(m+r)*Z
    H1[nxt,sl]=T1
    H1[sl,nxt]=T1.conj().T
en,V=np.linalg.eigh(H1); P=V[:,en<0]@V[:,en<0].conj().T
W=expm(-1j*t*H1); C=W@P
a=np.exp(1j*np.pi/2)-1; phase=np.eye(2*L,dtype=complex); phase[0,0]+=a
D=W@(phase@P@phase.conj().T-P)@W.conj().T
for n in (1,2,3,4):
    sl=slice(2*n,2*n+2); u=W[sl,0]; v=C[sl,0]
    pred=a*np.outer(u,v.conj())+a.conjugate()*np.outer(v,u.conj())+abs(a)**2*P[0,0]*np.outer(u,u.conj())
    assert np.max(np.abs(D[sl,sl]-pred))<1e-14
print("Independent direct 1D filled-sea covariance check: passed.")
# A strictly finite-depth circuit APPROXIMATING 1D flow; not exact C6.
D0=np.kron(np.eye(L),(m+r)*Z)
D1=np.zeros_like(H1); D2=np.zeros_like(H1)
for j in range(L):
    sl=slice(2*j,2*j+2); nxt=slice(2*((j+1)%L),2*((j+1)%L)+2)
    dest=D1 if j%2==0 else D2; dest[nxt,sl]=T1; dest[sl,nxt]=T1.conj().T
assert np.max(np.abs(H1-D0-D1-D2))<1e-14
print("\nFinite-depth symmetric product vs exact 1D flow, one step")
print("time     unitary error(op)     energy-commutator(op)   outside radius 3")
for dt in (.4,.2,.1,.05):
    q0=expm(-1j*dt*D0/2); q1=expm(-1j*dt*D1/2); q2=expm(-1j*dt*D2)
    Zc=q0@q1@q2@q1@q0
    # Only three bond layers; on-site layers do not propagate.
    tail=max(np.linalg.norm(Zc[2*j:2*j+2,:2]) for j in range(4,L-3))
    err=np.linalg.norm(Zc-expm(-1j*dt*H1),2)
    energy=np.linalg.norm(Zc.conj().T@H1@Zc-H1,2)
    assert tail<1e-14 and energy>0 and err>0
    print(f"{dt: .2f}      {err: .9e}          {energy: .9e}          {tail:.3g}")
# Noncommuting adjacent elementary updates; count alone doesn't order them.
u1=expm(-1j*t*D1); u2=expm(-1j*t*D2)
print("Swapping same two adjacent-bond layer events, difference(op):",np.linalg.norm(u1@u2-u2@u1,2))
# P1 continuously read in homogeneous h=0 sector: linearized diffusion,
# infinite 1D Green function e^-2Dt I_n(2Dt); positive every distance.
print("\nP1 linearized continuous-time stock response, D=1 t=.4")
for n in (1,2,3,4,5,6):
    value=ive(n,2*t)
    assert value>0
    print(n,f"{value:.9e}")
print("All registered desk checks passed.")
