"""Two-stage routing with four bounded counters on a physical edge."""
from itertools import product
from collections import defaultdict,Counter

def pack(a,b,c,d):
    assert all(0<=v<16 for v in (a,b,c,d))
    return a+16*b+256*c+4096*d
def read(w,field):return (w>>(4*field))&15
def write(w,field,v):
    assert 0<=v<=15
    return w+((v-read(w,field))<<(4*field))

def route(T=512,homes=((0,0,0),)):
    holes=set()
    states=defaultdict(int)
    # Outside observers only. Neither opportunities nor actuals influence decisions.
    opportunities=Counter()
    actuals=Counter()
    counts=Counter()
    top=0
    moves=0
    for t in range(1,T+1):
        for x in homes:
            if x not in holes: counts[x]+=1;holes.add(x)
        out=defaultdict(list)
        for x in holes:
            for i in range(3):
                for s in [-1,1]:
                    y=x[:i]+(x[i]+s,)+x[i+1:]
                    if y in holes:continue
                    # Higher-stock y makes an offer to x.
                    idx=0 if y<x else 2
                    link=(min(x,y),i)
                    out[y].append((link,idx,x,y))
                    opportunities[link,idx]+=1
        def choose(active,offset):
            nonlocal top
            best=None
            for edge in active:
                link,idx,x,y=edge
                j=idx+offset
                v=read(states[link],j)
                if best is None or (v,edge)>best:best=(v,edge)
            chosen=best[1] if best[0]>=5 else None
            # Compare first, then update. A temporary 16 is never stored.
            for edge in active:
                link,idx,x,y=edge
                j=idx+offset
                v=read(states[link],j)+1-6*(edge==chosen)
                top=max(top,v)
                states[link]=write(states[link],j,v)
            return chosen
        offers=defaultdict(list)
        for group in out.values():
            pick=choose(group,0)
            if pick:offers[pick[2]].append(pick)
        for group in offers.values():
            pick=choose(group,1)
            if pick:
                link,idx,x,y=pick
                assert x in holes and y not in holes
                holes.remove(x);holes.add(y)
                actuals[link,idx]+=1
                moves+=1
        assert sum(counts.values())==len(holes)
        if t in [32,96,256,T]:
            worst=0
            for (link,idx),q in opportunities.items():
                w=states[link]
                left=q-36*actuals[link,idx]
                assert left==read(w,idx)+6*read(w,idx+1) and 0<=left<=105
                worst=max(worst,left)
            print('round, productive by site, hops, largest field, worst error /36',t,
                  [counts[x] for x in homes],moves,top,worst)
    return counts

def exhaustive(d):
    # Check all reachable sorted counter states, all next active subsets.
    seen={(0,)*d}
    todo=list(seen)
    masks=[a for a in product([0,1],repeat=d) if any(a)]
    while todo:
        x=todo.pop()
        for bits in masks:
            z=[a+b for a,b in zip(x,bits)]
            j=bits.index(1)
            if z[j]>=d:z[j]-=d
            nxt=tuple(sorted(z,reverse=True))
            if nxt not in seen:
                assert all(sum(nxt[:k])<=k*(3*d-2-k) for k in range(1,d+1))
                seen.add(nxt);todo.append(nxt)
    print('ports, number of reachable sorted states, maximum',d,len(seen),max(seen)[0])

if __name__=='__main__':
    assert all(pack(*(read(w,i) for i in range(4)))==w for w in range(65536))
    print('tested 65536 encodings')
    for d in range(2,7):exhaustive(d)
    route()
    route(256,((0,0,0),(1,0,0)))
