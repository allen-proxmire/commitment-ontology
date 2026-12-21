"""A repeat can set a duration without fixing a number of field routes."""
from collections import Counter
from fractions import Fraction as F
from math import floor
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'arrival_order'))
from field import lattice,integer

def live(lines):
    data=np.array([list(map(int,line.split()[1:])) for line in lines if line.startswith('T ')])
    t,net,send,back,total=data.T
    assert len(net)==65536 and np.all(t==np.arange(len(t)))
    assert np.array_equal(net,send-back)
    a=8-net.cumsum()
    assert a.min()>=1 and a.max()<=12
    print('live chain first link, per three-flight decision: gross proposals, unmatched, extra lane cost, withheld return cost change')
    print(*np.round([(send+back).mean(),abs(net).mean(),.03*(send+back).mean(),-.03*abs(net).mean()],9))
    print('decisions per window, fraction with no net transport, mean squared window current, largest absolute stock shift')
    for k in [1,2,4,8,16,64,256,1024,4096,16384]:
        sums=net.reshape(-1,k).sum(1)
        assert abs(sums).max()<=11
        print(k,round(float(np.mean(sums==0)),8),round(float(np.mean((sums/k)**2)),11),max(abs(sums)))

def counts(z,phase,M):
    return [floor((j+1)*z+phase)-floor(j*z+phase) for j in range(M)]

def clock():
    print('dimensionless rest rate, h, duration, launch counts fixed hop, launch counts stretched hop')
    for rate,h in [(F(1,5),0),(F(1,5),F(1,2)),(F(2,5),0),(F(2),0)]:
        T=1/(rate*(1-h))
        a=counts(T,F(1,7),10);b=counts(T*(1-h),F(1,7),10)
        print(rate,h,T,*a,'|',*b)
        assert abs(sum(a)-10*T)<1 and abs(sum(b)-10/rate)<1

def rails(n=12):
    # One departure each tick. Five distinct routes in cyclic order.
    # Every edge gets one traversal each five ticks with travel delays.
    times=[]; source=[];sink=[]
    for r in range(5):
        length=n+2*(r>0)
        times.extend((r+j)%5 for j in range(length))
        source.append(r);sink.append((r+length)%5)
    print('five fixed routes, n=12, interval, squared mean cost, windows failing internal conservation, gross traversals per time')
    for k in [1,2,3,4,5,6,10,12,20,40]:
        loads=[];bad=[]
        for start in range(5):
            flow=np.array([sum((t-start)%5==i%5 for i in range(k)) for t in times])
            loads.append(flow)
            bad.append(any(np.ptp(seg)>0 for seg in np.split(flow,[n+i*(n+2) for i in range(4)])))
        q,r=divmod(k,5)
        value=float(np.mean(np.sum((np.array(loads)/k)**2,axis=1)))
        assert abs(value-(5*n+8)*(q*q+(2*q+1)*r/5)/k**2)<1e-10
        assert np.allclose(np.sum(loads,axis=0),k)
        print(k,round(value,8),sum(bad),np.mean(np.sum(loads,axis=1))/k)

def fan(n,K):
    # Deterministic constructive check. Build K paths by placing points in a
    # near-square mesh. The general existence proof in the note uses averaging.
    w=int(np.ceil(np.sqrt(K)))
    edge=Counter()
    for p in range(K):
        a,b=divmod(p,w)
        coord=lambda j:[j,((j+1)*(2*a+1))//(2*w),((j+1)*(2*b+1))//(2*w)]
        v=coord(0);side=[tuple(v)]
        for r in range(n//2):
            goal=coord(r+1)
            for axis in (1,2,0):
                if v[axis]!=goal[axis]:
                    v[axis]+=1;side.append(tuple(v))
            assert v==goal
        other=[(n-x,y,z) for x,y,z in reversed(side)]
        path=side+other[int(n%2==0):]
        assert len(path)-1<=3*n and len(path)==len(set(path))
        for a0,b0 in zip(path,path[1:]):
            assert sum(abs(s-t) for s,t in zip(a0,b0))==1
            edge[tuple(sorted((a0,b0)))]+=1
    return sum(v*v for v in edge.values())/K**2

if __name__=='__main__':
    clock();rails()
    print('axis n, exact minimum K=5, K=n, K=2n, trial path cost at K=n')
    for n in (2,4,6,8,10,12):
        L=2*n+4;to,nbr=lattice(L)
        c={k:v for k,v,*_ in integer(L,n,to,nbr,(n,0,0),{5,n,2*n})}
        assert n/n<=c[n]<=fan(n,n)+1.e-9
        print(n,*np.round([c[5],c[n],c[2*n],fan(n,n)],7))
    print('axis n, K=5 exact, K=n constructive upper bound only')
    for n in (16,32,64,128,256):
        print(n,round(n/5+.32,5),round(fan(n,n),6))
