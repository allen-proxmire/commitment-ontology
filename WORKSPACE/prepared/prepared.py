"""One opening and a funded standby dispatch. Time in .01, money in .0001."""
from pathlib import Path
import sys
from heapq import heappop, heappush
from collections import Counter
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_trip'))
from replies import Flight, FRESH, Snapshot, U, balance, peaks, proposals

def schedule(arrival=100, lead=0, response=2, lag=2, mode='both',
             work=40, timer=None, jitter=0, seed=0, limit=24):
    # B's ready action fires after a cue that the opening trip supplies.
    # The clock control is an independent launch even with no incoming trip.
    # Remaining contact reports cannot fire the original standby twice.
    assert arrival is None or 0<=lead<arrival
    events=[]
    if arrival is not None:
        heappush(events,(0,0,arrival))
    fire=90 if mode=='clock' else None
    if arrival is not None and mode in ('both','fast'):
        fire=arrival-lead+response
    if fire is not None:
        heappush(events,(fire,1,0))
    # Subsequent flight durations sampled by departure order. Queue the
    # actual landings to handle out-of-order receipts without foresight.
    rng=Random(seed)
    path=[]
    busy=[0,0]
    while events and len(path)<limit:
        t,i,special=heappop(events)
        if i<2:
            land=t+(special or 100+rng.randint(-jitter,jitter))
            idx=len(path)
            path.append(Flight(i,t,land,0))
            heappush(events,(land,2,idx))
        else:
            f=path[special]
            j=1-f.side
            clear=max(busy[j],t)+(work if special==0 and arrival is not None else 40)
            busy[j]=clear
            path[special]=Flight(f.side,f.start,t,clear)
            if mode=='fast' and special==0:
                continue
            due=clear+lag
            if special==0 and timer is not None:
                due=t+timer
            heappush(events,(due,j,0))
    for land,i,idx in sorted(events):
        if i==2:
            f=path[idx]
            j=1-f.side
            busy[j]=max(land,busy[j])+40
            path[idx]=Flight(f.side,f.start,land,busy[j])
    assert all(f.clear>f.land for f in path)
    return path,fire


def funding(fire,rate,arrival,setup=0):
    # Reserve 1.02 at B from time zero, release on firing or on timeout.
    # B has no earlier sends. Pay actual elapsed time until firing.
    stop=fire if fire is not None else (120 if arrival is None else arrival)
    cost=setup+rate*stop
    assert 25000-cost-stop-100*int(arrival is not None and arrival<=stop)>=10200
    unit=U//10000
    return Snapshot((25000*unit,(25000-cost)*unit),(0,0),cost*unit),cost


def check(path,s=FRESH):
    # Charge B's known final standby expense up front. Before firing, the
    # reservation check independently covers its entire cash requirement.
    until=n=0
    for j,f in enumerate(path):
        if f.start>until:
            return n,'gap'
        if j>=2 and peaks(path[:j+1])[0]>2:
            return n,'slots'
        if balance(path[:j+1],s)[0]<0:
            return n,'funds'
        until=max(until,f.land)
        n+=1
    return n,'end'


def test(arrival=100,rate=1,setup=0,**kw):
    path,fire=schedule(arrival,**kw)
    s,cost=funding(fire,rate,arrival,setup)
    n,why=check(path,s)
    low,cash,rec=balance(path[:n],s)
    assert sum(cash)+rec+len({f.side for f in path[:n]})*10000==50000
    return n,why,cost,low,cash,rec


if __name__=='__main__':
    ref,_=schedule(response=0,lag=0)
    assert ref==proposals('double',limit=len(ref))
    assert test(response=0,lag=0,rate=0)[0]==18
    print('lead arrival rate launch_count stop standby_charge low_cash final_cash record')
    for lead in (0,1,2,3,10,31,60,61):
        for arrival in (90,100,110):
            print(lead,arrival,1,*test(arrival,lead=lead))
    print('rate_in_cents_per_time starts_reaching_18 min_n max_n (first flight .90..1.10)')
    for rate in (0,1,2,3,4,5,10):
        outcomes=[test(t,lead=31,rate=rate)[0] for t in range(90,111)]
        print(rate,outcomes.count(18),min(outcomes),max(outcomes))
    for arrival in (90,100,110):
        path,fire=schedule(arrival,lead=31)
        room=balance(path[:18],minima=True)[1]
        assert test(arrival,lead=31,rate=0,setup=room)[0]==18
        assert test(arrival,lead=31,rate=0,setup=room+1)[0]<18
        print('arrival, latest affordable total standby bill for 18',arrival,room)
    print('no opening, mode, first departure, readiness charge (first attempt only)')
    for mode in ('both','clock'):
        path,fire=schedule(None,mode=mode)
        s,cost=funding(fire,1,None)
        print(mode,fire,cost)
        assert bool(path)==(mode=='clock')
    for mode,response in [('clock',2),('both',0),('both',2)]:
        print('control',mode,response,Counter(test(t,mode=mode,response=response)[0]
                                               for t in range(90,111)))
    assert [l for l in range(81) if test(lead=l)[0]==18]==list(range(2,61))
    print('stress: 525 paired trials per lead. First flight .90..1.10, later .96..1.04')
    for lead in (2,4,10,20,31,42,52,58,60):
        results=[test(90+k%21,lead=lead,jitter=4,seed=177+k)[:2] for k in range(525)]
        print(lead,'at_least_18',sum(n>=18 for n,w in results),'min',min(n for n,w in results),
              'stops',sorted(Counter(w for n,w in results).items()))
    print('cue supplied at 70 percent of opening travel, rounded up to .01')
    trials=[]
    for t in range(90,111):
        seen=(7*t+9)//10
        trials.append(test(t,lead=t-seen)[0])
    print('nominal later flights',Counter(trials))
    print('identical prefix before withdrawal, t cash_A cash_B moving locked record')
    # Only compare the common past, before any decision to cancel at .80.
    # A & B are both still in flight at .80. Never assume a refund.
    for t in (70,71,80):
        fire=71
        cost=min(t,fire)
        x=25000-10200-t
        y=25000-t-cost-10200
        moving=10000*(1+int(t>=fire))
        locked=10200*int(t<fire)
        record=2*t+cost+200*(1+int(t>=fire))
        assert x+y+moving+locked+record==50000
        print(t,x,y,moving,locked,record)
