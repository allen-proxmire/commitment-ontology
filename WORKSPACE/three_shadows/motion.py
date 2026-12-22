"""Two identical units, same endpoint rules, different encounters.
Time in .01 flight, amounts in .0001. Preserve rational meeting times.
"""
from fractions import Fraction as F
from heapq import heappop, heappush
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'outgoing'))
from outbound import Flight, balance, funding, peaks


def opening(fire, duration, swap):
    # The opening covers the link in 100. The return would need duration.
    assert 0<fire<100 and 100<=duration<=140
    meet=F(100*(duration+fire),100+duration)
    if swap:
        # Exchange speeds, each continuing in its own direction.
        land_b=meet+(100-meet)*duration/100
        land_a=2*meet
        assert land_a-land_b==fire
    else:
        land_b,land_a=100,fire+duration
    assert fire<meet<land_b<land_a
    return meet,land_b,land_a


def route(fire=55,duration=125,swap=True,limit=24):
    cross,b,a=opening(fire,duration,swap)
    p=[Flight(0,0,b,b+40),Flight(1,fire,a,a+40)]
    # No controller sees cross, swap, duration, or the other clock.
    # B answers the first actual landing, A its first clearance.
    # No further opposite moving pair has unequal speeds.
    work=[a+40,b+40]
    q=[(b+2,1),(a+42,0)]
    while len(p)<limit:
        t,i=heappop(q)
        j=1-i
        land=t+100
        done=max(land,work[j])+40
        work[j]=done
        p.append(Flight(i,t,land,done))
        heappush(q,(done+2,j))
    return p


def audit(p,extra=0):
    s,_=funding(p[1].start,1,100,extra)
    until=n=0
    for k,f in enumerate(p):
        if f.start>until:
            why='gap'
            break
        part=p[:k+1]
        if peaks(part)[0]>2:
            why='slots'
            break
        res=balance(part,s)
        if res[0]<0:
            why='funds'
            break
        last=res
        until=max(until,f.land)
        n+=1
    else:
        why='end'
    assert sum(last[1])+last[2]+min(n,2)*10000==50000
    return n,why,last


def display(p):
    n,why,(low,cash,record)=audit(p)
    return n,why,round(float(low/10000),7),[round(float(c/10000),7) for c in cash],round(float(record/10000),7)


if __name__=='__main__':
    for f,d in ((55,100),(55,125),(71,125)):
        for switch in (False,True):
            p=route(f,d,switch)
            print('fire duration exchange',f,d,switch,'meeting and B A arrivals',
                  [round(float(x/100),6) for x in opening(f,d,switch)])
            print('first bids',[round(float(v.start/100),6) for v in p[:5]],display(p))
    result=Counter()
    for d in range(100,141):
        for f in range(41,82):
            u=route(f,d,False)
            v=route(f,d,True)
            if d==100:
                assert u==v
            m,n=audit(u)[0],audit(v)[0]
            assert (m>=18)==(f+d<=160)
            assert (n>=18)==(f<=60)
            result[m>=18,n>=18]+=1
    print('at least 18 (pass, exchange)',sorted(result.items()))
    # Extra encounter cost charged symmetrically, upfront as a stress test.
    p=route()
    for pay in (0,100,200,300,400):
        s,_=funding(55,1,100,pay)
        unit=sum(s.ready)+s.record
        charge=unit*pay//50000
        s=s.__class__((s.ready[0]-charge,s.ready[1]),s.held,s.record+charge)
        good=[k for k in range(1,20) if balance(p[:k],s)[0]>=0]
        assert good==list(range(1,max(good)+1))
        print('added cost per end',pay,max(good))
