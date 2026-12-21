"""A new, local retirement rule. Contraction means sending a retiring site's
balance and contacts to one of its existing neighbors. Integer hundredths."""
from itertools import combinations
import random
from contact import components,graph

def fuse(g,p,i,j,fee=1,half=50):
    # i retires into j. Unique neighbors lose no route. Duplicate ties merge.
    assert j in g[i] and len(g[i])+len(g[j])>2
    keep=(g[i]|g[j])-{i,j}
    before=p[i]+p[j]
    for k in g[i]-{j}:
        g[k].remove(i)
        g[k].add(j)
    g[j]=keep
    del g[i]
    p[j]+=p.pop(i)-fee
    assert p[j]>=half*len(keep) and p[j]+fee==before

def exhaustive():
    pairs=list(combinations(range(6),2))
    tests=0
    for mask in range(1<<len(pairs)):
        edges=[e for k,e in enumerate(pairs) if (mask>>k)&1]
        g=graph(range(6),edges)
        c=len(components(g))
        for i,j in edges:
            if len(g[i])+len(g[j])==2:
                continue
            p={k:50*len(v) for k,v in g.items()}
            h={k:v.copy() for k,v in g.items()}
            fuse(h,p,i,j)
            assert len(components(h))==c
            assert all(p[k]>=50*len(v) for k,v in h.items())
            assert sum(p.values())+1==100*len(edges)
            tests+=1
    print('six-site contraction checks, one orientation per eligible edge',tests)

def contract(g,p,rng,cap=None,fee=1):
    # A bounded comparison with an imposed total-stock ceiling per continuing place.
    # Total records are audited externally. No archive is read by the transition.
    initial=sum(p.values())
    R=0
    parcels=[]
    while g:
        allowed=[(i,j) for i in g for j in g[i]
                 if len(g[i])+len(g[j])==2 or cap is None or p[i]+p[j]-fee<=cap]
        if not allowed:
            break
        i,j=rng.choice(allowed)
        if len(g[i])==len(g[j])==1:
            parcels.append(p.pop(i)+p.pop(j)-fee)
            del g[i],g[j]
        else:
            fuse(g,p,i,j,fee)
        R+=fee
        assert initial==R+sum(p.values())+sum(parcels)
    return sorted(parcels),R,len(g)

def test():
    # Two cycles connected by a bridge, or already cut apart.
    edges=[(k+i,k+(i+1)%4) for k in (0,4) for i in range(4)]
    for linked in [True,False]:
        for cap in [None,1000,2000,2500]:
            results=set()
            success=0
            for s in range(100):
                g=graph(range(8),edges+([(3,4)] if linked else []))
                packets,r,left=contract(g,{k:500 for k in g},random.Random(s),cap)
                results.add((tuple(packets),r,left))
                success+=left==0
            print('linked, ceiling, fully retired of 100, (parcels, record, remaining places)',
                  linked,cap,success,sorted(results))
            if cap is None:
                assert results==({((3993,),7,0)} if linked else {((1997,1997),6,0)})
if __name__=='__main__':
    exhaustive()
    test()
