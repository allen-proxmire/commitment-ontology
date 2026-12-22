"""Compare direction at a price. A tagged extension, distinct from funds.py."""
from random import Random
from heapq import heappop,heappush
from collections import Counter

U=10000


def score(n,mode,rng,steps=16):
    if n<3:
        return 0
    start=rng.randrange(n)
    a=list(range(1,n+1))
    a=a[start:]+a[:start]
    if mode=='shuffle':
        rng.shuffle(a)
    elif mode in ('local','common'):
        for t in range(steps):
            coin=rng.getrandbits(1)
            # Rotate the idle site for odd populations.
            for k in range(n//2):
                j=(2*k+(t if n%2 else t%2))%n
                if (rng.getrandbits(1) if mode=='local' else coin):
                    a[j],a[(j+1)%n]=a[(j+1)%n],a[j]
    elif mode=='off':
        return 0
    else:
        raise ValueError(mode)
    low=n+1
    points=0
    for j in a:
        if j<=2:
            break
        if j<low:
            points+=1
            low=j
    return points


def simulate(target=(800,400),modes=('local','local'),supply=True,limit=2000,
             seed=1,opener=0,erase=False):
    # Time in hundredths. Two sequences deliberately paid for at startup.
    # Side i reads no global sender list. The observer stops at the first
    # failure. Work initiated at launch matures in 1.40, as at remote end.
    rng=Random(seed)
    x=[100*s for s in target]
    start=sum(x)
    held=[0,0]
    locked=[0,0]
    net=[0,0]
    count=[0,0]
    q=[(0,3,opener,'start')]
    end=last=busy=pending=record=0
    why='limit'
    live=True
    def check():
        assert sum(x)+sum(held)+sum(locked)+pending*U+record==start+sum(net)
        assert 0<=busy<=min(2,pending)
        assert min(locked)>=0
    while q:
        t,kind,i,tag=heappop(q)
        if live and t>end:
            why='gap'
            live=False
        if not live and kind==3:
            continue
        dt=t-last
        last=t
        x[0]-=dt
        x[1]-=dt
        record+=2*dt
        if min(x)<0:
            live=False
            why='unpaid'
        if kind==0:
            if tag in ('reply','silent'):
                pending-=1
                if held[i]:
                    x[i]+=9900
                    record+=100
                held[i]=U
            if tag!='silent':
                amount=10200 if tag=='extra' else 100
                locked[i]-=amount
                x[i]+=amount
                if live:
                    heappush(q,(t+2,3,i,'next'))
        elif kind==1:
            busy-=1
            record+=100
            x[i]-=100
            if tag=='reply':
                x[i]-=100
                locked[i]+=100
            heappush(q,(t+40,0,i,tag))
        elif live:
            if supply:
                for j in range(2):
                    net[j]+=100*target[j]-x[j]
                    x[j]=100*target[j]
            if busy==2 or x[i]<10540:
                why='slots' if busy==2 else 'funds'
                live=False
            else:
                ranks=min(8,x[i]//U)
                keep=score(ranks,modes[i],rng)>rng.randrange(8)
                # .02 sender cost plus .01 paid label on every trip.
                count[i]+=1
                busy+=1
                pending+=1
                x[i]-=10300
                record+=300
                end=t+100
                heappush(q,(end,1,1-i,'silent' if keep and not erase else 'reply'))
                if keep:
                    x[i]-=100
                    locked[i]+=100
                    heappush(q,(t+140,0,i,'local'))
                if tag=='start' and x[i]>=21080:
                    x[i]-=10200
                    locked[i]+=10200
                    heappush(q,(t+40,0,i,'extra'))
                if sum(count)==limit:
                    live=False
        if min(x)<0:
            why='unpaid'
            live=False
        check()
    assert busy==pending==sum(locked)==0
    # Individual budgets, including first holdings, even on a stopped run.
    for i in range(2):
        assert x[i]+held[i]==target[i]*100+net[i]-last-10300*count[i]+9800*count[1-i]+100*bool(held[i])
    return why,count,net,x,record


if __name__=='__main__':
    from statistics import mean,stdev
    # Means computed independently by finite state propagation in meetings.py.
    m={('common',8):1.03125,('common',4):.625,
       ('local',8):1.21784259,('local',4):.58333397,
       ('shuffle',8):341/280,('shuffle',4):7/12,
       ('off',4):0,('off',8):0}
    for mode in ('off','local','common','shuffle'):
        for pair in ((8,4),(4,8),(8,8)):
            p,q=[m[mode,n]/8 for n in pair]
            expected=(p-q)/(2-p-q)/.71
            rates=[]
            for seed in range(12):
                why,(a,b),*_=simulate(tuple(k*100 for k in pair),(mode,mode),
                                      seed=seed,opener=seed%2,limit=4000)
                assert why=='limit'
                rates.append((a-b)/(.71*(a+b)))
            print(mode,pair,'mean sd predicted',
                  *[round(v,6) for v in (mean(rates),stdev(rates),expected)])
    for modes in [('local','common'),('common','local')]:
        rates=[]
        for seed in range(12):
            why,(a,b),*_=simulate((800,800),modes,seed=seed,opener=seed%2,limit=4000)
            assert why=='limit'
            rates.append((a-b)/(.71*(a+b)))
        p,q=[m[v,8]/8 for v in modes]
        print('equal stocks',modes,round(mean(rates),6),round(stdev(rates),6),
              round((p-q)/(2-p-q)/.71,6))
    for pair,opener in [((352,148),0),((148,352),1),((250,250),0)]:
        for mode in ('off','shuffle'):
            histories=Counter()
            for seed in range(500):
                why,(a,b),*_ =simulate(pair,(mode,mode),False,seed=seed,opener=opener)
                histories[a,b,why]+=1
            print('closed',pair,mode,sorted(histories.items()))
    print('erase return label',Counter(simulate(erase=True,seed=s)[0] for s in range(100)))
    print('example maintained',simulate())

    print('closed, no reset, 500 runs each, mean signed count to fixed horizons and stopping')
    for pair,modes in [((800,400),('local','local')),((400,800),('local','local')),
                       ((800,800),('local','local')),((800,800),('local','common')),
                       ((800,800),('common','local')),((352,148),('local','local'))]:
        for horizon in [12,1000]:
            out=[simulate(pair,modes,False,limit=horizon,seed=k,
                          opener=k%2 if min(pair)>=400 else 0) for k in range(500)]
            diffs=[a-b for outcome,(a,b),*_ in out if outcome!="unpaid"]
            print(pair,modes,horizon,'mean net sd mean trips',round(mean(diffs),4),
                  round(stdev(diffs),4),round(mean(sum(o[1]) for o in out if o[0]!="unpaid"),4),
                  sorted(Counter(o[0] for o in out).items()))
