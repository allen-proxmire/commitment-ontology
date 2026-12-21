"""Local rule triggered by passing, with one protected unit of available stock.
One opposed pair in continuous flight per edge, carrying optional extras.
"""
from itertools import product
from math import log
from random import Random
import numpy as np

S=15
def trials(n,rng):
    # Called on an arrival. Use fresh marks, no log, retry or history count.
    x=1+S*rng.random()
    return x<n and x*rng.random()<=1

def one(n,bins=None):
    # Reference integration of the successful area, before choosing a port.
    if bins is None:return log(n)/S
    x=np.arange(1,n)[:,None]+(np.arange(bins)+.5)/bins
    return float((1/x).sum()/(bins*S))

def mean(a,b,bins=None):
    return (one(a,bins)-one(b,bins))/2

nbr=((1,),(0,2),(1,))
def choices(i,n):
    p=one(n)/2
    return [(None,1-p*len(nbr[i]))]+[(j,p) for j in nbr[i] if p>0]

def relay(s,decisions):
    # Each edge has one baseline traveler ready at either end. One send
    # per direction at most. At first departure tag at most one pledge per
    # site. Hold the pledged unit locally until the transfer is settled.
    assert len({i for i,j in decisions})==len(decisions)
    stock=list(s)
    base={(i,j) for i in range(3) for j in nbr[i]}
    messages={k:k in decisions for k in base}
    for i,j in decisions:
        assert (i,j) in base
        stock[i]-=1
    assert min(stock)>=1 and sum(stock)+sum(messages.values())+len(base)==18
    # On receiving a pledge, skip the return unless both sides pledged.
    # Opposed pledges cancel. Restore canceled holds to free stock.
    legs={(i,j) for i,j in base if messages[i,j] or not messages[j,i]}
    assert all((i,j) in legs or (j,i) in legs for i,j in base)
    for i,j in decisions:
        if messages[j,i]:stock[i]+=1
    waiting=4-len(legs)
    assert sum(stock)+len(legs)+waiting+waiting==18
    # A silent receiver kept a carrier and gains a unit. An unreturned
    # sender replaces the missing carrier with its held pledge.
    for i,j in base:
        if (j,i) not in legs:stock[j]+=1
    assert sum(stock)==14 and min(stock)>0
    return stock,len(base)+len(legs)

def kernel():
    states=[(a,b,14-a-b) for a in range(1,13) for b in range(1,14-a)]
    pos={s:i for i,s in enumerate(states)}
    P=np.zeros((len(states),len(states)))
    moves=np.zeros(len(states))
    relay_cost=np.zeros(len(states))
    for row,s in enumerate(states):
        for choices3 in product(*(choices(i,n) for i,n in enumerate(s))):
            t=list(s);p=1;extras=0
            for i,(dest,prob) in enumerate(choices3):
                p*=prob
                if dest is not None:
                    t[i]-=1;t[dest]+=1;extras+=1
            announcements=[(i,j) for i,(j,_) in enumerate(choices3) if j is not None]
            u,cost=relay(s,announcements)
            assert t==u and 6<=cost<=8
            relay_cost[row]+=p*cost
            assert min(t)>0 and sum(t)==14
            P[row,pos[tuple(t)]]+=p
            moves[row]+=p*extras
    st=np.array(states)
    J=np.log(st[:,:-1]/st[:,1:])/(2*S)
    delta=np.column_stack((-J[:,0],J[:,0]-J[:,1],J[:,1]))
    assert np.allclose(P.sum(1),1)
    resid=np.max(abs(P@st-st-delta))
    assert resid<1e-12
    return st,P,moves,resid,relay_cost

def live():
    st,P,moves,resid,relay_cost=kernel()
    print('states, largest conditional drift error',len(P),resid)
    prob=np.all(st==[8,4,2],axis=1).astype(float)
    trips=slim=0
    print('flights, mean stocks, expected crossings including feed, expected fee, relay crossings, relay fee for twice the time')
    for t in range(1001):
        if t in (0,1,2,10,50,100,500,1000):
            print(t,*np.round(prob@st,9),round(trips,6),round(.03*trips,6),round(slim,6),round(.03*slim,6))
        slim+=prob@relay_cost
        trips+=4+prob@moves
        prob=prob@P
    # Independent event simulation. All 4 carriers return each launch
    # along their own edges. Only the two baseline ports trigger decisions.
    rng=Random(20261221)
    print('sample path with operating wallet 4.00, no reset')
    stock=[8,4,2];cost=0;count=0;carriers=4
    for tick in range(1,100):
        if 400-cost<3*7:break # pre-authorize even the maximal load
        extras=[]
        for i,n in enumerate(stock):
            port=rng.randrange(2)
            if port<len(nbr[i]) and trials(n,rng):
                extras.append((i,nbr[i][port]))
        for i,_ in extras:stock[i]-=1
        assert min(stock)>=1 and sum(stock)+len(extras)+carriers==18
        count+=carriers+len(extras);cost+=3*(carriers+len(extras))
        for _,j in extras:stock[j]+=1
        assert sum(stock)==14 and cost<=400
        if extras:print(tick,extras,stock,cost)
    print('paid rounds, crossings, cents consumed, cents left',tick-1,count,cost,400-cost)
    assert count>=4*(tick-1)
    rng=Random(20261221)
    stock=[8,4,2];cost=0;count=0
    for k in range(1,100):
        if 400-cost<24:break
        announcements=[]
        for i,n in enumerate(stock):
            port=rng.randrange(2)
            if port<len(nbr[i]) and trials(n,rng):
                announcements.append((i,nbr[i][port]))
        stock,trips=relay(stock,announcements)
        cost+=3*trips;count+=trips
    print('relay decisions, durations, trips, cents spent, last stocks',k-1,2*(k-1),count,cost,stock)
    # Check direct one-opportunity sampling without evaluating logs.
    for a,b in [(2,1),(4,2),(8,4),(5,1)]:
        total=total2=0;N=200000
        for i in range(N):
            d=int(rng.randrange(2)==0 and trials(a,rng))-int(rng.randrange(2)==0 and trials(b,rng))
            total+=d;total2+=d*d
        err=((total2/N-(total/N)**2)/N)**.5
        assert abs(total/N-mean(a,b))<6*err
        print('frozen simulation, a,b, observed, target, standard error',a,b,*np.round([total/N,mean(a,b),err],8))

if __name__=='__main__':
    for bins in (1,2,4,16,256,None):
        print('threshold bins per unit, rates 2-1 4-2 8-4 5-1, worst error through 16',
            bins,*[round(mean(a,b,bins),9) for a,b in [(2,1),(4,2),(8,4),(5,1)]],
            round(max(abs(mean(a,b,bins)-mean(a,b)) for a,b in product(range(1,17),repeat=2)),10))
    for a,b in ((2,1),(4,2),(8,4),(5,1)):
        J=mean(a,b);trips=2+(one(a)+one(b))/2
        print('split, J per duration, per individual crossing',a,b,J,J/trips)
    print('8-4-2 initial middle drift, twice the travel time at first link',mean(8,4)/2-mean(4,2))
    live()
