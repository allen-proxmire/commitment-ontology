"""All background links stay live. Minimize a sum of squared integer flows."""
from heapq import heappop,heappush
import numpy as np

def lattice(L):
    ids=np.arange(L**3).reshape((L,)*3)
    to=np.stack([np.roll(ids,-1,axis=i).ravel() for i in range(3)],axis=1)
    nbr=[[] for _ in range(L**3)]
    for a,row in enumerate(to.tolist()):
        for j,b in enumerate(row):
            k=3*a+j
            nbr[a].append((b,k,1));nbr[b].append((a,k,-1))
    return to,nbr

def audit(z,t,to,p,K):
    imbalance=z.reshape(-1,3).sum(axis=1)-np.bincount(to.ravel(),weights=z,minlength=len(to))
    demand=np.zeros(len(to));demand[0]=K;demand[t]=-K
    assert np.array_equal(imbalance,demand)
    # Forward and reverse marginal costs after adding the potential.
    r=2*z+(p[:,None]-p[to]).ravel()
    assert abs(r).max()<=1

def integer(L,n,to,nbr,end,save):
    sink=np.ravel_multi_index(end,(L,)*3)
    m=[0]*(3*L**3);p=[0]*(L**3)
    coords=np.indices((L,)*3).reshape(3,-1)
    radius=np.minimum(coords[1:],L-coords[1:]).sum(axis=0)
    for K in range(1,max(save)+1):
        d=[10**9]*len(p);d[0]=0;prev=[None]*len(p)
        q=[(0,0)]
        while q:
            w,u=heappop(q)
            if w!=d[u]:continue
            for v,k,s in nbr[u]:
                length=1+2*s*m[k]+p[u]-p[v]
                assert length>=0
                if w+length<d[v]:
                    d[v]=w+length;prev[v]=(u,k,s)
                    heappush(q,(d[v],v))
        p=[a+b for a,b in zip(p,d)]
        v=sink
        while v:
            v,k,s=prev[v];m[k]+=s
        if K not in save:continue
        z=np.array(m);audit(z,sink,to,np.array(p),K)
        num=z@z;total=abs(z).sum()
        assert num>=total>=n*K
        mask=abs(z.reshape(-1,3))>0
        extent=max(radius[mask.any(axis=1)].max(),radius[to[mask]].max())
        if end==(n,0,0):
            assert 2*extent<=total-n*K
            if K==1:assert num==n and extent==0
            if K<=5:assert num==K*n+2*(K-1)
        # Same nonbankable per-place allowance as in live_passage.
        weights=z*z
        incident=weights.reshape(-1,3).sum(axis=1)+np.bincount(to.ravel(),weights=weights,minlength=L**3)
        bill=.03+.125*incident/K**2
        assert abs(bill.sum()-.03*L**3-.25*num/K**2)<1.e-9
        yield K,num/K**2,total/K,int(mask.sum()),int(extent),round(float(bill.max()),8)

def real(L,n,to):
    # Periodic Green function. Ground the unused zero mode.
    x=4*np.sin(np.arange(L)*np.pi/L)**2
    spec=x[:,None,None]+x[None,:,None]+x[None,None,:];spec[0,0,0]=1.
    q=np.zeros_like(spec);q[0,0,0]=1.;q[n,0,0]=-1.
    v=np.fft.ifftn(np.fft.fftn(q)/spec).real.ravel()
    f=(v[:,None]-v[to]).ravel()
    assert abs(f@f-(v[0]-v[n*L*L]))<1e-10
    return f@f

def main():
    print('n L maintained cost_without_pair mean_field_C K integer_C total_abs_mean support max_side_distance extra_bill_at_beta_.25 peak_site_bill')
    for n in (2,3,4,6,8,10,12):
        L=2*n+4
        to,nbr=lattice(L);value=real(L,n,to)
        for K,c,trips,support,rad,peak in integer(L,n,to,nbr,(n,0,0),{1,2,3,5,10,20,40}):
            assert c+1e-10>=value
            print(n,L,3*L**3,round(.03*L**3,2),round(value,7),K,round(c,7),round(trips,6),
                  support,rad,round(.25*c,7),peak,flush=True)
    print('diagonal control: hops, cost per one route, radius from diagonal in coordinate difference, tied shortest routes')
    from math import comb
    for n in (4,8,12):
        L=2*n+4;to,nbr=lattice(L)
        K,c,*_=next(integer(L,n,to,nbr,(n//2,n//2,0),{1}))
        assert c==n
        print(n,c,n//2,comb(n,n//2))
    print('single bond with one neutral traveler each way. idle, add one, withhold one, average squared time-resolved signed background and redirected stream')
    assert sum([1,-1])==0 and sum([1,1])==2
    print(2,3,1,np.mean(np.square([1,-1])),np.mean(np.square([1,1])))
if __name__=='__main__':main()
