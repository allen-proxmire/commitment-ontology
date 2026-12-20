"""1+1 null-edge quantum-history comparison, not an amendment of CO.
Python 3 + NumPy. Units hbar=c=ell=1; nominal light hand-on-count unit.
"""
import numpy as np
from math import sin, cos, sqrt, floor, pi
from collections import defaultdict
from fractions import Fraction

# Event (n,x) consumes two incoming directed modes, emits two to its
# neighbours. Rank n is used for building/testing, never as a scheduler.
# Even/odd sublattices form separate diamond graphs; use one parity.
L=16; depth=12; mu=.31
sigx=np.array([[0,1],[1,0]],complex)
C=cos(mu)*np.eye(2)-1j*sin(mu)*sigx
assert np.max(np.abs(C.conj().T@C-np.eye(2)))<1e-14
vertices=[(n,x) for n in range(depth) for x in range(L) if (n+x)%2==0]
initial=[(0,x) for x in range(0,L,2)]
rng=np.random.default_rng(821)
psi=rng.normal(size=(len(initial),2))+1j*rng.normal(size=(len(initial),2))
psi/=np.linalg.norm(psi)
initial_edges={(n,x,d):psi[i,d] for i,(n,x) in enumerate(initial) for d in range(2)}
# A conserved, energy-like comparison observable on common reference cuts.
# Full coined walk on both parities maps parity to other. Its one-step
# sin-quasienergy is odd under parity; use two-step U^2 on this parity.
# K=(U^(-2)-U^2)/(4i), a Hermitian local operator of range <=2,
# is preserved from even cut to even cut, approximates continuum H
# in the low-E sector. Build on even-cut vector only.
def equal_step(state,n):
    z={}
    for x in range(L):
        if (n+x)%2: continue
        z[x]=C@state[x]
    return {x:np.array([z[(x-1)%L][0],z[(x+1)%L][1]]) for x in range(L) if (n+1+x)%2==0}
def even_twostep(v):
    a={x:v.reshape(-1,2)[i] for i,x in enumerate(range(0,L,2))}
    a=equal_step(equal_step(a,0),1)
    return np.concatenate([a[x] for x in range(0,L,2)])
