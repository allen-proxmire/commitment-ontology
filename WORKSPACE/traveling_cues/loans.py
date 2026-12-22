"""Check temporary use elsewhere against an actual, paid five-unit history.
Amounts in ten-thousandths. Time in hundredths. Zero financing fee.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'returns'))
from funds import run,PRICE,READY

base=run(completion=True,lock=0,deposit=0)
assert len(base.path)==18 and base.path==run().path
# Freeze immediately after A's 8th receipt clears at 11.76.
start=1176
last=1236
assert base.path[-2:]==[(1136,0,1236),(1178,0,1278)]


def attempt(back,amount,t,i,threshold=READY):
    # Replay all transfers. The assignment of funds to another job
    # begins after clearance. Repayment comes before any send on a tie.
    events=[(start,3,0),(back,1,0)]
    for s,j,l in base.path[:-1]+[(t,i,t+100)]:
        events.extend([(s,4,j),(l,2,1-j),(l+40,0,1-j)])
    now=busy=record=borrowed=pending=0
    free=[35200,14800]
    held=[0,0]
    for when,kind,j in sorted(events):
        elapsed=when-now
        free[0]-=elapsed
        free[1]-=elapsed
        now=when
        record+=2*elapsed
        if min(free)<0:
            return False
        if kind==0:
            pending-=1
            if held[j]:
                free[j]+=9900
                record+=100
            held[j]=10000
        elif kind==1:
            free[0]+=borrowed
            borrowed=0
        elif kind==2:
            busy-=1
            free[j]-=100
            record+=100
        elif kind==3:
            assert free==[10724,524] and busy==1
            free[0]-=amount
            borrowed=amount
        else:
            if free[j]<(threshold if when>=start else READY) or busy>=2:
                return False
            free[j]-=PRICE
            record+=200
            busy+=1
            pending+=1
        if min(free)<0:
            return False
        assert sum(free)+borrowed+sum(held)+pending*10000+record==50000
    return True


def capacity(back,threshold=READY,react=0):
    # The target response time starts at 11.78. Test all such candidates
    # through 12.36. A late return can be ignored if the leftover is ample.
    def fits(q):
        for t in range(start+2,last+1):
            if t>=back and t<back+react:
                continue
            for i in (0,1):
                if attempt(back,q,t,i,threshold):
                    return t,i
        return None
    lo,hi=0,10725
    while hi-lo>1:
        mid=(lo+hi)//2
        if fits(mid):
            lo=mid
        else:
            hi=mid
    assert fits(lo) and not fits(hi)
    return lo,fits(lo)


if __name__=='__main__':
    print('return, maximum temporary assignment and witness at readiness, bare price, extra reaction')
    for back in (1177,1178,1200,1234,1235,1236,1237,1250,1318):
        print(back,capacity(back),capacity(back,PRICE),capacity(back,react=2))
    for back in range(1177,1238):
        # One unit serves the other job. Even if either site could act
        # without reaction, no send can occupy the empty interval after 12.36.
        assert any(attempt(back,10000,t,i,PRICE) for t in range(start,last+1)
                   for i in (0,1))==(back<=last)
    print('one whole unit, all 61 repayment times checked')
