"""Two triangles meeting at one junction. Fixed versus locally changing decisions."""
from itertools import combinations_with_replacement,combinations,product
from collections import defaultdict
from functools import lru_cache
from math import factorial
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve

arc=(0,1,2,3,4,5)
hub=(0,2,3,5)
starts=list(combinations_with_replacement(arc,3))
states=list(product(starts,repeat=2))
idx={s:i for i,s in enumerate(states)}
full=[(p,tuple(i for i in arc if i not in p)) for p in combinations(arc,3)]
target=[((0,2,4),(1,3,5)),((1,3,5),(0,2,4))]
def aligned(state):
    p,m=state
    arrivals=[a for a in p if a in (2,5)]+[a for a in m if a in (0,3)]
    return (all(p.count(a)+m.count(a)==1 for a in hub) and
            len([a for a in p if a in (2,5)])==1 and len(arrivals)==2
            and arrivals[0]//3!=arrivals[1]//3)
@lru_cache(None)
def options(stream,sign,rule):
    moves=[]
    for a in stream:
        nxt=(a+sign)%6
        if a not in ((2,5) if sign==1 else (0,3)):
            moves.append([nxt]); continue
        other=(nxt+3)%6
        moves.append({'lock':[nxt],'separate':[other],'route':[nxt,other],
                      'wait':[a,nxt],'both':[a,nxt,other]}[rule])
    counts=defaultdict(int)
    for choice in product(*moves): counts[tuple(sorted(choice))]+=1
    return [(s,c/sum(counts.values())) for s,c in counts.items()]

def chain(rule):
    rr=[];cc=[];data=[]
    for i,s in enumerate(states):
        if rule=='compete':
            # Advance through the joined route. One token per incoming lane can
            # get through the junction each step; others wait on that lane.
            result=[]
            for seq,sign,gates in ((s[0],1,(2,5)),(s[1],-1,(0,3))):
                dest=[]
                for a in seq:
                    v=(a+sign)%6
                    dest.append(a if a in gates and v in dest else v)
                result.append(tuple(sorted(dest)))
            rr.append(i); cc.append(idx[tuple(result)]);data.append(1.)
            continue
        action='lock' if rule not in ('lock','separate','blind') and aligned(s) else rule
        if action=='blind': action='both'
        for (p,v),(m,w) in product(options(s[0],1,action),options(s[1],-1,action)):
            rr.append(i); cc.append(idx[p,m]); data.append(v*w)
    P=csr_matrix((data,(rr,cc)),shape=(len(states),)*2)
    assert np.allclose(P.sum(axis=1),1)
    return P

def audit(rule):
    P=chain(rule)
    tar=np.array([idx[s] for s in target])
    if rule not in ('separate','blind'): assert np.array_equal(P[tar,:][:,tar].toarray(),[[0,1],[1,0]])
    n,lab=connected_components(P,connection='strong')
    fr,to=P.nonzero()
    traps=set(range(n))-set(lab[fr[lab[fr]!=lab[to]]])
    start=np.zeros(len(states)); start[[idx[s] for s in full]]=1/len(full)
    dist=start.copy()
    samples=[]
    cost=np.array([6-len(set(p+m)) for p,m in states],float)
    for t in range(101):
        if t in (0,4,10,25,50,100):
            samples.append((t,round(float(dist[tar].sum()),7),round(float(dist@cost/6),7)))
        dist=dist@P
    print(rule,'closed classes',len(traps),'time, in alternating pair, mean fraction empty',samples)
    if rule in ('separate','blind'): return
    # Hitting probabilities from every initial state, including competing closed classes.
    outside=np.flatnonzero(~np.isin(lab,list(traps)))
    prob=np.zeros(len(states));prob[tar]=1
    assert lab[tar[0]] in traps and np.sum(lab==lab[tar[0]])==2
    A=csr_matrix((np.ones(len(outside)),(np.arange(len(outside)),np.arange(len(outside)))),shape=(len(outside),len(outside)))-P[outside,:][:,outside]
    if len(outside): prob[outside]=spsolve(A,P[outside,:]@prob)
    print('eventual success from 20 starts',round(start@prob,8),'mean over all 3136 states',round(prob.mean(),8))
    if len(traps)==1:
        steps=spsolve(A,np.ones(len(outside)))
        missing=spsolve(A,cost[outside])
        print('mean steps to target, mean cumulative empty link intervals',round(start[outside]@steps,7),
              round(start[outside]@missing,7))
    # Check if any initially imperfect start can reach the target without any uncovered step.
    f=[idx[s] for s in full]; r=P[f,:][:,f].toarray()
    pr=np.array([float(s in target) for s in full])
    for _ in range(2000):
        nxt=r@pr
        if max(abs(nxt-pr))<1.e-14: break
        pr=nxt
    reachable=set(np.flatnonzero([s in target for s in full]))
    while True:
        earlier=reachable|set(np.flatnonzero((r[:,list(reachable)]>0).any(axis=1)))
        if earlier==reachable: break
        reachable=earlier
    print('starts with any gapless path',len(reachable))
    print('arrive without a gap, including perfect starts',round(pr.mean(),8))

def main():
    print('labeled edges, orientation initializations',len(arc),len(full))
    for rule in ('separate','lock','compete','blind','route','wait','both'): audit(rule)
    print('with independent exponential crossings after lock, six present, all covered fraction',
          factorial(6)/6**6)
if __name__=='__main__': main()