I=np.eye(2*len(initial),dtype=complex)
U2=np.column_stack([even_twostep(v) for v in I.T])
assert np.max(np.abs(U2.conj().T@U2-I))<1e-14
K=(U2.conj().T-U2)/(4j)
assert np.max(np.abs(K-K.conj().T))<1e-14
assert np.max(np.abs(K@U2-U2@K))<1e-14
chi=(K@psi.ravel()).reshape(-1,2)
chi_edges={(n,x,d):chi[i,d] for i,(n,x) in enumerate(initial) for d in range(2)}
def evolve(seed=None, priority="random"):
    # Each edge is a live mode, already available to the next event.
    live=dict(initial_edges); aux=dict(chi_edges)
    remaining=set(vertices); order=[]
    initial_norm=sum(abs(v)**2 for v in live.values())
    initial_E=sum((v.conjugate()*aux[k]).real for k,v in live.items())
    max_norm=max_E=0.
    rng=np.random.default_rng(seed)
    while remaining:
        ready=sorted((n,x) for n,x in remaining if (n,x,0) in live and (n,x,1) in live)
        assert ready
        if priority=="level":
            n,x=ready[0]
        elif priority=="depth":
            n,x=max(ready)
        else:
            n,x=ready[rng.integers(len(ready))]
        keys=[(n,x,0),(n,x,1)]
        v=C@np.array([live.pop(k) for k in keys])
        w=C@np.array([aux.pop(k) for k in keys])
        outputs=[(n+1,(x+1)%L,0),(n+1,(x-1)%L,1)]
        for k,a,b in zip(outputs,v,w):
            assert k not in live
            live[k]=a; aux[k]=b
        remaining.remove((n,x)); order.append((n,x))
        max_norm=max(max_norm,abs(sum(abs(v)**2 for v in live.values())-initial_norm))
        max_E=max(max_E,abs(sum((v.conjugate()*aux[k]).real for k,v in live.items())-initial_E))
    out=np.array([live[depth,x,d] for x in range(0,L,2) for d in range(2)])
    assert np.max(np.abs(np.linalg.matrix_power(U2,depth//2)@psi.ravel()-out))<1e-13
    assert abs(np.vdot(out,K@out).real-initial_E)<1e-13
    assert max_norm<1e-13 and max_E<1e-13
    descents=sum(b[0]<a[0] for a,b in zip(order,order[1:]))
    return out, max_norm, max_E, descents
ref,*_=evolve(0,"level")
print("One diamond parity, ring L=16, 12 levels for the boundary, 96 local events.")
print("128 random topological schedules + a greedy depth-first schedule.")
diff=[]; norms=[]; energies=[]; desc=[]
for i in range(128):
    a,b,c,d=evolve(i);diff.append(np.max(abs(a-ref))); norms.append(b); energies.append(c); desc.append(d)
a,b,c,d=evolve(0,"depth"); diff.append(np.max(abs(a-ref))); norms.append(b); energies.append(c); desc.append(d)
assert max(diff)<1e-13 and min(desc)>0
print(f"Max final complex amplitude difference {max(diff):.3g}")
print(f"Max norm drift on arbitrary live cuts {max(norms):.3g}")
print(f"Max transported cross-current drift on arbitrary live cuts {max(energies):.3g}")
print(f"Rank descents in schedules min/max {min(desc)}/{max(desc)}")
print(f"Initial/final energy-like reference observable {np.vdot(psi.ravel(),K@psi.ravel()).real:.12f}/{np.vdot(ref,K@ref).real:.12f}")
# Strict support on infinite diamond away from wrap: 8 passes from origin.
L0=128; steps=8
p=np.zeros((L0,2),complex); p[L0//2]=[1,0]
for i in range(steps):
    z=p@C.T
    p=np.stack([np.roll(z[:,0],1),np.roll(z[:,1],-1)],axis=1)
assert np.all(p[:L0//2-steps]==0) and np.all(p[L0//2+steps+1:]==0)
assert abs(np.linalg.norm(p)-1)<1e-13
print(f"Strict support after {steps} light hand-ons: outside cone probability = 0 exactly.")
# Dirac convergence and rate estimators along a group trajectory.
# U(k)=exp(-ik sigma_z) exp(-i mu sigma_x), cos eps=cos k cos mu.
def band(mu,k):
    e=np.arccos(np.clip(cos(mu)*cos(k),-1,1))
    v=cos(mu)*sin(k)/sin(e)
    turn=mu*sin(mu)*cos(k)/sin(e)
    phase=e-k*v
    return e,v,turn,phase
print("\nContiguous scales: (mu,k)=a(0.7,1.1); relative continuum errors")
print("a          energy          group speed      mass-turn rate   trajectory phase rate")
for a in (1.,.5,.25,.125,.0625,.03125,.015625):
    m,k=a*.7,a*1.1; e,v,r,phase=band(m,k)
    E=np.hypot(m,k); v0=k/E; rate=m*m/E
    print(f"{a:8.5f} {abs(e/E-1):.9e} {abs(v/v0-1):.9e} {abs(r/rate-1):.9e} {abs(phase/rate-1):.9e}")
    if a==.015625: assert max(abs(e/E-1),abs(v/v0-1),abs(r/rate-1),abs(phase/rate-1))<.001
print("\nExact discrete rates compared, at fixed mass:")
for k in (0.,.3,1.,1.8,2.8):
    e,v,r,phase=band(mu,k); print(f"k={k:.1f}: eps={e:.9f}, v={v:.9f}, mu*d_eps/d_mu={r:.9f}, eps-k*v={phase:.9f}, mu^2/E={mu**2/np.hypot(mu,k):.9f}")
assert band(mu,1.8)[2]<0 # same positive quasi-energy branch; not a monotone count
# C6's existing exact Wilson flow, not the diamond replacement.
# bare mass generator is m beta; expectation in a positive E eigenstate.
# nearest-axis momentum and finite-k mismatch against chosen count.
print("\nC6 actual Wilson flow axis: r=.5; comparison of rates for m=1e-6")
m=1e-6; rw=.5
for k in (0.,1e-4,1e-3,3e-3,1e-2):
    Mk=m+rw*2*sin(k/2)**2; E=np.hypot(sin(k),Mk)
    v=sin(k)*(cos(k)+rw*Mk)/E
    # Avoid cancellation at small k by using E^2 - k*sin(k)*(cos(k)+rw*Mk)
    turn=m*Mk/E; c10=m*m/E
    phase=E-k*v
    print(f"k={k:.1e}, turn/C10={turn/c10:.9f}, trajectory phase/C10={phase/c10:.9f}")
assert abs((m+rw*2*sin(sqrt(m)/2)**2)/m-1.25)<1e-6
# Null count geometry in graph's rest frame: n+=right displacement of
# null coordinate, n-=left; e.g. integer 4:1 -> v=.6, elapsed=5, proper=4.
print("\nRadar count comparisons in homogeneous null graph:")
for p,q in ((1,1),(4,1),(9,1),(9,4)):
    N=p+q; X=p-q; R=sqrt(4*p*q)
    v=Fraction(X,N)
    print(f"null counts ({p},{q}): delta_N={N}, delta_X={X}, v={v}, proper-hop measure={R:g}, proper/reference={R/N:.9f}")
# Numerical completion accumulator using nominal continuum rate from externally
# specified mass and drift. Fractions provide exact counts in v=3/5 case.
m=Fraction(1,4); beta=Fraction(3,5); gamma_inv=Fraction(4,5)
rho=m*gamma_inv
for N in (1,4,5,11,100):
    S=N*rho; done=S.numerator//S.denominator
    assert 0<=S-done<1
    print(f"N={N}: nominal phase={S}, completed={done}, C1 remainder={S-done}")
# A fixed commitment-free input history cannot distinguish graph depths.
print("Commitment-free light: 2 versus 10 null hand-ons, same zero commitment count.")
# Path-order cannot be inferred from the number of gates alone. Local
# turn and directed transport don't commute in general.
k=.8
S=np.diag([np.exp(-1j*k),np.exp(1j*k)])
order_error=np.linalg.norm(S@C-C@S,2)
assert order_error>.1
print(f"Swapping noncommuting passing/turn operations with equal counts: operator difference={order_error:.9f}")
# Resolved-chain C1/C3 ledger comparison, separate from coherent gate.
# Feed increments externally chosen; admission requires one full free
# quantum at completion; retained fraction delta per completed event.
def ledger(seed):
    rng=np.random.default_rng(seed)
    N=(100,80); pace=(Fraction(1,5),Fraction(3,8)); delta=Fraction(1,10)
    count=[0,0]; hops=[0,0]; phase=[Fraction(0),Fraction(0)]
    free=[Fraction(5),Fraction(5)]; record=[Fraction(0),Fraction(0)]
    while list(N)!=hops:
        avail=[i for i in range(2) if hops[i]<N[i]]
        j=int(rng.choice(avail)); hops[j]+=1; phase[j]+=pace[j]
        if phase[j]>=1:
            assert free[j]>=1
            phase[j]-=1; free[j]-=delta; record[j]+=delta; count[j]+=1
        # The comparison has independent adjacent banks, no passing draws;
        # no temporary engagement holding/chiral path measurement modeled.
        assert free[j]+record[j]==5 and phase[j]>=0 and phase[j]<1
    return (count,free,record,phase)
expected=ledger(0)
for seed in range(1,64): assert ledger(seed)==expected
print("\nResolved-record ledger, 64 interleavings, independent banks:")
print("counts, free, record, remainders:",expected)
# Unordered request conflict: if two full-quantum completions use same
# stock, order choice changes which place receives record. This is an
# admission-rule counterexample, not a whole C8 instrument.
def shared(order):
    free=Fraction(11,10); delta=Fraction(1,5); records=[Fraction(0),Fraction(0)]
    for j in order:
        if free>=1:
            free-=delta; records[j]+=delta
    assert free+sum(records)==Fraction(11,10)
    return free, records
print("Shared bank with two full-quantum requests:",shared((0,1)),shared((1,0)))
assert shared((0,1))!=shared((1,0))
# Ungraded directed diamond: subdividing one branch inserts a pass
# while keeping the same endpoints; unit edge rank inconsistent.
def ranks(edges):
    pred=defaultdict(list); vertices=set()
    for a,b in edges: pred[b].append(a); vertices|={a,b}
    rank={}
    while len(rank)<len(vertices):
        ready=sorted(x for x in vertices-rank.keys() if all(y in rank for y in pred[x]))
        assert ready
        for x in ready:
            proposed={rank[y]+1 for y in pred[x]} or {0}
            if len(proposed)!=1: return None
            rank[x]=proposed.pop()
    return rank
balanced=[("s","a"),("s","b"),("a","t"),("b","t")]
refined=[("s","a"),("s","b"),("a","t"),("b","c"),("c","t")]
print("Equal-hop diamond rank:",ranks(balanced))
print("One branch subdivided (lengths 2,3): equal-unit rank:",ranks(refined))
assert ranks(balanced)["t"]==2 and ranks(refined) is None
print("All desk checks passed.")
