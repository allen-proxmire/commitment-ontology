"""Comparisons for C7/P1/P7a: net vs gross hand-ons, shared stock and topology.
Python 3, NumPy, SciPy. Units q=hbar=1; no physical parameter fit.
"""
from fractions import Fraction as F
from math import log, exp
from itertools import permutations
import numpy as np
from scipy.integrate import solve_ivp

# P1 at a 3-site star, h=0. Consider positive stocks 40,10,20 in
# P1's net-flux calculation; the edge feed ledger is separate below.
J=np.log(4/np.array([1.,2.]))
print("P1 star: center 40, outer places 10,20; kappa/q=1.")
print("baseline     gross center->A  reverse A->center  first outward to A  MC")
rng=np.random.default_rng(4242)
for b in (0.5,1.,2.,5.):
    plus=b+J; minus=np.full(2,b)
    assert np.allclose(plus-minus,J)
    # If stationary latency=1 in both directions, the mean in-flight
    # stocks are plus+minus. All examples fit the shared endpoint
    # budget and mean minimum feed; this does not enforce instantaneous
    # occupancy or prove a stationary unequal-stock finite star.
    f=plus+minus
    assert np.all(f>=1) and f.sum()/2<=40 and np.all(f/2<=[10,20])
    p=plus[0]/plus.sum()
    # Exponential random priorities as a dimensionless arbitration law.
    # These are not transit times or physical event clocks.
    u=rng.exponential(size=(100000,2))/plus
    sample=np.mean(u[:,0]<u[:,1])
    assert abs(sample-p)<.006
    print(f"{b:8.2f} {plus[0]:18.9f} {minus[0]:18.9f} {p:18.9f} {sample:.6f}")
print("Same signed P1 currents; different event probabilities even with one common baseline for all edges.")
# Show ideal two-way decomposition given calibrated mean occupancy and latency.
# q=tau=kappa=1, so f is in quantum units, rates in inverse comparison units.
print("\nStationary edge-feed comparison: f=1, latency tau=1, kappa=1")
for ratio in (1.,1.5,exp(1),4.,10.):
    j=log(ratio); plus=(1+j)/2; minus=(1-j)/2
    print(f"ratio={ratio:.6g} J={j:.9f} lambda+={plus:.9f}, lambda-={minus:.9f}, minimum feed={abs(j):.9f}, feasible={minus>=-1e-12}")
assert log(4)>1
# Ordered edge-relaxation flows. P1 exactly per edge using auxiliary dt
# (continuous comparison, not a clock-free implementation).
p0=np.array([4.,2.,1.]); j=log(2); k=log(2)
# F_AB=(-j,j,0); F_BC=(0,-k,k), bracket Dg f-Df g
br=np.array([k,-(j+k),j])/p0[1]
def vf(edge):
    def flow(t,p):
        i,j=edge; out=np.zeros(3); d=log(p[i]/p[j]); out[i]=-d;out[j]=d;return out
    return flow
def evol(edge,p,T):
    return solve_ivp(vf(edge),(0,T),p,rtol=1e-12,atol=1e-14).y[:,-1]
print("\nSame P1 edge flow counts but order exchanged")
print("dt      ||AB then BC - BC then AB||     norm of difference/dt^2 - bracket")
for dt in (.2,.1,.05,.025,.0125,.00625):
    a=evol((1,2),evol((0,1),p0,dt),dt)
    b=evol((0,1),evol((1,2),p0,dt),dt)
    assert abs(a.sum()-7)<1e-12 and abs(b.sum()-7)<1e-12
    err=np.linalg.norm((a-b)/dt**2-br)
    print(f"{dt:.5f} {np.linalg.norm(a-b):.9e} {err:.9e}")
    if dt<=.00625: assert err<.01
# Markov jump chain/time ambiguity at a state: scaling all rates by same
# positive factor preserves next-event probabilities, not residence times.
print("\nJump-order probabilities identical under common scale; waiting measure differs")
rates=np.array([1.,2.,3.])
for scale in (.25,1.,4.):
    scaled=scale*rates
    print(f"scale={scale:g}, probs={scaled/scaled.sum()}, auxiliary mean wait={1/scaled.sum():.9f}")
    assert np.allclose(scaled/scaled.sum(),rates/rates.sum())
# A remote spectator in an unrestricted global event index changes the
# local fraction of counted events, but not a local milestone.
print("\nIndependent spectator: local rate=1 (mathematical comparison)")
for z in (0.,1.,9.,99.):
    print(f"spectator rate={z:g}: local expected count in 100 global events={100/(1+z):.9g}, local count at its tenth event=10")
# A graph has one reserved feed quantum per live undirected edge, free
# reserve at a common source, record stock separate. Allocation is a
# partition; do not double-count the feed at both ends.
def components(nodes,edges):
    seen=set(); cc=0
    for root in nodes:
        if root in seen: continue
        cc+=1; todo=[root]; seen.add(root)
        while todo:
            s=todo.pop()
            for e in edges:
                if s not in e: continue
                z=next(iter(e-{s}))
                if z not in seen: seen.add(z);todo.append(z)
    return cc
def cycle_rank(nodes,edges):
    return len(edges)-len(nodes)+components(nodes,edges)
