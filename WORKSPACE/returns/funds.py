"""Discrete event model. Times in hundredths and amounts in ten-thousandths."""
from heapq import heappush,heappop
from dataclasses import dataclass,field
from collections import Counter
from random import Random

U=10000
PRICE=10200
READY=10540


@dataclass
class Result:
    why: str='finished'
    path: list=field(default_factory=list)
    counts: list=field(default_factory=lambda:[0,0])
    causes: Counter=field(default_factory=Counter)
    crossing: Counter=field(default_factory=Counter)
    free: tuple=()
    net: tuple=()
    record: int=0


def run(stock=(352,148),opening=0,limit=100,hold=False,work=40,
        gate=2*READY,deposit=100,boundary='closed',fee=0,jitter=0,seed=7,
        outgoing=True,signal='all',lag=2,completion=False,cross_only=False,
        lock=PRICE,skip=False,reserve=None):
    # In cents. The optional initial holdings come out of the same budget.
    x=[s*100-U*hold for s in stock]
    fixed=x.copy()
    held=[U*hold]*2
    locked=[0,0]
    net=[0,0]
    clear=[0,0]
    r=Result()
    q=[]
    rng=Random(seed)
    # Observer events ordered by time. Release, landing, launch.
    if opening is not None:
        heappush(q,(0,3,opening,'seed',0))
    moving=pending=clock=end=0
    live=True

    def spend(i,v):
        x[i]-=v
        r.record+=v
        if boundary=='costs':
            net[i]+=v
            x[i]+=v

    def audit():
        assert min(locked)>=0 and 0<=moving<=min(2,pending)
        assert sum(x)+sum(locked)+sum(held)+pending*U+r.record==sum(stock)*100+sum(net)

    while q:
        t,kind,i,source,value=heappop(q)
        if live and r.path and t>end:
            r.why='gap'
            live=False
        if kind==3 and not live:
            continue
        for j in (0,1):
            spend(j,t-clock)
        clock=t
        if min(x)<0:
            r.why='unpaid'
            live=False
        if kind==0:
            # Only releases from actual work can cause a request.
            before=x[i]
            locked[i]-=value
            x[i]+=value
            replaced=False
            if source=='in':
                pending-=1
                if held[i]:
                    replaced=True
                    x[i]+=U
                    spend(i,100)
                held[i]=U
            if live and (value or replaced or completion):
                tag='old' if replaced else source
                crossed=before<READY<=x[i]
                if (signal=='all' or signal==tag) and (crossed or not cross_only):
                    spend(i,fee)
                    heappush(q,(t+lag,3,i,tag,int(crossed)))
        elif kind==1:
            moving-=1
            spend(i,100)
            amount=deposit if reserve is None else (0 if held[i] else max(0,x[i]-reserve))
            locked[i]+=amount
            x[i]-=amount
            clear[i]=max(t,clear[i])+40
            heappush(q,(clear[i],0,i,'in',amount))
        elif live:
            if r.path and t>end:
                r.why='gap'
                live=False
            elif x[i]<READY and skip:
                pass
            elif x[i]<READY:
                r.why='funds'
                live=False
            elif moving>=2:
                r.why='slots'
                live=False
            else:
                x[i]-=U
                spend(i,PRICE-U)
                pending+=1
                moving+=1
                r.counts[i]+=1
                r.causes[source]+=1
                r.crossing[source]+=value
                land=t+100+(rng.randint(-jitter,jitter) if jitter else 0)
                heappush(q,(land,1,1-i,'land',0))
                end=max(end,land)
                r.path.append((t,i,land))
                # If a full next price can be ring-fenced with reserve
                # to spare, process it locally. No timestamps consulted.
                if outgoing and x[i]>=gate:
                    amount=lock if reserve is None else max(0,x[i]-reserve)
                    x[i]-=amount
                    locked[i]+=amount
                    heappush(q,(t+work,0,i,'out',amount))
                if boundary=='reset':
                    for j in (0,1):
                        delta=fixed[j]-locked[j]-x[j]
                        net[j]+=delta
                        x[j]+=delta
                if len(r.path)==limit:
                    live=False
        if min(x)<0:
            r.why='unpaid'
            live=False
        audit()
    if len(r.path)<limit and r.why=='finished':
        r.why='quiet'
    assert pending==sum(locked)==0
    r.free=tuple(x)
    r.net=tuple(net)
    # This local identity holds for every history, even stopped runs.
    for i in (0,1):
        sent=r.counts[i]
        recv=r.counts[1-i]
        if boundary=='costs':
            assert x[i]+held[i]==stock[i]*100+U*(recv-sent)
    return r


def brief(r):
    return len(r.path),r.why,r.counts,dict(r.causes),r.free,r.net,r.record


if __name__=='__main__':
    for kw in [dict(opening=None),dict(deposit=0,outgoing=False),
               dict(hold=True,deposit=0,outgoing=False,stock=(250,250)),
               dict(deposit=0),dict(outgoing=False),dict(signal='old'),
               dict(gate=READY),dict(),dict(fee=10),dict(stock=(250,250)),
               dict(boundary='costs',limit=20000),dict(boundary='reset',limit=20000)]:
        r=run(**kw)
        print(kw,brief(r),r.path[:6])
    for fee in [0,10,100]:
        for w in [40,70,80]:
            rows=[run(stock=(a,500-a),fee=fee,work=w) for a in range(501)]
            n=[len(r.path) if r.why!='unpaid' else -1 for r in rows]
            print('fee work best splits unpaid',fee,w,max(n),[a for a,v in enumerate(n)
                  if v==max(n)],n.count(-1))
    for g in [40,41,50,70,80,98]:
        for h in (0,1,5):
            a=[run(work=g,jitter=h,seed=k,fee=10) for k in range(200)]
            print('work jitter 18+ stops',g,h,sum(len(r.path)>=18 and r.why!='unpaid'
                  for r in a),sorted(Counter(r.why for r in a).items()))

    for opts in ({},{'cross_only':True},{'lock':0,'deposit':0,'completion':True},
                 {'deposit':1,'lock':1},{'lock':15000,'deposit':5000,'cross_only':True}):
        o=run(**opts)
        print('cross check',opts,brief(o),dict(o.crossing))
    assert run().path==run(lock=0,deposit=0,completion=True).path
    assert len(run(cross_only=True).path)==1

    for b in ('closed','costs'):
        for keep in (5000,10000,10540,10600):
            o=run(cross_only=True,reserve=keep,boundary=b,limit=1000)
            print('retain',b,keep,brief(o),dict(o.crossing))
            assert sum(o.crossing.values())==len(o.path)-1
