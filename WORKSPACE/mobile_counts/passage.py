"""Measure receipts, return, currents and cash on the same trips. Integer cents."""
from collections import Counter
from itertools import pairwise
from math import ceil,sqrt
import numpy as np

def route(n,k,p):
    w=ceil(sqrt(k))
    a,b=divmod(p,w)
    def coord(r):
        return [r,((r+1)*(2*a+1))//(2*w),((r+1)*(2*b+1))//(2*w)]
    v=coord(0);half=[tuple(v)]
    for r in range(n//2):
        goal=coord(r+1)
        for axis in (1,2,0):
            if v[axis]!=goal[axis]:
                v[axis]+=1;half.append(tuple(v))
        assert v==goal
    path=half+[(n-x,y,z) for x,y,z in reversed(half[:-1])]
    assert len(set(path))==len(path) and n<=len(path)-1<=3*n
    return path

def run(n,mode):
    # A direct first return times the pilot. Keep it separate from repeat batches.
    pilot=2*n+1
    k=min(pilot,8) if mode=='eight' else pilot
    paths=[route(n,k,p) if mode!='line' else [(x,0,0) for x in range(n+1)] for p in range(k)]
    length=np.array([len(x)-1 for x in paths])
    departure=np.arange(k);arrival=departure+length;home=arrival+1+length
    T=int(home.max())
    busy=np.zeros(T,int);flying=np.zeros(T,int)
    pay=np.zeros((4,T),int)
    local=Counter();out=Counter();total=Counter();window=Counter();lanes=Counter()
    for path,d,a,h in zip(paths,departure,arrival,home):
        busy[d:h]+=1;flying[d:a]+=1;flying[a+1:h]+=1
        last=None;bill=0
        for rev in (False,True):
            part=0
            for t,(x,y) in enumerate(pairwise(path[::-1] if rev else path),int(a+1 if rev else d)):
                heading=tuple(j-i for i,j in zip(x,y))
                assert sum(map(abs,heading))==1
                turn=int(last is not None and last!=heading);last=heading
                local[x]+=2+turn;local[y]+=1
                part+=3+turn;pay[0,t]+=3+turn
                edge=min(x,y),max(x,y)
                sign=1 if x<y else -1
                lanes[t,edge]+=1
                if not rev:out[edge]+=sign
                total[edge]+=sign
                window[t//5,edge]+=sign
            pay[2,(h if rev else a)-1]+=part;bill+=part
        pay[3,h-1]+=bill
    for t in range(0,T,5):
        last=min(t+5,T)-1
        pay[1,last]=sum(pay[0,t:last+1])
    assert not any(total.values()) and busy.max()<=k
    assert flying.sum()==2*length.sum() and busy.sum()==flying.sum()+k
    assert sum(lanes.values())==flying.sum()
    assert sum(abs(x) for x in out.values())==length.sum()
    bill=sum(local.values())
    assert (pay.sum(axis=1)==bill).all()
    owed=pay[0].cumsum()-pay.cumsum(axis=1)
    assert owed.min()>=0
    L=2*n+4
    idle=3*L**3*T
    gross=idle+bill
    assert gross-idle==bill>=6*n*k+k
    assert bill<=8*int(length.sum()) and bill<=4*k*T
    energy=sum(x*x for x in out.values())
    assert energy>=n*k
    # Time-weighted squared net current. Include the short final window.
    short=sum(v*v/min(5,T-5*j) for (j,_),v in window.items())/T
    # Overlay batches every k ticks. Starts then occur exactly once per tick.
    cycle=np.bincount(np.arange(T)%k,weights=busy,minlength=k).astype(int)
    assert cycle.sum()==busy.sum() and cycle.min()>=pilot
    if mode=="line":assert np.all(cycle==pilot)
    return (n,mode,k,T,int(flying.max()),round(flying.mean(),6),round(busy.mean(),6),
            max(lanes.values()),int(flying.sum()),int(bill-3*flying.sum()),idle,
            *np.round([k/T,energy/k**2,energy/T**2,short,bill/(100*k),bill/(100*T),
                       max(local.values())/100,*owed.max(axis=1)[1:]/100],7),
            pilot,(6*n+1)/100,int(cycle.max()),round(cycle.mean(),6))

if __name__=='__main__':
    print('distance mode departures ticks peak_flight mean_flight mean_busy peak_edge hops turns idle_cents rate outward_normalized outward_time net_five per_trip per_tick peak_site debt_five debt_receipt debt_return pilot_ticks pilot_fee pool_one_per_tick mean_busy_one_per_tick')
    for n in [2,4,8,16,32,64,128,256]:
        for mode in ['eight','ample','line']:
            print(*run(n,mode),flush=True)
