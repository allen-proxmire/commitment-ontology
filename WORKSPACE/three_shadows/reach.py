"""Causal access needed before a two-place handoff."""
from fractions import Fraction as F
from math import ceil
from motion import route,audit
from withdraw import receiver


def arrival(radius,speed):
    # Distance in hundredths of the link. Original speed 1.
    # 0 denotes ideal, instantaneous access across the sensing region.
    return 100-radius+(ceil(F(radius,speed)) if speed else 0)


if __name__=='__main__':
    print('signal speed, first radius with timely launch, first radius with 18 trips')
    for speed in (1,F(3,2),2,3,4,8,0):
        due=[arrival(r,speed)+2 for r in range(101)]
        first=next((r for r,t in enumerate(due) if t<=100),None)
        full=next((r for r,t in enumerate(due) if t<=60),None)
        if full is not None:
            assert audit(route(due[full]))[0]==18
        print(speed if speed else 'instant',first,full)
    # Use two position thresholds. The first prepares, the second commits.
    # The second signal is absent when withdrawal wins the race.
    start,accept=[arrival(r,4) for r in (80,62)]
    assert start<accept and accept+2==56
    reference=receiver(120)
    print('speed 4, tentative, authorize, send',start,accept,accept+2)
    print('receiver only at 1.20, silent',reference)
    for v in (start,accept-1,accept,accept+1,None):
        end=receiver(120,start,v,accept)
        print('local veto time',v,end)
        assert (end==reference)==(v is not None and v<=accept)
    for cost in (0,1,10,100):
        end=receiver(120,start,accept,accept,cost)
        assert end[3]-reference[3]==cost
        print('extra irreversible cost',cost,'record difference',end[3]-reference[3])
    print('delivered',audit(route(accept+2))[:2])
    # A withdraws after launch and sends a direct notice across the link.
    for speed in (1,2,4,8):
        print('speed and last remote veto emission',speed,accept-ceil(F(100,speed)))
