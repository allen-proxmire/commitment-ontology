"""Time in millionths, money in hundred-millionths. Only the observer sees both ends."""
from dataclasses import dataclass,field
from heapq import heappop,heappush
from random import Random
from collections import Counter

T=10**6
U=100*T
PRICE=102*T
CUTOFF=105400000


@dataclass
class End:
    rate: int
    pending: int=0
    last: int|None=None

    def ticks(self,local):
        return (local*T+self.rate//2)//self.rate

    def landing(self,clear,merge):
        if self.pending and merge:
            return None
        self.pending+=1
        return clear+self.ticks(T//50)

    def sent(self,t,g,window,echo):
        recent=self.last is not None and (t-self.last)*self.rate<=window*T
        self.last=t
        if echo and not recent:
            self.pending+=1
            return t+self.ticks(g)
        return None


@dataclass
class Outcome:
    path: list=field(default_factory=list)
    why: str='limit'
    cues: int=0
    merged: int=0
    waits: int=0
    cash: tuple=()
    net: tuple=()
    record: int=0


def run(a=352,limit=100,feed=False,fee=0,g=720000,window=T,echo=True,
        merge=True,seed=0,jitter=0,ppm=0,pattern='random',start=True,retry=False):
    # a in hundredths of five, fee in ten-thousandths. Supply is a
    # separate boundary condition. Never expose it or trip index to End.
    target=(a*T,(500-a)*T)
    cash=list(target)
    ends=[End(T+ppm),End(T-ppm)]
    held=[0,0]
    busy=[0,0]
    net=[0,0]
    rng=Random(seed)
    q=[]
    if start:
        ends[0].pending=1
        heappush(q,(0,2,0))
    now=flying=transit=0
    out=Outcome()
    live=start
    def restore():
        if feed:
            for j in range(2):
                net[j]+=target[j]-cash[j]
                cash[j]=target[j]
    def audit():
        assert sum(cash)+sum(held)+U*transit+out.record==5*U+sum(net)
        assert 0<=flying<=min(2,transit)
    while q:
        t,kind,i=heappop(q)
        if kind==2 and not live:
            continue
        dt=t-now
        assert dt>=0
        now=t
        cash[0]-=dt
        cash[1]-=dt
        out.record+=2*dt
        if min(cash)<0:
            out.why='unpaid'
            live=False
        e=ends[i]
        if kind==0:
            transit-=1
            if held[i]:
                cash[i]+=99*T
                out.record+=T
            held[i]=U
        elif kind==1:
            flying-=1
            cash[i]-=T
            out.record+=T
            busy[i]=max(busy[i],t)+400000
            heappush(q,(busy[i],0,i))
            if live:
                due=e.landing(busy[i],merge)
                if due is not None:
                    out.cues+=1
                    cash[i]-=fee*10000
                    out.record+=fee*10000
                    heappush(q,(due,2,i))
                else:
                    out.merged+=1
        elif live:
            e.pending-=1
            assert e.pending>=0
            # Stop on a failed request. This observer never retries,
            # changes a deadline or tells an endpoint to choose differently.
            if out.path and t>max(r[2] for r in out.path[-2:]):
                out.why='gap'
                live=False
            elif flying>=2:
                out.why='slots'
                live=False
            elif (target[i] if feed else cash[i])<CUTOFF:
                if retry and busy[i]>t:
                    # A local job is still processing. Pay once to arm
                    # its clearance, which must precede the new attempt.
                    e.pending+=1
                    heappush(q,(busy[i]+e.ticks(T//50),2,i))
                    out.waits+=1
                    cash[i]-=fee*10000
                    out.record+=fee*10000
                else:
                    out.why='threshold'
                    live=False
            else:
                restore()
                cash[i]-=PRICE
                out.record+=2*T
                flying+=1
                transit+=1
                if pattern=='random':
                    delta=rng.randint(-jitter,jitter) if jitter else 0
                elif pattern in ('spread','compress'):
                    delta=jitter*(-1)**len(out.path)*(1 if pattern=='compress' else -1)
                else:
                    raise ValueError(pattern)
                land=t+T+delta
                out.path.append((t,i,land))
                heappush(q,(land,1,1-i))
                due=e.sent(t,g,window,echo)
                if due is not None:
                    heappush(q,(due,2,i))
                if len(out.path)==limit:
                    live=False
        if min(cash)<0:
            out.why='unpaid'
            live=False
        audit()
    if len(out.path)<limit and out.why=='limit':
        out.why='quiet'
    assert not transit
    restore()
    audit()
    out.cash=tuple(cash)
    out.net=tuple(net)
    n=len(out.path)
    assert out.record==3*T*n+T*(n-sum(held)//U)+2*now+fee*10000*(out.cues+out.waits)
    if feed:
        assert sum(net)==out.record+sum(held)
    return out


def brief(o):
    return (len(o.path),o.why,o.cues,o.merged,tuple(x/U for x in o.cash),
            tuple(x/U for x in o.net),o.record/U)


if __name__=='__main__':
    print('trips stop cues merged free net_input record')
    for control in ({'start':False},{'echo':False},{'window':0},{'merge':False},
                    {'a':250},{},{'g':420000},{'g':1000000}):
        o=run(**control)
        print(control,brief(o),[(t/T,i) for t,i,_ in o.path[:6]])
    ref=run()
    assert len(ref.path)==18 and ref.cash==(3520000,199520000)
    assert [t for t,i,l in ref.path]==[1420000*(k//2)+720000*(k%2) for k in range(18)]
    for fee in (0,1,10,50,100):
        trials=[run(a=a,fee=fee) for a in range(501)]
        good=[len(o.path) if o.why!='unpaid' else -1 for o in trials]
        print('fee',fee,'best',max(good),'splits',[a for a,k in enumerate(good)
              if k==max(good)],'unpaid',good.count(-1),'352',brief(trials[352]))
        o=run(feed=True,fee=fee,limit=20000)
        assert o.path[:len(trials[352].path)]==trials[352].path
        print('restored',brief(o))
    for mode in (False,True):
        grid=[run(g=i*10000,limit=20,feed=mode) for i in range(1,111)]
        print('feed',mode,'g hundredths reaching 18',
              [i+1 for i,o in enumerate(grid) if len(o.path)>=18 and o.why!='unpaid'])
