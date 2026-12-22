"""Renewed opportunities from earlier trips. Ticks and ten-thousandths."""
from collections import Counter
from heapq import heappop,heappush
from fractions import Fraction as F
from random import Random
from loans import trial
from bit import WRITES,swap,write

GAPS=range(42,99)
WEIGHT=sum(99-g for g in GAPS)
assert WEIGHT==1653


def classes(jitter):
    # First branch arrives u, second u+g, both from 2..100.
    # Independent nonnegative extra trip times 0..jitter each.
    n=Counter()
    for gap in GAPS:
        for d in range(-jitter,jitter+1):
            newgap=gap+d
            n[1 if newgap>=42 else -1 if newgap<=-42 else 0]+=(
                (99-gap)*(jitter+1-abs(d)))
    denom=WEIGHT*(jitter+1)**2
    assert sum(n.values())==denom
    return tuple(F(n[i],denom) for i in (1,0,-1))


def replay(u,v,b,c,guess,latch=False,flip=False):
    # e=1 is the earlier branch by relabeling. Only the first wave
    # provides a local lead. No second-wave lookahead in the decision.
    ring=list(range(1,9))
    swap(ring,0)  # common prepared state
    edges=(0,5,1) if flip else (0,1,5)
    free=[12700,24250,24250]
    held=[10000,0,0]
    busy=[0,0,0]
    pending=2
    t=record=borrowed=0
    landed={}
    outgoing=set()
    q=[]
    CLEAR,RETURN,LAND,CONTACT,BORROW,SEND=range(6)
    def put(t,kind,i,e,w):
        heappush(q,(t,kind,i,e,w))
    for e,d in [(1,u),(2,v)]:
        put(d-2,CONTACT,0,e,0)
        put(d,LAND,0,e,0)
    # A has finished both first clearances by 140. One unit
    # covers nine tours of two slots each. The latch can take
    # its unit directly at the second clearance instead of waiting.
    for d in ([v+40] if latch else range(141,190,6)):
        put(d,BORROW,0,0,0)
        put(195 if latch else d+6,RETURN,0,0,0)
    put(202,SEND,0,guess,2)
    first=True
    while q:
        now,kind,i,e,w=heappop(q)
        free=[x-(now-t) for x in free]
        record+=3*(now-t)
        t=now
        assert min(free)>=0
        if kind==CLEAR:
            pending-=1
            if held[i]:
                free[i]+=9900
                record+=100
            held[i]=10000
            if w==0 and e==1:
                swap(ring,2)
            if w==0 and e==2:
                assert ring==write(WRITES[int(flip)])
            if w==2 and first:
                first=False
                if (3-guess) not in landed:
                    assert free[i]>=10540
                    put(t+2,SEND,0,3-guess,2)
        elif kind==RETURN:
            borrowed-=10000
            free[i]+=10000
        elif kind==BORROW:
            borrowed+=10000
            free[i]-=10000
        elif kind==CONTACT:
            free[i]-=10
            record+=10
            assert free[i]>=10540
            put(t+2,SEND,i,e,w)
        elif kind==LAND:
            free[i]-=100
            record+=100
            busy[i]=max(t,busy[i])+40
            put(busy[i],CLEAR,i,e,w)
            if w==0:
                swap(ring,edges[e])
            if w==2:
                landed[e]=t
        elif kind==SEND:
            if w==2 and e in landed and landed[e]<t:
                # A late trigger cannot revive a lapsed branch.
                continue
            assert free[i]>=10540
            free[i]-=10200
            record+=200
            pending+=1
            due=t+100
            if w==1:
                due+=b if e==1 else c
            if w==0:
                put(due-2,CONTACT,e,e,1)
            if w==2:
                outgoing.add(e)
            put(due,LAND,e-i,e,w+1)
        assert borrowed in (0,10000) and min(free)>=0
        assert sum(free)+sum(held)+10000*pending+record+borrowed==91200
    assert pending==0 and not borrowed
    return len(outgoing)==2


def checks():
    rng=Random(6421)
    n=0
    for gap in GAPS:
        for u in range(2,101-gap):
            v=u+gap
            for b,c in [(0,0),(160,160),(160,0),(0,160),
                        (gap-41,0),(gap-42,0),(gap+42,0),(gap+41,0),
                        (rng.randrange(161),rng.randrange(161))]:
                for guess in (1,2):
                    want=(v+c-u-b)*(1 if guess==1 else -1)>=42
                    assert replay(u,v,b,c,guess,latch=(n//2)%2==0,flip=(n//4)%2==1)==want
                    n+=1
    print('ledger replays',n)


if __name__=='__main__':
    checks()
    print('jitter same too_close reversed, blind, ring, intact latch, ideal')
    for j in (0,10,20,40,60,84,100,160):
        s,t,r=classes(j)
        a=(s+r)/2
        b=(3*s+r)/4
        assert b-a==(s-r)/4
        print(j,*[round(float(x),7) for x in (s,t,r,a,b,s,s+r)])
    # Counterfactual: independently randomize the readout's orientation
    # between "serve the remembered branch" and "serve the other".
    for j in range(161):
        s,t,r=classes(j)
        for a in (F(1,2),F(3,4),F(1)):
            follow=a*s+(1-a)*r
            reverse=a*r+(1-a)*s
            assert (follow+reverse)/2==(s+r)/2
    print('orientation scramble gives blind rate for 161 delay ranges')
    print('j=100, exact availability independent of trip variation')
    s,t,r=map(float,classes(100))
    for lags in [(2,),(3,),(2,3)]:
        for policy in ('all','odd'):
            a=trial(100,lags,policy)[-1]
            print(lags,policy,round(a,7),round(a*s+(1-a)*r,7))
