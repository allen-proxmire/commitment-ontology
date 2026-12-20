"""One autonomous two-place comparator, with analytic controls. No fits."""
import numpy as np
from scipy.linalg import expm, eigh
I = np.eye(2); X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.]); A = (I+Z)/2; B=(I-Z)/2
k = lambda a,b,c: np.kron(np.kron(a,b),c)
comm=lambda a,b:a@b-b@a
expect=lambda p,o: np.vdot(p,o@p).real
one=np.eye(8); pa=k(A,I,I); pb=k(B,I,I)
rx_a=k(I,B,I); rx_b=k(I,I,B)
fr_a=one-rx_a; fr_b=one-rx_b
R=rx_a+rx_b; F=fr_a+fr_b
p0=np.array([1.,0.,0.,0.]); plus=np.array([1.,1.])/np.sqrt(2)
minus=np.array([1.,-1.])/np.sqrt(2)
def make(J,g,eps=4):
    h1=eps*pa - .5*J*k(X,I,I)+g*k(A,X,I)
    h2=eps*pb - .5*J*k(X,I,I)+g*k(B,I,X)
    return h1+h2,h1,h2
print("Reversible relation + two local free/receipt stocks: autonomous desk comparator")
print("1. Link observables at fixed stock (J=0.7, alpha=1)")
J=.7; g=.6; eps=4.
for name,p in [("+",plus),("-",minus),("+i",np.array([1,1j])/np.sqrt(2)),("-i",np.array([1,-1j])/np.sqrt(2))]:
    en=expect(p,-J*X); flux=expect(p,J*Y); force=en
    print(f"{name:>2}: P_A={expect(p,A):.6f}; P_B={expect(p,B):.6f}; bond E={en:+.6f}; flux={flux:+.6f}; force={force:+.6f}")
assert np.allclose(1j*comm(-J*X,B),J*Y)
# Check finite differences of two independently prescribed couplings, at reference geometry.
def hlink(d,phi,alpha):
    return -J*np.exp(-alpha*(d-1))*np.array([[0,np.exp(1j*phi)],[np.exp(-1j*phi),0]])
dh=1e-5
phase_derivative=(hlink(1,dh,1)-hlink(1,-dh,1))/(2*dh)
assert np.allclose(phase_derivative,J*Y)
for alpha in (0.,1.,2.):
    mech_force=-(hlink(1+dh,0,alpha)-hlink(1-dh,0,alpha))/(2*dh)
    assert np.allclose(mech_force,-alpha*J*X)
    print(f"alpha={alpha:g}: same reference H, force on bonding state={expect(plus,mech_force):+.6f}")

print("\n2. Closed local Hamiltonian with full energy and action ledger")
H,ha,hb=make(J,g,eps); je=1j*comm(ha,hb)
assert np.allclose(H,H.conj().T) and np.allclose(H,ha+hb)
assert np.allclose(F+R,2*one) and np.allclose(comm(H,F+R),0)
assert np.allclose(1j*comm(H,ha),-je)
assert np.allclose(1j*comm(H,hb),je)
eig,U=eigh(H); assert eig.min()>0
print(f"full H energy spectrum range [{eig.min():.6g}, {eig.max():.6g}]")
for name,rail in [("+",plus),("-",minus),("+i",np.array([1,1j])/np.sqrt(2))]:
    psi0=np.kron(rail,p0)
    v=U.conj().T@psi0
    dt=.005; times=np.arange(0,10+dt/2,dt)
    ps=(np.exp(-1j*np.outer(times,eig))*v)@U.T
    energies=np.einsum("ti,ij,tj->t",ps.conj(),H,ps).real
    ea=np.einsum("ti,ij,tj->t",ps.conj(),ha,ps).real
    eb=np.einsum("ti,ij,tj->t",ps.conj(),hb,ps).real
    j=np.einsum("ti,ij,tj->t",ps.conj(),je,ps).real
    rr=np.einsum("ti,ij,tj->t",ps.conj(),R,ps).real
    ff=np.einsum("ti,ij,tj->t",ps.conj(),F,ps).real
    from scipy.integrate import simpson
    integ=simpson(j,x=times)
    res=max(abs(ea[-1]-ea[0]+integ),abs(eb[-1]-eb[0]-integ))
    print(f"{name}: E={energies[0]:.6f}; drift={np.ptp(energies):.3g}; action error={max(abs(ff+rr-2)):.3g}; integrated local residual={res:.3g}; R range=[{rr.min():.6g},{rr.max():.6g}]; max backwards step={max(-np.diff(rr)):.6g}")
    assert np.ptp(energies)<1e-10 and max(abs(ff+rr-2))<1e-10 and res<1e-8
    assert np.min(np.diff(rr))<-1e-5