def edge(x,y): return frozenset((x,y))
# C7-like forced formation candidates given externally; chosen operation
# subdivides a relation and allocates one extra q + retention. Not an
# application of P2 to raw stock and not the late-expansion join.
def run_birth(order,reserve):
    nodes={"S","A","B"};edges={edge("S","A"),edge("S","B")}
    rec={"A":F(0),"B":F(0)};delta=F(1,10);rank0=cycle_rank(nodes,edges)
    total=reserve+len(edges)
    for x in order:
        if reserve<1+delta: continue
        # Engage 1, release 1-delta; pay a separate 1 for increased edge feed.
        reserve-=1;reserve+=1-delta;rec[x]+=delta
        edges.remove(edge("S",x)); y="new_"+x;nodes.add(y)
        edges|={edge("S",y),edge(y,x)};reserve-=1
        assert reserve>=0
        assert reserve+len(edges)+sum(rec.values())==total
        assert cycle_rank(nodes,edges)==rank0
    return (tuple(sorted(nodes)),tuple(sorted(tuple(sorted(e)) for e in edges)),tuple(rec.items()),reserve,rank0)
print("\nC7-like conditional subdivision, two existing fed links; retention=.1")
for reserve in (F(6,5),F(11,5)):
    for order in (("A","B"),("B","A")):
        out=run_birth(order,reserve)
        print(f"initial surplus={reserve}; order={order}: graph={out[1]}, records={out[2]}, remaining surplus={out[3]}, cycle rank={out[4]}")
assert run_birth(("A","B"),F(6,5))!=run_birth(("B","A"),F(6,5))
assert run_birth(("A","B"),F(11,5))==run_birth(("B","A"),F(11,5))
# Once local priorities have been assigned, process only the resulting
# resource-dependency partial order. A,C disjoint; B uses both banks.
# Each admitted birth on its own arm spends q+.1 PER NEEDED bank;
# B uses two banks (illustrative multi-resource atomic operation).
res={"A":(0,), "B":(0,1), "C":(1,)}
def apply_batch(order):
    banks=[F(6,5),F(6,5)]; accepted=set()
    for e in order:
        rr=res[e]
        if all(banks[j]>=F(11,10) for j in rr):
            for j in rr:banks[j]-=F(11,10)
            accepted.add(e)
    assert sum(banks)+F(11,10)*sum(len(res[i]) for i in accepted)==F(12,5)
    return tuple(sorted(accepted)),tuple(banks)
all_orders=list(permutations(("A","B","C"))); comparisons=0
print("\nFrozen local arbitration batches (A,C disjoint; B conflicts with both)")
for ticket_order in all_orders:
    precedence={(a,b) for i,a in enumerate(ticket_order) for b in ticket_order[i+1:] if set(res[a])&set(res[b])}
    legal=[o for o in all_orders if all(o.index(a)<o.index(b) for a,b in precedence)]
    out={apply_batch(o) for o in legal}
    assert len(out)==1; comparisons+=len(legal)
    print(f"tickets={ticket_order}, legal schedules={len(legal)}, accepted={next(iter(out))[0]}")
print(f"{comparisons} permitted serializations across six frozen priority assignments: each assignment invariant.")
# Uniform random priorities give B wins iff B smallest; otherwise A,C
# win (B waits behind one; after that request consumes bank it fails).
samples=rng.exponential(size=(100000,3))
emp=np.mean(np.argmin(samples,axis=1)==1)
print(f"Equal weights, one-round probability B admitted (analytic 1/3): {emp:.6f}")
assert abs(emp-1/3)<.006
# Stock and topology arithmetic, not a simulation of the Big Bang.
print("\nShared-stock budget examples")
for n in (6,11,12,24):
    E=n*(n-1)//2
    print(f"complete start N={n}: E={E}, minimum feed/place={F(E,n)}, feasible with mean free 5={E<=5*n}")
for d in (4,6,10,12):
    print(f"mean degree {d}, minimum feed/place {F(d,2)}, surplus per place at mean free 5 = {5-F(d,2)}")
# Subdivision preserves rank; deletion never increases it.
nodes=set(range(4));edges={edge(i,(i+1)%4) for i in nodes}
rank=cycle_rank(nodes,edges);edges.remove(edge(0,1));nodes.add(4);edges|={edge(0,4),edge(4,1)}
assert cycle_rank(nodes,edges)==rank==1
edges.remove(edge(0,4)); assert cycle_rank(nodes,edges)==0
print("Cycle-rank checks: subdivision leaves rank=1; edge deletion reduces it to 0.")
# Local allocation feasibility, flexible shared portions of a quantum:
# every induced set must be able to fund its internal edges.
from itertools import combinations
def violations(stock,edges):
    keys=list(stock); bad=[]
    for n in range(1,len(keys)+1):
        for u in combinations(keys,n):
            U=set(u); need=sum(e<=U for e in edges)
            have=sum(stock[i] for i in U)
            if have<need: bad.append((u,have,need))
    return bad
edges={edge("A","B"),edge("B","C")}
stock={"A":F(1,5),"B":F(1,5),"C":F(3)}
bad=violations(stock,edges)
assert sum(stock.values())>=len(edges) and any(u==("A","B") for u,_,_ in bad)
print("\nLocal allocation failure despite global surplus:",bad)
# Two distinct connected degree-3 graphs accept equal stock and zero
# current everywhere. They differ by triangles; P1/P7a cannot select.
def triangles(nodes,edges):
    return sum(all(edge(a,b) in edges for a,b in combinations(tri,2)) for tri in combinations(nodes,3))
nodes=list(range(6)); stock={n:F(3,2) for n in nodes}
g1={edge(i,j) for i in range(3) for j in range(3,6)}
g2={edge(i,j) for g in (range(3),range(3,6)) for i,j in combinations(g,2)}|{edge(i,i+3) for i in range(3)}
for name,g in (("K3,3",g1),("triangular prism",g2)):
    assert len(g)==9 and components(nodes,g)==1 and not violations(stock,g)
    assert all(sum(n in e for e in g)==3 for n in nodes)
    print(f"{name}: degree 3, zero net P1 everywhere, min feed 9, triangles={triangles(nodes,g)}")
print("All desk checks passed.")
