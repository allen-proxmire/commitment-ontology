"""Anonymous relationship memory. Six places of degree three with identical amounts."""
from math import log,ceil
from collections import Counter,defaultdict
from itertools import combinations,permutations
import numpy as np

V=range(6)
edges=list(combinations(V,2))
def edge(i,j):return tuple(sorted((i,j)))
def canonical(G):
    return min(tuple(sorted(edge(p[i],p[j]) for i,j in G)) for p in permutations(V))
def adj(G):
    A=np.zeros((6,6),dtype=int)
    for a,b in G:A[a,b]=A[b,a]=1
    return A
def kind(G):
    A=adj(G);C=A@A@A
    assert np.all(np.linalg.matrix_power(np.eye(6)+A,5)>0)
    assert set(C.diagonal()) in ({0},{2})
    return int(C.trace()//6)
def attempts(G):
    for e,f in combinations(sorted(G),2):
        a,b=e;c,d=f
        if len(set(e+f))<4:continue
        for g,h in ((edge(a,c),edge(b,d)),(edge(a,d),edge(b,c))):
            if g in G or h in G:
                yield G
            else:yield G.difference([e,f]).union([g,h])
def main():
    states=[]
    for cand in combinations(edges,9):
        if all(v==3 for v in Counter(i for p in cand for i in p).values()) and len(set(sum(cand,())))==6:
            states.append(frozenset(cand))
    idx={s:i for i,s in enumerate(states)}
    cls=[kind(s) for s in states]
    print('labeled states',len(states),'counts by triangles',Counter(cls))
    forms=defaultdict(set)
    for s,t in zip(states,cls):forms[t].add(canonical(s))
    print('unlabeled representatives',dict(forms))
    assert len(forms)==2 and all(len(s)==1 for s in forms.values())
    P=np.zeros((len(states),len(states)),int)
    stats=defaultdict(set)
    for i,s in enumerate(states):
        for g in attempts(s):P[i,idx[g]]+=1
        stats[cls[i]].add(tuple(int(sum(P[i,j] for j in range(len(states)) if cls[j]==c)) for c in (0,2)))
    assert np.all(P.sum(axis=1)==36) and np.all(P==P.T)
    assert all(len(s)==1 for s in stats.values())
    T=np.array([next(iter(stats[c])) for c in (0,2)])
    print('attempt counts by original and final triangle classes',T)
    for c in (0,2):
        i=cls.index(c)
        other=[g for g in attempts(states[i]) if kind(g)!=c]
        print('start',c,'changed graph',36-P[i,i],'changed class',len(other))
        if other:
            g=other[0]
            print('example remove, add',sorted(states[i]-g),sorted(g-states[i]))
            assert states[i] in attempts(g)
    print('unobserved attempts, surviving difference, success guessing initial class for equal priors')
    for t in (0,1,2,4,8,16):
        W=np.linalg.matrix_power(T/36,t)
        delta=abs(W[0,0]-W[1,0])
        print(t,delta,(1+delta)/2)
    for t in (1,2,3,4):
        W=np.linalg.matrix_power(T.astype(np.int64),t)
        print('attempt schedules',t,W.tolist())
        assert np.all(W.sum(axis=1)==36**t)
    p=2/27
    n=ceil(log(.05)/log(1-p))
    print('ideal independent three-hop return probes, worst miss at most 5 percent, probes, total hops, miss probability',n,3*n,(1-p)**n)
if __name__=='__main__':main()