# Signed assigned local energy, despite positive total; eigenstate of local term.
local_eig,local_U=eigh(ha)
p=local_U[:,0]
print(f"minimum assigned local h_A={local_eig[0]:.9g}; full H there={expect(p,H):.9g}")
assert local_eig[0]<0<expect(p,H)
# Positive record operator cannot equal signed bond force, regardless of scaling.
assert np.linalg.eigvalsh(-J*X)[0]<0 and np.linalg.eigvalsh(R)[0]>=-1e-12
print("R is positive; bond stress and a chosen local energy assignment can be signed.")

print("\n3. Same local coupling with separated rails (J=0)")
H,_,_=make(0,g,eps)
for gt in (0,np.pi/4,np.pi/2,3*np.pi/4,np.pi):
    t=gt/g
    psi=expm(-1j*H*t)@np.kron(plus,p0)
    mat=psi.reshape(2,4); reduced=mat@mat.conj().T
    vis=2*abs(reduced[0,1]); rr=expect(psi,R)
    assert np.isclose(rr,np.sin(gt)**2) and np.isclose(vis,np.cos(gt)**2)
    print(f"gt={gt:.6f}: expected receipt={rr:.6f}; visibility={vis:.6f}; energy={expect(psi,H):.6f}")
# Finite model cannot have a nonzero PSD rate operator.
rate=1j*comm(H,R); er=np.linalg.eigvalsh(rate)
print(f"receipt rate operator spectrum [{er.min():+.6f},{er.max():+.6f}], trace={np.trace(rate).real:g}")
assert er.min()<0<er.max() and np.isclose(np.trace(rate),0)

print("\n4. Irreversible diagonal readout substituted for coherent receipts")
Hrail=eps*I-J*X
p=.4; K=[np.sqrt(1-p)*I,np.sqrt(p)*A,np.sqrt(p)*B]
assert np.allclose(sum(a.conj().T@a for a in K),I)
for name,psi in [("bonding",plus),("antibonding",minus)]:
    rho=np.outer(psi,psi.conj())
    probs=[np.trace(a@rho@a.conj().T).real for a in K]
    out=sum(a@rho@a.conj().T for a in K)
    dE=np.trace(Hrail@(out-rho)).real
    print(f"{name}: outcomes={np.round(probs,6)}; delta E={dE:+.6f}; visibility={2*abs(out[0,1]):.6f}")
    assert np.allclose(probs,[1-p,p/2,p/2])
    assert np.isclose(dE,(1 if name=="bonding" else -1)*p*J)
    # Unconditional quantum operation with ancillary reference: marginal invariant.
bell=np.array([1,0,0,1])/np.sqrt(2); rho=np.outer(bell,bell)
out=sum(np.kron(a,I)@rho@np.kron(a,I).conj().T for a in K)
marg=lambda x: np.trace(x.reshape(2,2,2,2),axis1=0,axis2=2)
assert np.allclose(marg(out),marg(rho))
print("remote marginal unchanged for this instrument; full conditional gravitational source untested")
print("\n5. Initially correlated local receipt stocks")
# Each branch acts only on its own stock. Full local update is a unitary flip.
for weight in (0., .1, .25, .5):
    env=np.array([np.sqrt(1-weight),0,0,np.sqrt(weight)])
    ea=np.kron(X,I)@env; eb=np.kron(I,X)@env
    RA=np.kron(B,I)
    increase=expect(ea,RA)-expect(env,RA)
    remote_change=expect(eb,RA)-expect(env,RA)
    vis=abs(np.vdot(ea,eb))
    D=np.sqrt(max(0.,1-vis**2))
    print(f"initial |11> weight={weight:g}; A record increase={increase:.6f}; remote change={remote_change:.6f}; visibility={vis:.6f}; trace distance={D:.6f}")
    assert abs(remote_change)<1e-12
    assert increase<=D+1e-12
    assert np.isclose(vis,2*np.sqrt(weight*(1-weight)))
print("The maximally entangled common flip has no mean increase of local receipt stock.")
print("All assertions passed.")
