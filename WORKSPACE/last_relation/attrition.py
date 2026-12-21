"""Initiate a handoff only when a selected relation cannot renew.
Units here are 1/200, so each end normally pays 1 and feed per end is 100."""
import random
from statistics import median
from handoff import fuse,graph
from cycle import episode

def torus(n):
    def key(i,j,k):
        return ((i%n)*n+j%n)*n+k%n
    return [(key(i,j,k),key(i+a,j+b,k+c)) for i in range(n) for j in range(n)
            for k in range(n) for a,b,c in [(1,0,0),(0,1,0),(0,0,1)]]

def trace(n,seed,share=False):
    rng=random.Random(seed)
    edges=torus(n)
    g=graph(range(n**3),edges)
    p=dict.fromkeys(g,1000)
    peak=1000
    R=0
    while edges:
        i,j=rng.choice(edges)
        a,b=p[i]-100*len(g[i]),p[j]-100*len(g[j])
        assert min(a,b)>=0
        if a and b:
            p[i]-=1
            p[j]-=1
        elif share and a+b>=2:
            p[i if a else j]-=2
        else:
            if len(g[i])==len(g[j])==1:
                assert len(g)==2
                payload=p[i]+p[j]-2
                assert payload+R+2==1000*n**3
                if share: assert payload in (198,199)
                return payload,peak
            # If only one is out of spare stock, that one retires.
            if a>b or (a==b and rng.randrange(2)):
                i,j=j,i
            fuse(g,p,i,j,fee=2,half=100)
            peak=max(peak,p[j])
            edges=[(k,l) for k in sorted(g) for l in sorted(g[k]) if k<l]
            assert all(p[k]>=100*len(g[k]) for k in g)
        R+=2
        if not a or not b:
            assert sum(p.values())+R==1000*n**3
    raise AssertionError('unexpected empty network')

if __name__=='__main__':
    print('side share successes/12 min median max payload largest site amount')
    for n in [4,6,8]:
        for share in [False,True]:
            results=[trace(n,s,share) for s in range(12)]
            budgets=[q for q,_ in results]
            assert all(q%2==0 for q in budgets)
            seeds=[episode(q//2) for q in budgets]
            print(n,share,sum(seed is not None for seed in seeds),
                  *[v/200 for v in (min(budgets),median(budgets),max(budgets),max(s for _,s in results))])
            print('   terminal amounts',*[v/200 for v in budgets])
