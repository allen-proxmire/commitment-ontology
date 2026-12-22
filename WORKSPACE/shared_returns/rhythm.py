"""One pool, identical simultaneous samples, whole requests and half returns."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import floor
import numpy as np

def beat(f,x,turn=0,third=False):
    g=f/(1+f)
    y=[v+g if v<1 else v for v in x]
    paid=[]
    if third and f>=1:
        f-=Q(1,2)
        paid.append(-1)
    for i in range(len(x)):
        j=(turn+i)%len(x)
        if y[j]>=1 and f>=1:
            y[j]-=1
            f-=Q(1,2)
            paid.append(j)
    return f,y,tuple(paid)

def run(x,f,n,packets,rotate=False,interrupt=()):
    initial=f
    total=income=0
    states=[]
    for t in range(n):
        pre=f
        f,x,p=beat(f,x,t if rotate else 0,t in interrupt)
        total+=len(p)
        assert f+Q(total,2)==initial+income and f>=Q(1,2)
        assert all(0<=v<2 for v in x)
        states.append((pre,tuple(x),p))
        q=packets[t%len(packets)]
        f+=q
        income+=q
    return states

def first_lock(rows,q):
    # One more payment would require at least an additional half-unit.
    return next((i+1 for i,(f,x,p) in enumerate(rows)
                 if floor(2*f)-1==q and len(p)==q and -1 not in p),None)

def grid4():
    # Midpoints in 20 bins, exact integer scale for F = 1.5, 2, 2.5.
    phases=np.indices((20,)*4,dtype=np.int16).reshape(4,-1)
    unit=840
    a=(2*phases+1)*(unit//40)
    size=a.shape[1]
    # f2 is twice the free pool. Use rational lattice with all encountered
    # denominators. F can initially rise to 2.5, then never higher.
    f2=np.full(size,3,dtype=np.int16)
    locks=np.zeros(size,dtype=int)
    history=[]
    service=np.zeros_like(a)
    for i in range(32):
        assert f2.min()>=3 and f2.max()<=5
        assert (unit*f2.astype(int)%(2+f2)==0).all()
        a+=np.where(a<unit,unit*f2.astype(int)//(2+f2),0).astype(np.int16)
        cap=f2-1
        m=0*f2
        for j in range(4):
            yes=(a[j]>=unit)&(m<cap)
            a[j]-=unit*yes
            service[j]+=yes
            m+=yes
        hit=(m==2)&(f2==3)
        assert hit[locks>0].all()
        locks[(locks==0)&hit]=i+1
        history.append(m.copy())
        f2+=2-m
        assert (f2+service.sum(axis=0)==3+2*(i+1)).all()
    assert min(locks)>0
    print('4 clocks, 20^4 midpoint grid, lock beat histogram',sorted(Counter(locks.tolist()).items()))
    print('32 beats, mean completions by priority rank',service.mean(axis=1).round(6).tolist())
    return np.array(history)

def main():
    half=Q(1,2)
    hist=Counter()
    for i,j in product(range(20),repeat=2):
        x=[Q(2*i+1,40),Q(2*j+1,40)]
        z=run(x,Q(1),24,[half])
        k=first_lock(z,1)
        assert k and k<=11
        p=[v[2] for v in z[k-1:]]
        assert all(len(w)==1 for w in p)
        assert all(a!=b for a,b in zip(p,p[1:]))
        hist[k]+=1
    print('2 clocks, 20^2 midpoint grid, first alternating beat',sorted(hist.items()))
    history=grid4()
    for n,f,packets in [(2,Q(1),[half]),(2,Q(1),[1,0]),(3,Q(2),[1]),(4,Q(3,2),[1])]:
        z=run([Q(1,10)]*n,f,32,packets)
        print(n,'clocks, feed',*[float(p) for p in packets], 'identical 0.1 starts, completions',
              ''.join(str(len(p)) for _,_,p in z))
    # Exact spot checks of the vectorized grid.
    for k in (0,1,178,1337,52109,99999,159999):
        x=[Q(2*i+1,40) for i in np.unravel_index(k,(20,)*4)]
        z=run(x,Q(3,2),32,[1])
        assert list(history[:,k])==[len(t[2]) for t in z]
    for f in map(Q,['1.5','1.75','2','4','8']):
        for rotating in (False,True):
            peak=0
            for v in product([Q(0),Q(1,3),Q(5,6)],repeat=4):
                z=run(v,f,60,[1],rotating)
                k=first_lock(z,2)
                assert k and all(len(p)==2 for _,_,p in z[k-1:])
                peak=max(k,peak)
            print('initial, rotate priority, last lock among 81 starts',float(f),rotating,peak)
    # Insert one unscheduled, already due rival at beat 21.
    for p in [False,True]:
        z=run([Q(1,10)]*4,Q(3,2),48,[1],p,(20,))
        print('rotating',p,'beat 21 extra claim, winners 20..25',[w for _,_,w in z[19:25]])
        assert all(len(w)==2 for _,_,w in z[19:])

if __name__=='__main__':
    main()
