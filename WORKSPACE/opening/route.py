"""Capacity, the price of a second lane, and continuous local debits."""
from phase import plan,Flight,T,ticks,word,coverage,peaks
from exchange import search,trace

def ledger(path,elapsed=True,rate=1,lane=0,split=250):
    # Cash in 1/T cents. Pay for the lane locally at the first launch.
    # Service ends at the last landing or clearance. Always pay to clearance.
    cash=[(split-lane)*T,(500-split-lane)*T]
    fees=2*lane*T
    clock=pending=0
    held=[0,0]
    events=[]
    for p in path:
        events.extend([(p.start,2,p.side),(p.land,1,1-p.side),(p.clear,0,1-p.side)])
    minimum=min(cash)
    for t,k,i in sorted(events):
        cost=(t-clock)*rate if elapsed else 0
        clock=t
        cash=[x-cost for x in cash]
        fees+=2*cost
        minimum=min(minimum,min(cash))
        if k==0:
            pending-=100
            if held[i]:
                cash[i]+=99*T
                fees+=T
            held[i]=100
        else:
            price=(k+int(not elapsed))*T
            fees+=price
            cash[i]-=price
            if k==2:
                pending+=100
                cash[i]-=100*T
        minimum=min(minimum,min(cash))
        assert sum(cash)+fees+(pending+sum(held))*T==500*T
    assert pending==0
    # Negative minima are infeasible proposals. Never count them as service.
    return minimum,fees/T/100,tuple(x/T/100 for x in cash)

def series(spacing,h=.40):
    # Common direction sequence. Freeze just the spacing, giving any
    # needed start instructions in advance.
    seq=word(plan(limit=20))
    return [Flight('AB'.index(c),j*ticks(spacing),j*ticks(spacing)+T,
                   j*ticks(spacing)+T+ticks(h)) for j,c in enumerate(seq)]

def run(path,credit=False,**kwargs):
    n,_=coverage(path,credit)
    best=None
    for k in range(1,n+1):
        pp=path[:k]
        low,bill,cash=ledger(pp,**kwargs)
        if low<0:continue
        end=max(x.clear if credit else x.land for x in pp)
        best=(k,end/T,pp[-1].clear/T,bill,cash,round(low/T/100,7),peaks(pp))
    assert best and best[0]<len(path)
    return best

def fits(path,margin,total,directional):
    # Times here have fixed unit flight. Require overlap at every change.
    for j,p in enumerate(path):
        if j and path[j-1].land-p.start<margin:return j
        a,b=peaks(path[:j+1])
        if a>total or b>directional:return j
    return len(path)

if __name__=='__main__':
    print('capacity exact unit flight with per-trip prices')
    n,_,w,_=search(2)
    assert n==17
    tight=series(1.)[:17]
    assert len(list(trace(word(tight))))==17
    assert fits(tight,0,1,1)==17
    strict=plan()
    assert fits(strict, ticks(.02),2,2)==17
    # One per direction with positive margin forces strict alternation.
    for seq in ('AB'*10,'BA'*10):
        assert len(list(trace(seq)))==4
    assert fits(strict[:4],ticks(.02),2,1)==4
    for name,p in [('touch',tight),('coincidence',plan(.40)),
                   ('stagger',strict),('early_repeat',plan(.70,.96))]:
        print(name,word(p),peaks(p),'min_overlap',min(a.land-b.start for a,b in zip(p,p[1:]))/T)
    print('policy credit elapsed extra_per_end rate n service final_clear record settled_cash min_cash max_occupancy')
    for name,p in [('observed',plan(limit=20)),('touch',series(1)),
                   ('wide',series(1.4)),('near',series(.98))]:
        for credit in (False,True):
            for elapsed in (False,True):
                print(name,credit,elapsed,0,1,*run(p,credit,elapsed=elapsed))
    for c in (0,1,2,3,4,5,10,20):
        for elapsed in (False,True):
            print('lane',False,elapsed,c,1,*run(plan(limit=20),lane=c,elapsed=elapsed))
    for rate in (0,1,2,3):
        print('rate',False,True,0,rate,*run(plan(limit=20),rate=rate))
    for credit in (False,True):
        results=[]
        for j in range(70,141):
            result=run(series(j/100),credit)
            results.append((result[1],j,result))
        print('best within fixed spacing grid',credit,max(results))
    for offset in (.4,.5,.6,.7,.8,.9):
        print('phase',offset,*run(plan(offset,limit=20)))
    for k in [16,17,18,19,20]:
        m,r,c=ledger(plan(limit=20)[:k])
        print('local rule proposal',k,'min_cash',round(m/T/100,6),'settled_record',r,'settled_cash',c)
    # Both places now apply the SAME stop after nine sends. No use of
    # who started first for this continuous-charge case.
    assert coverage(plan(limit=9))[0]==18
    from random import Random
    rng=Random(743)
    for d in [.56,.70,.85]:
        slack=500*T
        duration=[]
        for sign in [-1,1]:
            for j in range(502):
                err=(lambda:2*j-1) if j<2 else (lambda:rng.uniform(-1,1))
                pp=plan(sign*d,limit=9,errors=err)
                assert len(pp)==coverage(pp)[0]==18 and peaks(pp)==(2,2)
                low,record,cash=ledger(pp)
                assert low>=0
                slack=min(low,slack)
                duration.append(pp[-1].land/T)
        print('nine each',d,'samples',len(duration),'min_cash',slack/T/100,'finish',min(duration),max(duration))
    # Maximize the last separation. The first two timer draws speed up
    # the earlier repeat and slow down the later one. Thereafter send
    # each lineage at opposite ends of both duration ranges.
    for d in [.70,.84,.85]:
        draws=iter([1,0,0,-1,0,0]+[-1,-1,1,1]*10)
        pp=plan(d,limit=9,errors=lambda:next(draws))
        print('opposed extremes',d,coverage(pp)[0],'last overlap',(pp[-2].land-pp[-1].start)/T)
    # Longest continuous service at a minimum required overlap per
    # consecutive pair, with fixed unit flights, h=.4 and prepaid fees.
    print('overlap grid margin spacing delay_in_dispatches n peak word')
    for m in [0,1,20,29,30,31,40,50,51,60]:
        spacing=100-m
        k=(140+spacing-1)//spacing
        n,_,w,_=search(k)
        p=[Flight('AB'.index(s),j*spacing*1000,j*spacing*1000+T,
                  j*spacing*1000+140000) for j,s in enumerate(w)]
        assert fits(p,m*1000,100,100)==n
        print('overlap',m/100,spacing/100,k,n,peaks(p),w)
