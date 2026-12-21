"""Closed shared-feed web. Integer accounting in units of 1/200. No births."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def torus(n):
    assert n>=4 and n%2==0
    x=np.arange(n**3).reshape((n,)*3)
    i,j,c=[],[],[]
    for axis in range(3):
        i.extend(x.flat)
        j.extend(np.roll(x,-1,axis).flat)
        c.extend(2*axis+np.indices(x.shape)[axis].ravel()%2)
    # Each of the six colors is a perfect matching.
    return np.array(i),np.array(j),np.array(c)

def trace(mode,seed=0,n=8):
    u,v,c=torus(n)
    size=n**3
    rank=c if seed==0 else np.random.default_rng(seed).permutation(len(u))
    # Build incidence arrays ordered by a fixed retention preference at each endpoint.
    idx=np.arange(len(u))
    order=np.lexsort((np.r_[rank,rank],np.r_[u,v]))
    incident=np.r_[idx,idx][order].reshape(size,6)
    live=np.ones(len(u),bool)
    P=np.full(size,1000,dtype=int)
    R=np.zeros(size,dtype=int)
    fee=0 if mode=='pass' else 1
    rows=[]
    for t in range(2001):
        if t:
            if mode=='refund':
                P+=R
                R[:]=0
            old=live[incident]
            d=old.sum(axis=1)
            budget=P//(100+fee) if mode!='convert' else P-100*d
            assert budget.min()>=0
            if (d>budget).any():
                chosen=old & (np.cumsum(old,axis=1)<=budget[:,None])
                votes=np.bincount(incident[chosen],minlength=len(live))
                live=votes==2
            degree=live[incident].sum(axis=1)
            bill=degree*fee
            if mode=='convert':
                bill+=100*(d-degree)
            P-=bill
            R+=bill
        d=live[incident].sum(axis=1)
        spare=P-100*d
        assert spare.min()>=0 and (P+R==1000).all() and 2*live.sum()==d.sum()
        if t and live.sum()==rows[-1][1] and (spare>=200).all()==(rows[-1][4]==1) and t not in (33,34,66,1000,2000):
            continue
        a=csr_matrix((np.ones(live.sum()),(u[live],v[live])),shape=(size,size))
        num,lab=connected_components(a,directed=False)
        biggest=np.bincount(lab).max()
        # A passive test at each site asks whether any one neighbor can lend a unit
        # beyond the feed. Never sum simultaneous loans.
        can=(a+a.T)@(spare>=200).astype(int)>0
        rows.append((t,int(live.sum()),biggest/size,P.mean()/200,can.mean(),spare.mean()/200,R.mean()/200))
        if not live.any():
            break
    if mode in ('pass','refund'):
        assert live.all()
    else:
        assert not live.any()
    return np.array(rows)

def main():
    print('round edges largest_fraction mean_P eligible_probe_fraction mean_spare mean_R')
    for mode in ('pass','refund','release','convert'):
        data=trace(mode)
        print(mode)
        for row in data:
            print(*np.round(row,6))
    print('random priorities: seed first_loss first_disconnected first_below_half last_loss P_at_half P_final')
    for n in (6,8,10):
        for mode in ('release','convert'):
            table=[]
            for seed in range(1,21):
                data=trace(mode,seed,n)
                first=data[data[:,1]<3*n**3][0]
                cut=data[data[:,2]<1][0]
                half=data[data[:,2]<.5][0]
                row=[first[0],cut[0],half[0],data[-1,0],half[3],data[-1,3]]
                table.append(row)
                if n==8:
                    print(mode,seed,*np.round(row,6))
            for q in (0,.5,1):
                print('summary',n,mode,q,*np.round(np.quantile(table,q,axis=0),6))
if __name__=='__main__':
    main()
