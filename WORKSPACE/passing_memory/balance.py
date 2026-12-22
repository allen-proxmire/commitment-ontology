"""Deterministic disjoint whole transfers. Comparisons use only integers."""
from collections import defaultdict
from math import isqrt
from functools import lru_cache
O=(0,0,0)
actions=[(i,b) for i in range(3) for b in range(2)]+[None]
def step(x,d,s):
    y=list(x)
    y[d]+=s
    return tuple(y)
def canon(x):return tuple(sorted(map(abs,x),reverse=True))
@lru_cache(None)
def G(t,z):
    # Numerator of H_t(z)=sum from 0 through t of P^j(z,0), denominator 11^t.
    if sum(z)>t:return 0
    if t==0:return 1
    return (11**t*int(z==O)+5*G(t-1,z)+
            sum(G(t-1,canon(step(z,d,s))) for d in range(3) for s in (-1,1)))
def edge(x,d,b):
    return (x if x[d]%2==b else step(x,d,-1),d)
def weight(e):
    return 4*sum(map(abs,e[0]))
def run(T=96,K=64):
    holes=set()
    debt=defaultdict(int) # 11 times (actual cumulative cargo minus target)
    logbook=[]
    moves=0
    for t in range(1,T+1):
        fresh=O not in holes
        logbook.append('1' if fresh else '0')
        holes.add(O)
        assert len(holes)==logbook.count('1')
        diff={}
        for x in holes:
            for d,b in actions[:6]:
                e=edge(x,d,b)
                i=e[0]
                j=step(i,d,1)
                # Positive means a unit moves from i to j.
                m=int(j in holes)-int(i in holes)
                if m:diff[e]=m
        # common denominator for comparing V plus weighted squared debt
        den=11**t
        scale=max(weight(e) for e in diff)
        lam=1+isqrt(t-1)
        # Gain relative to leaving this mismatched edge idle, with
        # potential and squared residual costs in a common integer scale.
        offers=[]
        for e,s in diff.items():
            i,d=e
            j=step(i,d,1)
            old,new=(j,i) if s>0 else (i,j)
            dv=G(t,canon(old))-G(t,canon(new))
            dq=(debt[e]+10*s)**2-(debt[e]-s)**2
            gain=(dv*121*lam<<scale)-((K*den*dq)<<(scale-weight(e)))
            if gain>0:offers.append((gain,e,old,new))
            debt[e]-=s
        used=set()
        saved=0
        for gain,e,old,new in sorted(offers,key=lambda q:(-q[0],q[1])):
            if old in used or new in used:continue
            used.update([old,new])
            holes.remove(old)
            assert new not in holes
            holes.add(new)
            debt[e]+=11*diff[e]
            saved+=gain
            moves+=1
        assert 11*saved>=sum(o[0] for o in offers)
        assert len(holes)==logbook.count('1')
        if t in (8,16,32,64,T):
            print('round,productive,renewals,truncated Green,maximum absolute edge error',
                  t,len(holes),2*len(holes),round(G(t,O)/den,7),round(max(map(abs,debt.values()))/11,7))
    print('productive rounds',''.join(logbook))
    print('whole shipments',moves)
if __name__=="__main__":
    for k in (64,1024):
        print("debt coefficient",k)
        run(K=k)
    # Cross-check the time-truncated kernel by explicitly counting
    # all the walk paths, independently of symmetry reduction.
    walk={O:1}
    H=defaultdict(int)
    for t in range(10):
        for x in walk:
            H[x]=11*H[x]+walk[x]
            assert G(t,canon(x))==H[x]
        assert sum(walk.values())==11**t
        nxt=defaultdict(int)
        for x,val in walk.items():
            nxt[x]+=5*val
            for i in range(3):
                for s in (-1,1):nxt[step(x,i,s)]+=val
        walk=nxt
    print('direct kernel checks passed through time 9')
