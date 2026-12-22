"""Two continuous arrivals compete for A's next free unit.
Times in hundredths. Accounts in ten-thousandths. No external source.
"""
from heapq import heappush,heappop
from collections import Counter

def trial(b=60,c=18,policy='earliest',ready=10540,process=40,lag=2,
          fee=0,extra=0,rate=1,hold=True):
    assert 2<=b<=100 and 2<=c<=100
    # Snapshot at t=0. One unit already moving in on each branch.
    # If the old holding is absent, put that unit at B and C equally.
    x=[11500+extra,4250+5000*(not hold),4250+5000*(not hold)]
    held=[10000*hold,0,0]
    due=[0,b,c]
    waiting=[1,2]
    if policy=='earliest':
        waiting.sort(key=lambda i:due[i])
    elif policy=='C':
        waiting.reverse()
    else:
        assert policy=='B'
    q=sorted([(b,1,0),(c,1,0),(lag,2,0)])
    done=[0]*3
    t=past=record=0
    pending=2
    sends=[]
    trace=[]
    def check():
        assert sum(x)+sum(held)+10000*pending+record==50000+extra
    check()
    while q:
        t,kind,i=heappop(q)
        if kind==2 and (not waiting or min(due[k] for k in waiting)<t):
            # The joint test has already failed, or both tasks are done.
            continue
        dt=t-past
        assert dt>=0
        past=t
        x[0]-=rate*dt
        x[1]-=dt
        x[2]-=dt
        record+=(2+rate)*dt
        if min(x)<0:
            return False,'unpaid',sends,trace
        if kind==1:
            x[i]-=100
            record+=100
            done[i]=max(t,done[i])+process
            heappush(q,(done[i],0,i))
        elif kind==0:
            pending-=1
            if held[i]:
                x[i]+=9900
                record+=100
                if i==0 and waiting:
                    heappush(q,(t+lag,2,0))
            held[i]=10000
        elif x[0]>=max(ready,10200+fee):
            j=waiting.pop(0)
            x[0]-=10200+fee
            record+=200+fee
            pending+=1
            sends.append((t,j))
            heappush(q,(t+100,1,j))
            if waiting and x[0]>=max(ready,10200+fee):
                heappush(q,(t+lag,2,0))
        check()
        trace.append((t,kind,i,*x,pending,record))
        if min(x)<0:
            return False,'unpaid',sends,trace
    assert pending==0 and all(t<=due[i] for t,i in sends)
    return not waiting,'both' if not waiting else 'gap',sends,trace


if __name__=='__main__':
    for c in (17,18,19):
        for pol in ('earliest','B'):
            ok,why,sends,h=trial(c=c,policy=pol)
            print('C arrival',c,pol,why,sends,'final',h[-1])
            if c==18 and pol=='earliest':
                for row in h:
                    print(*row)
    for process,lag,fee,rate in [(40,2,0,1),(40,2,100,2),(40,0,0,1),(30,2,0,1),(50,2,0,1)]:
        counts=Counter()
        for b in range(2,101):
            for c in range(2,101):
                for policy in ('earliest','B','C'):
                    ok,why,*_=trial(b,c,policy,process=process,lag=lag,fee=fee,rate=rate)
                    expect=abs(b-c)>=process+lag and (policy=='earliest' or (b<c)==(policy=='B'))
                    assert ok==expect,(b,c,policy,why)
                    counts[policy]+=ok
        print('process lag fee A_rate',process,lag,fee,rate,'9801',sorted(counts.items()))
    for param in [{'hold':False},{'extra':10000},{'ready':10200}]:
        a=Counter(trial(i,j,**param)[1] for i in range(2,101) for j in range(2,101))
        print(param,sorted(a.items()))
