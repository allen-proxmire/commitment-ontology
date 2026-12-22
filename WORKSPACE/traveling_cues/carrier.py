"""One mobile working unit at each end. Times and accounts in millionths."""
from random import Random
from heapq import heappop,heappush
from statistics import mean,stdev
from orders import report,current

U=10**6
W=400000
HOPS=72


def tour(seq,h,rng):
    # One carrier. No pair gets its instruction before the previous hop.
    # Each station can address its two adjacent registers and the link
    # to the next register. Positions in a round form a disjoint matching.
    assert len(seq)==16 and h>0
    station=clock=0
    def hop():
        nonlocal station,clock
        station=(station+1)%4
        clock+=h
    start=rng.randrange(8)
    a=[None]*8
    for _ in range(4):
        for i in (2*station,2*station+1):
            a[i]=1+(start+i)%8
        hop()
    product=swaps=0
    for t,copy in enumerate(seq):
        assert station==0
        bit=rng.getrandbits(1)
        for _ in range(4):
            if station:
                prev=bit
                if rng.random()>=copy:
                    bit=rng.getrandbits(1)
                product+=1 if prev==bit else -1
            j=2*station+t%2
            k=(j+1)%8
            if bit:
                a[j],a[k]=a[k],a[j]
                swaps+=1
            hop()
    low=9
    score=0
    # One final physical readout lap. Carry running minimum and score.
    for _ in range(4):
        for i in (2*station,2*station+1):
            if a[i]<low:
                low=a[i]
                score+=int(low>2)
        hop()
    assert station==0 and clock==HOPS*h and sorted(a)==list(range(1,9))
    return score,product,swaps,clock


def trial(modes,seed,n=2000,h=5000,price=100,opener=0,quota=None):
    # First decision begins .40 before the first supplied launch.
    # Two channels, as in returns/traffic.py. Each end has an extra
    # dedicated unit, reusable on return. The boundary restores only
    # the 8 free units at each end immediately before actual launches.
    x=[8*U,8*U]
    held=[0,0]
    net=[0,0]
    locked=[0,0]
    carriers=[U,U]
    on_tour=[0,0]
    tally=[0,0]
    matches=[0,0]
    swaps=[0,0]
    rng=[Random(100*seed+10+i) for i in range(2)]
    q=[(0,2,opener,'start')]
    last=record=pending=busy=jobs=0
    until=W
    why='limit'
    live=True
    # Reserve the fee upfront for every executed lap set. All 72
    # hops run even for a fresh bit at every station. Each costs price.
    def check():
        assert sum(x)+sum(held)+sum(locked)+pending*U+record+sum(carriers)+sum(on_tour)==18*U+sum(net)
        assert 0<=busy<=min(2,pending) and min(x+locked)>=0
        assert all(carriers[i]+on_tour[i]==U for i in range(2))

    while q:
        t,kind,i,tag=heappop(q)
        if not live and kind in (2,4):
            continue
        dt=t-last
        assert dt>=0
        last=t
        x[0]-=dt//100
        x[1]-=dt//100
        record+=2*(dt//100)
        assert dt%100==0
        if kind==0:
            if tag in ('reply','silent'):
                pending-=1
                if held[i]:
                    x[i]+=990000
                    record+=10000
                held[i]=U
            if tag!='silent':
                cash=1020000 if tag=='second' else 10000
                locked[i]-=cash
                x[i]+=cash
        elif kind==1:
            busy-=1
            record+=10000
            x[i]-=10000
            if tag=='reply':
                locked[i]+=10000
                x[i]-=10000
            heappush(q,(t+W,0,i,tag))
        elif kind==2:
            # The prior tag identifies the next site in advance. Read
            # eight fixed registers, not the instantaneous free balance.
            if quota is not None and (jobs+1)*HOPS*price>quota:
                live=False
                why='cue budget'
                continue
            assert carriers[i]==U
            carriers[i]-=U
            on_tour[i]+=U
            x[i]-=HOPS*price
            record+=HOPS*price
            jobs+=1
            points,agree,num,horizon=tour(modes[i],h,rng[i])
            matches[i]+=agree
            swaps[i]+=num
            heappush(q,(t+horizon,3,i,'back'))
            if horizon>W:
                why='late cue'
                live=False
            else:
                keep=points>rng[i].randrange(8)
                heappush(q,(t+W,4,i,(tag,keep)))
        elif kind==3:
            carriers[i]+=U
            on_tour[i]-=U
        else:
            tag,keep=tag
            assert carriers[i]==U and t<=until and busy<2
            for j in range(2):
                net[j]+=8*U-x[j]
                x[j]=8*U
            tally[i]+=1
            x[i]-=1030000
            record+=30000
            busy+=1
            pending+=1
            until=t+U
            heappush(q,(until,1,1-i,'silent' if keep else 'reply'))
            if keep:
                x[i]-=10000
                locked[i]+=10000
                heappush(q,(t+1400000,0,i,'self'))
            if tag=='start':
                x[i]-=1020000
                locked[i]+=1020000
                heappush(q,(t+20000,2,i,'second'))
                heappush(q,(t+W,0,i,'second'))
            heappush(q,(t+1020000,2,i if keep else 1-i,'next'))
            if sum(tally)==n:
                live=False
        check()
    check()
    assert not pending and not sum(locked) and not sum(on_tour)
    # Last restoration included to expose exact external transfers.
    net=[net[j]+8*U-x[j] for j in range(2)]
    assert sum(net)==record+sum(held)
    assert record==2*(last//100)+sum(tally)*50000-sum(held)//100+jobs*HOPS*price
    if why=='limit':
        assert sum(tally)==jobs==n and n%2==0
        assert last==n*710000+W+400000
    return (why,tally,net,record,matches,swaps,jobs)


if __name__=='__main__':
    a=(0,)*16
    b=(1,)*16
    c=(0,)+(1,)*14+(0,)
    d=(1,)*7+(0,0)+(1,)*7
    print('modes, predicted current, sample mean, sample SD, measured sign products, swap fractions')
    for title,left,right in [('fresh/fresh',a,a),('fresh/copy',a,b),('copy/fresh',b,a),
                             ('fresh/0.95',a,(.95,)*16),('fresh/0.5',a,(.5,)*16),
                             ('outside/middle',c,d),('middle/outside',d,c)]:
        runs=[trial((left,right),k,opener=k%2) for k in range(16)]
        predicted=current(report(left),report(right))
        js=[(r[1][0]-r[1][1])/1420 for r in runs]
        def norm(key,scale):
            return [round(sum(r[key][i] for r in runs)/sum(r[1][i] for r in runs)/scale,6)
                    for i in (0,1)]
        print(title,*[round(v,7) for v in (predicted,mean(js),stdev(js))],norm(4,48),norm(5,64))
    for h in (5000,5500,5600,6000):
        print('hop duration',h,'tour',HOPS*h,trial((a,b),3,h=h)[:2])
    print('budget 15 dedicated to local hop costs, fixed seed, 2000-trip horizon')
    for price in (0,100,200,1000,10000):
        print('price',price,trial((a,b),3,price=price,quota=15*U)[:4])
    print('full audit, first run',trial((a,b),0))
