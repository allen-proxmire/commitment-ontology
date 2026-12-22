"""Circulating stock, permanent maintenance and an independent cargo ledger."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import floor
rng=Random(581)
L=5
n=L**3
edges=[]
for v in product(range(L),repeat=3):
    i=sum(a*L**b for b,a in enumerate(v))
    for axis in range(3):
        if v[axis]+1<L: edges.append((i,i+L**axis))
m=len(edges)
assert n==125 and m==300
# A reusable unit shuttles on every link, including inactive ones.
# The separate whole cargo mixed by local matching is never the shuttle.
active=[1]*n
reusable=[(i,j) for i,j in edges]
paid=hops=0
for t in range(1,1001):
    c=n//2
    if active[c]:
        paid+=2
        active[c]=0
    reusable=[(j,i) for i,j in reusable]
    votes=[(2,None)]*n
    for e,(i,j) in enumerate(edges):
        key=(rng.random(),e)
        votes[i]=min(key,votes[i])
        votes[j]=min(key,votes[j])
    for e,(i,j) in enumerate(edges):
        if votes[i][1]==votes[j][1]==e:
            hops+=int(active[i]!=active[j])
            active[i],active[j]=active[j],active[i]
    assert 2*sum(active)+paid+n+2*len(reusable)==3*n+2*m
    if t in [1,100,1000]:
        print('round, reusable units, shuttle crossings, cargo hops, renewals, cargo left',
              t,m,t*m,hops,paid,sum(active))
# All-link maintenance upper bounds for a closed box or the full lattice.
# S=1.5 freely spendable, separate non-spendable feed. Using even the
# half-unit floor in the upper bound makes it deliberately conservative.
for cost in (Q(1,1024),Q(1,64),Q(1,8)):
    S=Q(3,2)
    print('per link per round, closed cube cap, infinite cube cap, per cargo hop renewal cap',
          str(cost),floor(n*S/(m*cost)),floor(S/(3*cost)),int(2*S*(1+2/cost)**3))
