"""Paid contact at the receiving end, then local action. Integer ledger."""
from heapq import heappop,heappush
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'inherited_order'))
from hub import trial

START=(11500,4250,4250)
GRID=[(b,c) for b in range(2,101) for c in range(2,101)]
CLEAR,LAND,CONTACT,ASK,SEND,END=range(6)


def relay(b,c,stock=START,reach=2,delay=0,fee=10,trace=False,lock=False):
    assert 0<=reach<100 and min(delay,fee)>=0
    x=list(stock)
    held=[10000,0,0]
    busy=[0]*3
    waiting=[[] for _ in x]
    armed=[False]*3
    moving=[0]*3
    live=set()
    loss={}
    sent=[0]*3
    pending=record=t=escrow=0
    events=[]

    def flight(due,i,e):
        nonlocal pending
        moving[e]+=1
        pending+=1
        assert moving[e]<=2
        heappush(events,(max(0,due-reach),CONTACT,i,e))
        heappush(events,(due,LAND,i,e))
        heappush(events,(due,END,i,e))

    def arm(i):
        if waiting[i] and not armed[i] and x[i]>=10540:
            armed[i]=True
            heappush(events,(t+2,SEND,i,waiting[i][0]))

    for e,due in enumerate((b,c),1):
        if due is not None:
            live.add(e)
            flight(due,0,e)
    total=sum(x)+sum(held)+10000*pending
    while events:
        now,kind,i,e=heappop(events)
        if e not in live and kind==ASK:
            continue
        dt=now-t
        t=now
        assert dt>=0
        x=[z-dt for z in x]
        record+=3*dt
        assert min(x)>=0
        if kind==CLEAR:
            pending-=1
            if held[i]:
                if lock and i==0 and e not in live:
                    escrow+=9900
                else:
                    x[i]+=9900
                record+=100
            held[i]=10000
            arm(i)
        elif kind==LAND:
            moving[e]-=1
            record+=100
            x[i]-=100
            busy[i]=max(t,busy[i])+40
            heappush(events,(busy[i],CLEAR,i,e))
        elif kind==CONTACT:
            record+=fee
            x[i]-=fee
            heappush(events,(t+delay,ASK,i,e))
        elif kind==ASK:
            assert e not in waiting[i]
            waiting[i].append(e)
            arm(i)
        elif kind==SEND:
            armed[i]=False
            if e not in live:
                assert sum(x)+sum(held)+record+escrow+10000*pending==total
                arm(i)
                continue
            assert waiting[i][0]==e
            if x[i]>=10540:
                waiting[i].pop(0)
                x[i]-=10200
                record+=200
                sent[e]+=1
                flight(t+100,e-i,e)
                arm(i)
        elif not moving[e]:
            live.remove(e)
            loss[e]=(t,i)
            if e in waiting[i]:
                waiting[i].remove(e)
            arm(i)
        if trace and kind in (CLEAR,SEND,END):
            print(t,kind,i,e,*x,pending,record,sent[1:],sorted(live))
        assert min(x)>=0 and sum(x)+sum(held)+record+escrow+10000*pending==total
    assert pending==0 and not live and not any(moving)
    return tuple(sent[1:]),loss,record


if __name__=='__main__':
    for policy in ('earliest','B','C'):
        print('prior',policy,sum(trial(b,c,policy)[0] for b,c in GRID))
    print('reach delay price both one neither, 9801 cases')
    for reach,delay,fee in [(0,0,10),(2,0,0),(2,0,10),(2,1,10),
                            (5,3,10),(5,0,10),(60,0,10),(2,0,200),
                            (2,0,300),(2,0,400)]:
        counts=Counter()
        for b,c in GRID:
            s,l,_=relay(b,c,reach=reach,delay=delay,fee=fee)
            counts[sum(n>0 for n in s)]+=1
            if reach==2 and delay==0 and fee<=10:
                assert all(s)==(abs(b-c)>=42)
                assert max(s)==1
        print(reach,delay,fee,counts[2],counts[1],counts[0])
    print('trace b=60 c=18, event 0 clear 4 trigger 5 coverage check')
    print(relay(60,18,trace=True))
    for stock in [START,(11500,24250,24250),(21500,19250,19250),
                  (20000,20000,20000),(21500,24250,24250),(31500,19250,19250)]:
        print('stock',stock)
        for b,c in [(60,18),(18,60),(18,18),(18,None),(None,60)]:
            print(b,c,relay(b,c,stock))
    print('all 3306 initially feasible pairs, ordered earlier and later')
    feasible=[(b,c) for b,c in GRID if abs(b-c)>=42]
    for a in (11500,12000,14500,15500,20000):
        stock=(a,(60000-a)//2,(60000-a)//2)
        for lock in (False,True):
            cnt=Counter()
            for b,c in feasible:
                s,l,r=relay(b,c,stock,lock=lock)
                cnt[s if b<c else s[::-1]]+=1
            print(stock,'withhold last release',lock,sorted(cnt.items()))
    print('equal outer division, fixed b=60 c=18')
    for a in range(11000,21001,500):
        stock=(a,(60000-a)//2,(60000-a)//2)
        print(stock,relay(60,18,stock)[0],relay(60,18,stock,lock=True)[0])
    print('third sends at b=60 c=18, left outer fixed, nine total')
    for a in (11687,11688,12139,12140):
        print(a,relay(60,18,(a,24000,36000-a))[0])
    print('check third-send thresholds on both sides for each arrival pair')
    for b,c in feasible:
        u,v=sorted((b,c))
        for a in (11669+u,11670+u,12079+v,12080+v):
            s,_,_=relay(b,c,(a,24000,36000-a))
            early,late=s if b<c else s[::-1]
            assert (early>=3)==(a>=11670+u)
            assert (late>=3)==(a<11670+u or a>=12080+v)
    print('verified',len(feasible)*4)
