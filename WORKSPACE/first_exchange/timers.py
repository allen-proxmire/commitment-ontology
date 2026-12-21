"""One-sided opening, strictly moving coverage, local timers and a final bit."""
from heapq import heappush,heappop
from random import Random
from exchange import trace,drain

WORD='AABBBAABBAABBAABB'
A=.01
D=.01
WAIT=.82
REPEAT=.96
SHORT=.86
CUT=.91

def bounds(n,bit,hi=.60,lo=.05):
    # When direction changes, start a timer on the receipt two trips
    # back. That trip and its successor have the same sender.
    gaps=[]
    for j in range(1,n):
        if WORD[j]==WORD[j-1]:
            w=SHORT if j==16 and not bit else REPEAT
            gaps.append((w/(1+D),w/(1-D)))
        else:
            assert j>=2 and WORD[j-1]==WORD[j-2]
            gaps.append((1-A+WAIT/(1+D)-REPEAT/(1-D),
                         1+A+WAIT/(1-D)-REPEAT/(1+D)))
    low=min(x for x,y in gaps)
    high=max(y for x,y in gaps)
    pair=min(a[0]+b[0] for a,b in zip(gaps,gaps[1:]))
    assert high<1-A and low>2*A and hi<WAIT/(1+D)
    assert low-2*A>hi  # a single local server suffices
    assert pair>1+A+hi
    # Last two B arrivals give A a locally measurable interval.
    w=REPEAT if bit else SHORT
    band=((w/(1+D)-2*A)*(1-D),(w/(1-D)+2*A)*(1+D))
    assert band[0]>CUT if bit else band[1]<CUT
    return low,high,pair,sum(x for x,y in gaps)+1-A,sum(y for x,y in gaps)+1+A,band

def simulate(n,bit,draw,setup=0,mark=0,read=0):
    # Each site runs only its own list of triggers. Opening A sends twice.
    # On receipt numbers below the receiver arms one or more local sends.
    # B delays its first response until after receiving and processing A1.
    triggers={'B':{1:3,3:2,5:2,7:n-15},'A':{2:2,4:2,6:2}}
    counts=dict.fromkeys('AB',0)
    # Known receiving obligations are prepaid at home. No remote
    # balance check, clock signal or debit is needed during the run.
    ready={i:250-2*WORD[:n].count('B' if i=='A' else 'A')-setup
           for i in 'AB'}
    ready['A']-=read
    held=dict.fromkeys('AB',0)
    times=[]
    arrivals=[]
    busy=set()
    order=''
    record=2*n+2*setup+read
    away=0
    queue=[(0.,2,'A',2)]
    def timer(x):return x/(1+D*draw())
    def other(i):return 'A' if i=='B' else 'B'
    def audit():
        assert min(ready.values())>=0
        assert sum(ready.values())+sum(held.values())+100*away+record==500
    previous=None
    until=0.
    while queue:
        t,event,i,value=heappop(queue)
        if event==2:
            assert t<=until+1e-10
            j=len(order)
            assert i==WORD[j]
            dest=other(i)
            if j==2:assert held[i]==100
            extra=mark if j==n-1 else 0
            ready[i]-=103+extra
            record+=3+extra
            away+=1
            land=t+1+A*draw()
            until=max(until,land)
            heappush(queue,(land,1,dest,j))
            order+=i
            times.append(t)
            if value>1:
                delay=SHORT if j==15 and not bit else REPEAT
                heappush(queue,(t+timer(delay),2,i,value-1))
        elif event==1:
            assert i not in busy
            busy.add(i)
            counts[i]+=1
            arrivals.append(t)
            if value==16:
                measured=(t-previous)*(1+D*draw())
                assert (measured>CUT)==bool(bit)
            previous=t
            duration=.325+.275*draw()
            heappush(queue,(t+duration,0,i,value))
            run=triggers[i].get(counts[i],0)
            if run:heappush(queue,(t+timer(WAIT),2,i,run))
        else:
            busy.remove(i)
            away-=1
            if held[i]:
                ready[i]+=99
                record+=1
            held[i]=100
        audit()
    assert order==WORD[:n] and len(arrivals)==n
    ref=list(trace(order,initial=setup,messages=[n-1] if mark else []))
    assert len(ref)==n
    end=drain(ref[-1])
    assert end.record+read==record
    assert (ready['A']+read,ready['B'])==end.cash
    return times,arrivals,record

if __name__=='__main__':
    rng=Random(7401)
    print('n setup mark read bit gap_min gap_max min_two_gaps finish_min finish_max symbol_band_if_17 record_after_settlement')
    for n,setup,mark,read in [(17,0,0,0),(17,0,0,1),(16,1,1,1)]:
        for bit in ([0,1] if n==17 else [1]):
            limits=bounds(n,bit)
            for draw in [lambda:-1.,lambda:1.]+[lambda:rng.uniform(-1,1)]*1000:
                times,arrivals,record=simulate(n,bit,draw,setup,mark,read)
                assert limits[3]-1e-8<=arrivals[-1]<=limits[4]+1e-8
            print(n,setup,mark,read,bit,*[round(z,6) for z in limits[:5]],
                  [round(z,6) for z in limits[5]] if n==17 else '-',record)
    print('unprotected local repeat',1/(1-D),'earliest landing',1-A)
    print('nominal opening')
    times,arrivals,_=simulate(17,1,lambda:0.)
    for j in range(8):
        print(j+1,WORD[j],round(times[j],4),round(arrivals[j],4),round(arrivals[j]+.325,4))
