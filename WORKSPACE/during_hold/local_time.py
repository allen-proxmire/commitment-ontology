"""A local timer resets at each receipt. No endpoint reads the other's clock."""
from dataclasses import dataclass
from random import Random
from math import isclose

@dataclass(frozen=True)
class Limits:
    a: float=.01     # flight 1 +/- a
    e: float=.01     # clears at age 2 +/- e
    d: float=.01     # local rate lies in [1-d,1+d], even within a wait
    guard: float=.005
    ack: int=0       # extra cents per prefix trip after opening
    read: int=1

def timings(c):
    # S knows its own last departure. R knows its arrival and release.
    a,e,d,m=c.a,c.e,c.d,c.guard
    wait=(1-e-a-m)*(1-d)
    again=(2-e-m)*(1-d)
    lag=m*(1+d)
    timeout=(2+e+lag/(1-d)+1+a+m)*(1+d)
    return wait,again,lag,timeout

def sender(j,n,paired):
    # Set the last sender to 1 by relabeling ends at the opening.
    if not paired:return j%2
    return ((j+1)//2)%2 ^ ((n//2)%2) ^ 1

def certify(n,c,paired=True):
    # n prefix launches, even so that trip counts are equal
    # when cleared. Units here are cents. Debit launch and observation.
    assert n>=2 and n%2==0
    w,b,h,z=timings(c)
    a,e,d=c.a,c.e,c.d
    early=1-a+w/(1+d)
    late=1+a+w/(1-d)
    assert min(early,b/(1+d))>1+a and 2*min(early,b/(1+d))>2+e
    assert late<=2-e-c.guard+1e-10
    assert b/(1-d)<=2-e-c.guard+1e-10
    assert early+b/(1+d)>2+e and b/(1+d)+1-a>2+e+h/(1-d)
    assert z/(1+d)>=2+e+h/(1-d)+1+a-1e-10
    assert z/(1-d)<=b/(1+d)+2-e
    balance=[250.,250.]
    # Cleared balances before elapsed activity. Before dispatch j, at
    # most the preceding receipt is locked. Latest previous release
    # and latest final deadline bound all accumulated activity.
    minimum=250.
    highs=[]
    lows=[]
    for j in range(n):
        i=sender(j,n,paired)
        if j:
            same=i==sender(j-1,n,paired)
            highs.append(b/(1-d) if same else late)
            lows.append(b/(1+d) if same else early)
        balance[i]-=103+(c.ack if j else 0)
        balance[1-i]+=99
        ready=balance.copy()
        ready[1-i]-=100
        if j:ready[1-sender(j-1,n,paired)]-=100
        worst=sum(highs[:-1])+2+e if j else 0.
        minimum=min(minimum,min(ready)-worst)
    s=sum(highs)
    # S=1 repeats before the last receipt clears, R=0 may reply after.
    before=[balance[0]-100-1,balance[1]-103]
    minimum=min(minimum,min(before)-s-2-e)
    # Neither new traveler can be reused before the deadline.
    finish=s+z/(1-d)
    minimum=min(minimum,balance[0]-104-finish,balance[1]-104-finish-c.read)
    return minimum,sum(lows)+2-e+h/(1+d),s+2+e+h/(1-d),finish

def replay(n,c,uniform=None,rng=None,send=True,paired=True):
    def vary():
        return uniform if rng is None else rng.uniform(-1,1)
    def timer(x):
        return x/(1-c.d*vary())
    w,b,h,z=timings(c)
    events=[]
    coverage=0.
    def launch(t,i,extra=0):
        nonlocal coverage
        assert t<=coverage+1e-9
        arrival=t+1+c.a*vary()
        release=t+2+c.e*vary()
        assert t<arrival<release
        events.extend([(t,1,i,extra),(release,0,1-i,0)])
        coverage=max(coverage,release)
        return arrival,release
    # Local counters advance at own dispatch or remote arrival.
    # The simulator chooses no sender after opening. Only local triggers
    # queue a new dispatch. All prefix arrivals precede the next dispatch.
    counts=[0,0]
    pending=[(0.,sender(0,n,paired))]
    while pending:
        assert len(pending)==1
        t,i=pending.pop()
        j=counts[i]
        arrival,release=launch(t,i,c.ack if j else 0)
        for side,event,wait in [(i,t,b),(1-i,arrival,w)]:
            counts[side]+=1
            if counts[side]<n and sender(counts[side],n,paired)==side:
                pending.append((event+timer(wait),side))
        if pending:assert pending[0][0]>arrival
    assert counts==[n,n] and i==1
    deadline=t+timer(z)
    launch(t+timer(b),1)
    choice=release+timer(h)
    if send:
        seen,_=launch(choice,0)
        assert seen<=deadline+1e-9
    assert deadline<=coverage+1e-9
    events.append((deadline,2,1,c.read))
    funds=[250.,250.]
    clock=record=held=0
    low=250.
    for t,k,i,extra in sorted(events):
        dt=t-clock
        clock=t
        record+=2*dt
        funds=[x-dt for x in funds]
        low=min(low,min(funds))
        if k==0:
            funds[i]+=100
            held-=100
        elif k==1:
            funds[i]-=103+extra
            funds[1-i]-=1
            held+=100
            record+=4+extra
        else:
            funds[i]-=extra
            record+=extra
        low=min(low,min(funds))
        assert isclose(sum(funds)+record+held,500,abs_tol=1e-8)
        if k==2:break
    return low,choice,deadline

if __name__=='__main__':
    rng=Random(2701)
    print('arrival release drift guard ack_fee count choice_earliest choice_latest deadline latest_path_min_cents next_count_min_cents')
    for a,e in [(0.,0.),(.01,.01),(.05,.05)]:
        for drift in (0.,.01,.03,.05):
            for ack in (0,1):
                c=Limits(a,e,drift,.005,ack)
                opts=[n for n in range(2,62,2) if certify(n,c)[0]>=-1e-9]
                n=max(opts)
                low,early,late,end=certify(n,c)
                for yes in [False,True]:
                    for case in [-1,1]+[None]*64:
                        cash,t,deadline=replay(n,c,case,rng if case is None else None,yes)
                        assert cash>=low-1e-8 and early-1e-8<=t<=late+1e-8 and deadline<=end+1e-8
                later=certify(n+2,c)[0]
                assert replay(n+2,c,1)[0]<0
                print(a,e,drift,c.guard,ack,n,*[round(x,6) for x in (early,late,end,low,later)])
    c=Limits()
    for n in (12,14):
        print('strict alternation',n,*certify(n,c,False),replay(n,c,1,paired=False))
    print('local timers',*timings(c))
    print('unprotected wait of 1, latest gap',1+c.a+1/(1-c.d),'earliest release',2-c.e)
