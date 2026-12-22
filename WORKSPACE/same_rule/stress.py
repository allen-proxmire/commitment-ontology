"""Worst allowed combinations and sampled histories. Units match relay.py."""
from relay import run,End,T,brief
from collections import Counter
from itertools import product


def margins(h,p):
    ends=[End(T-p),End(T+p)]
    lo=T-h
    hi=T+h
    gs=[e.ticks(720000) for e in ends]
    ds=[400000+e.ticks(20000) for e in ends]
    # Require coverage to own follow-up, then through the other's
    # first launch, clearance spacing, merging of the second cue,
    # absence of an older flight at next follow-up, and memory reset.
    a,b=min(gs),max(gs)
    c,d=min(ds),max(ds)
    return (lo-b,a+lo-hi-d,a+lo-hi-400000,
            lo+c+a-b-hi,2*(lo+c)-b-max(e.ticks(T) for e in ends))


def independent(o):
    # Audit all intervals independently of stop logic.
    p=o.path
    events=[]
    for t,i,l in p:
        events.extend([(t,1),(l,-1)])
    count=0
    prev=0
    for t,k in sorted(events):
        assert count or t==prev
        count+=k
        assert 0<=count<=2
        prev=t
    assert not count
    if len(p):
        assert o.record>=len(p)*3*T


if __name__=='__main__':
    for h,p in [(0,1000),(149000,1000),(150000,0),(150000,1000),(151000,0)]:
        print('jitter ppm bounds in microtimes',h,p,margins(h,p))
        for mode in ['compress','spread']:
            o=run(feed=True,fee=10,jitter=h,ppm=p,pattern=mode,limit=2000)
            independent(o)
            print(mode,len(o.path),o.why,o.path[:3])
            if min(margins(h,p))>=0:
                assert o.why=='limit'
    for h,p in [(149000,1000),(150000,0),(0,1000)]:
        for sign,mode,feed in product((-1,1),('compress','spread'),(False,True)):
            o=run(feed=feed,limit=200,fee=10,jitter=h,ppm=p*sign,pattern=mode)
            independent(o)
            assert o.why==('limit' if feed else 'threshold')
    assert run(feed=True,jitter=150000,ppm=1000,pattern='compress').why=='gap'
    for h in [5000,149000,150000,160000,200000]:
        for feed in (False,True):
            counts=Counter()
            for seed in range(60):
                o=run(feed=feed,limit=2000,fee=10,seed=seed,jitter=h,ppm=(-1)**seed*1000)
                independent(o)
                counts[len(o.path) if not feed else 'supplied',o.why]+=1
            print('jitter',h,'feed',feed,sorted(counts.items()))
    print('closed pair with local clearance retry, fee .001 per cue or retry')
    for h in [5000,50000,70000,100000,149000,150000]:
        for retry in (False,True):
            histories=[run(fee=10,seed=seed,jitter=h,ppm=(-1)**seed*1000,retry=retry)
                       for seed in range(300)]
            for o in histories:
                independent(o)
            print(h,retry,'18+',sum(len(o.path)>=18 and o.why!='unpaid' for o in histories),
                  'mean trips',round(sum(len(o.path) for o in histories)/300,3),
                  'total waits',sum(o.waits for o in histories),
                  sorted(Counter(o.why for o in histories).items()))
