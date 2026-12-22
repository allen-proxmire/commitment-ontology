"""Finite two-pool link. Internal events are exact between clock checks."""
from math import log, inf
from itertools import groupby, product
from rhythm import beat

def trial(k=.25,bank=40.5,phases=(.1,.3,.6,.9),n=55,delay=.15):
    f=1.5
    total=f+bank
    paid=0
    t=z=0.
    flights=[]
    states=[]
    last=None
    for b in range(n):
        due=0
        while True:
            while flights and flights[0][0]<=t+1e-11:
                last=flights[0][0]
                _,s=flights.pop(0)
                if s==1:
                    f+=1
                else:
                    bank+=1
                due+=s
            if abs(z)>=1-1e-11 and (bank if z>0 else f)>1:
                s=1 if z>0 else -1
                if s==1:
                    bank-=1
                else:
                    f-=1
                z-=s
                flights.append((t+delay,s))
                continue
            assert min(f,bank)>0 and abs(z)<=1+1e-9
            assert f+bank+len(flights)+paid/2==total
            if b<=t+1e-11:
                break
            v=k*log(bank/f)
            dt=min(b-t,flights[0][0]-t if flights else inf)
            if v and abs(z-(1 if v>0 else -1))>1e-11:
                dt=min(dt,((1 if v>0 else -1)-z)/v)
            assert dt>0
            z=max(-1.,min(1.,z+dt*v))
            t+=dt
        pre=f
        f,phases,p=beat(f,phases)
        paid+=len(p)
        assert f+bank+len(flights)+paid/2==total
        states.append((pre,bank,due,len(p),tuple(p),z,last))
    return states

def longest(rows):
    # Incoming unit since last beat, two paid now, same low stock.
    return max([sum(1 for _ in g) for v,g in groupby(rows,lambda r:r[0]==1.5 and r[2:4]==(1,2)) if v]+[0])

if __name__=='__main__':
    for k in (.20,.23,.24,.25,.26,.27,.28,.30,.35):
        r=trial(k)
        print('k, longest run, completions on first 45 beats',k,longest(r),''.join(str(z[3]) for z in r[:45]))
    for bank in (10.5,20.5,40.5,80.5):
        r=trial(bank=bank,n=100)
        print('bank, longest run, total renewals in 100 beats',bank,longest(r),sum(z[3] for z in r))
    for k in (.2,.25,.3):
        counts=[longest(trial(k,phases=p)) for p in product((.125,.375,.625,.875),repeat=4)]
        print('256 starts, k, min/mean/max longest, >=5',k,min(counts),sum(counts)/len(counts),max(counts),sum(x>=5 for x in counts))
    # Change just one clock. Observe only the free amount locally.
    a,b=[trial(phases=(x,.125,.125,.125)) for x in (.125,.875)]
    assert a[2][:4]==b[2][:4] and a[2][5]!=b[2][5]
    for r in (a,b):
        print('at t=2 pre-stock, reserve, paid, credit, next arrival',
              r[2][0],r[2][1],r[2][3],round(r[2][5],9),round(r[3][-1],9))
        stock=r[2][0]-r[2][3]/2+int(r[3][-1]<=2.36)
        _,y,p=beat(stock,[.5])
        print('t=2.36 additional clock, stock, paid, progress after',stock,len(p),round(y[0],9))
    assert b[3][-1]<2.36<a[3][-1]
