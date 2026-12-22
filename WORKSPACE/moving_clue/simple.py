"""One signed integer per undirected link. No Green tables, clock or weights."""
from collections import defaultdict
def run(d=3,T=512,cap=None,sinks=None,reverse=False,formula_check=False):
    sink=set(sinks or [(0,)*d])
    L=4*d-1
    holes=set()
    debts=defaultdict(int)
    paid={x:0 for x in sink}
    high=moves=clips=0
    for t in range(1,T+1):
        for x in sink:
            if x not in holes:
                paid[x]+=1
                holes.add(x)
        assert len(holes)==sum(paid.values())
        offers=[]
        before=chosen=0
        for x in holes:
            for j in range(d):
                for s in (-1,1):
                    y=x[:j]+(x[j]-s,)+x[j+1:]
                    if y in holes:continue
                    e=(y if s>0 else x,j)
                    # x needs a unit. s=+1 if a shipment would be positive.
                    u=debts[e]*s
                    if formula_check:before+=u**15
                    debts[e]+=s
                    if u+1>=L:offers.append((u,e,x,y,s))
        used=set()
        # Apply the highest scores first, independent of set iteration order.
        order=sorted(offers,key=lambda a:(a[0],a[1]),reverse=True) if reverse else sorted(offers,key=lambda a:(-a[0],a[1]))
        for u,e,x,y,s in order:
            if x in used or y in used:continue
            used.update((x,y))
            holes.remove(x)
            assert y not in holes
            holes.add(y)
            moves+=1
            debts[e]-=L*s
            if formula_check:chosen+=u**15
        if formula_check:assert before-L*chosen<=2*d*len(holes)*(L-2)**15
        for u,e,x,y,s in offers:
            if cap!=None and abs(debts[e])>cap:
                clips+=1
                debts[e]=cap*s
            high=max(high,abs(debts[e]))
        if t in [32,96,256,512,T]:
            high=max(high,max(map(abs,debts.values()),default=0))
            print('d, sinks, reverse, cap, time, productive, peak |debt|, clips, hops',
                  d,len(sink),reverse,cap,t,[paid[x] for x in sorted(sink)],high,clips,moves)
    return paid,holes,debts
if __name__=='__main__':
    for d in [1,2,3]:run(d,formula_check=True)
    for c in [10,15,31]:run(3,cap=c)
    run(3,reverse=True)
    for n in [1,2,4]:run(3,256,sinks=[(0,0,0),(n,0,0)],formula_check=True)
