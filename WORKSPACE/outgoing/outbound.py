"""One progress cue for the second send. All times in .01, money in .0001."""
from pathlib import Path
import sys
from heapq import heappop, heappush
from collections import Counter
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'prepared'))
from prepared import Flight, balance, funding, check, peaks
from stages import local


def plan(rule='progress', fraction=35, travel=100, work=40, fire=71,
         charge=50, jitter=0, seed=0, lag=2, step=2, arrival=100):
    # One incoming seed and its prepared response. In the progress
    # test only B's own first trip causes a second send from B.
    # Travel to the marker is rounded up. Report uses the same speed.
    rng=Random(seed)
    leg=(fraction*travel+99)//100
    assert rule in ('progress','timer','landing','completion','meet','none')
    q=[(0,0),(fire,1)]
    path=[]
    busy=[0,0]
    while len(path)<22 and q:
        t,i=heappop(q)
        if i>=2:
            f=path[i-2]
            j=1-f.side
            done=max(t,busy[j])+(work if i==2 else 40)
            path[i-2]=Flight(f.side,f.start,t,done)
            busy[j]=done
            if i==2 and rule=='meet':
                # An actual marked landing at B generates the bid.
                heappush(q,(t+step,j))
            if i==2 and rule=='completion':
                heappush(q,(done+lag,j))
            if i==3 and rule=='landing':
                heappush(q,(t+step,1))
            if i>2:
                heappush(q,(done+lag,j))
            continue
        duration=(arrival if not path else travel if len(path)==1
                  else 100+rng.randint(-jitter,jitter))
        if len(path)==1 and rule=='progress':
            # The environment computes marker arrival and return.
            # B reacts only to the returned notice.
            heappush(q,(t+leg+leg+step,i))
        if len(path)==1 and rule=='timer':
            heappush(q,(t+71,i))
        heappush(q,(t+duration,len(path)+2))
        path.append(Flight(i,t,t+duration,0))
    for t,i in sorted(q):
        if i>=2:
            f=path[i-2]
            j=1-f.side
            busy[j]=max(t,busy[j])+40
            path[i-2]=Flight(f.side,f.start,t,busy[j])
    # All proposals now have fixed times. The schedule itself may fail.
    setup=charge if rule=='progress' else 0
    account,cost=funding(fire,1,arrival,setup)
    return path,account,leg


def run(**kwargs):
    p,s,leg=plan(**kwargs)
    n,why=check(p,s)
    low,cash,record=balance(p[:n],s)
    assert sum(cash)+record+min(n,2)*10000==50000
    return n,why,low,cash,record


if __name__=='__main__':
    # Recover the two earlier schedules with zero timer fee.
    for mode,old in [('timer','sender'),('completion','both')]:
        p,s,_=plan(mode)
        ref,_,_,_=local(old)
        assert p[:18]==ref and check(p,s)[0]==18
    print('rule marker third_departure length stop low_cash settlement record')
    for mode in ('none','landing','timer','completion','progress'):
        for f in ([10,19,20,25,30,34,35,36,40,49,50] if mode=='progress' else [0]):
            p,s,leg=plan(mode,fraction=f)
            print(mode,f,p[2].start if len(p)>2 else '-',*run(rule=mode,fraction=f))
    accepted=[f for f in range(1,101) if run(fraction=f)[0]>=18]
    print('all good markers',accepted)
    print('variable first processing only, then variable first outgoing travel only')
    for kind in ('work','travel'):
        for mode in ('timer','completion','progress'):
            cases=range(1,91) if kind=='work' else range(60,141)
            outcomes={w:run(rule=mode,**{kind:w})[:2] for w in cases}
            good=[w for w,(n,_) in outcomes.items() if n>=18]
            print(kind,mode,len(good),min(good),max(good),sorted(Counter(outcomes.values()).items()))
    for d in (60,70,80,90,100,110,120,130,140):
        print('travel',d,'timer, progress',*[run(rule=m,travel=d)[:2] for m in ('timer','progress')])
    for fire in (71,90,100):
        p,s,leg=plan(fire=fire,charge=0)
        room=balance(p[:18],s,minima=True)[1]
        assert run(fire=fire,charge=room)[0]==18
        assert run(fire=fire,charge=room+1)[0]<18
        print('first reply',fire,'max report fee for 18',room,'default',run(fire=fire))
    print('capacity control: add an independent carrier on the report leg only')
    for f in (20,25,29,35,49):
        p,s,leg=plan(fraction=f)
        signal=Flight(0,71+leg,71+2*leg,71+2*leg)
        used=peaks(sorted(p[:18]+[signal],key=lambda u:u.start))[0]
        # No extra stock may be silently supplied at the marker.
        print(f,signal.start,signal.land,'peak',used)
    print('stress first B flight .80..1.20, later .96..1.04, 615 cases per rule')
    for mode in ('timer','progress','completion'):
        counts=Counter()
        for k in range(615):
            n,why,*_=run(rule=mode,travel=80+k%41,jitter=4,seed=317+k)
            counts[n>=18,why]+=1
        print(mode,sorted(counts.items()))
