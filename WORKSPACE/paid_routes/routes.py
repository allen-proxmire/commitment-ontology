"""Paid routes, local depletion and shunt controls. Times and stocks in model units."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'network_feed'))
from network import energy
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve

def cube(L):
    X=np.arange(L**3).reshape((L,)*3)
    return np.tile(X.ravel(),3),np.concatenate([np.roll(X,-1,axis=j).ravel() for j in range(3)])
def field(N,a,b,s,t):
    A=coo_matrix((np.ones(len(a)),(a,b)),shape=(N,N)).tocsr()
    A=A+A.T
    _,part=connected_components(A,directed=False)
    if part[s]!=part[t]:return None
    q=np.zeros(N);q[s]=1;q[t]=-1
    v=np.zeros(N); use=(part==part[s]);use[t]=False
    L=diags(np.array(A.sum(axis=1)).ravel())-A
    v[use]=spsolve(L[use,:][:,use],q[use])
    I=v[a]-v[b];c=I@I
    assert np.max(abs(L@v-q))<1e-9 and abs(c-v[s])<1e-9
    return I,c

def run(L,n,mode,seed,beta=.25,kappa=0,trace=None):
    # Every active edge reserves .5 per incident site and is billed each round.
    a,b=cube(L)
    N=L**3;target=n*L*L
    free=np.full(N,2.); paid=0.;rnd=np.random.default_rng(seed)
    # Stable random priorities for equal demands. Each site retires at most
    # one edge per solve, then all flows and all bills are recomputed.
    priority=rnd.random(len(a))
    last=0; peak=0.; touched=0; ans=None; active_edges=len(a); funded_c=0.; support=peak_flow=0
    while True:
        assert min(free)>-1e-9 and abs(free.sum()+len(a)+paid-5*N)<1e-7
        if ans is None:ans=field(N,a,b,0,target)
        if ans is None:break
        I,c=ans
        if last==0:base=c
        assert c>=peak-1.e-9
        peak=c
        bill=np.bincount(np.r_[a,b],np.tile((.01+beta*I**2)/2,2),minlength=N)
        short=np.flatnonzero(bill>free+1.e-10)
        if len(short):
            drop=set()
            for i in short:
                j=np.flatnonzero((a==i)|(b==i))
                values=priority[j]*1.e-9
                if mode=='keep':values+=abs(I[j])
                if mode=='shed':values-=abs(I[j])
                drop.add(j[np.argmin(values)])
            use=np.ones(len(a),dtype=bool);use[list(drop)]=False
            free+=.5*np.bincount(np.r_[a[~use],b[~use]],minlength=N)
            a=a[use];b=b[use];priority=priority[use]
            touched+=1;ans=None
            continue
        active_edges=len(a);funded_c=c
        support=np.count_nonzero(abs(I)>1e-8);peak_flow=np.max(abs(I))
        if trace is not None:trace.append((last+1,len(a),support,c))
        free-=bill;paid+=sum(bill);last+=1
        if kappa:
            # Finite-step ratio-flow control, reduced collectively to keep stocks positive.
            cur=kappa*np.log(np.maximum(free[a],1e-10)/np.maximum(free[b],1e-10))
            delta=np.bincount(np.r_[b,a],np.r_[cur,-cur],minlength=N)
            mask=delta<0
            if mask.any():
                scale=min(1.,float(np.min(.5*np.maximum(0,free[mask])/(-delta[mask]))))
                free+=scale*delta
    return last,len(a)/(3*N),base,funded_c,1-paid/(5*N),touched,active_edges/(3*N),support,peak_flow

def bound():
    print('tight routes: n, reserve ratio, actual edges, cost, bound')
    for size in (3,4,5,6,9,11,15):
        lengths=[(size+i)//3 for i in range(3)]
        pts={}
        def idx(q):return pts.setdefault(tuple(q),len(pts))
        paths=[]
        for offset in range(3):
            u=[0,0,0];curr=idx(u);path=[]
            for h in range(3):
                axis=(offset+h)%3
                for _ in range(lengths[axis]):
                    u[axis]+=1
                    j=idx(u);path.append((curr,j));curr=j
            paths.extend(path)
            a,b=np.array(paths).T;n=size
            assert len(set(paths))==len(paths)
            _,c=field(len(pts),a,b,0,curr)
            assert abs(c-n*n/len(a))<1.e-10
            print(n,offset+1,len(a),round(c,7),n*n/len(a))
    print('integer minimizers over all n by cut capacity, upper-state energy')
    for w in (1,2,3):
        f=lambda n:energy(n,n/w)[1]
        n=min(range(3,201),key=f)
        # For n>200, upper state >= g0*n/w owing to R=1, K=0.
        assert 2*np.pi/137*201/w>f(n)
        print(w,n,f(n))
    for q in (.1,.25,.75,2.):
        w=min(range(1,100),key=lambda j:1/j+q*j)
        print('relative rent, best width, cost per hop',q,w,1/w+q*w)
def main():
    bound()
    print('torus size, distance, usage scale, redistribution, rule, median paid rounds, fraction links still open, initial and last paid resistance, unspent fraction, retirement batches, last paid link fraction, links carrying flux above 1e-8, peak absolute flux on last paid round, lifetime range')
    for mode in ('keep','random','shed'):
        log=[]
        run(8,3,mode,0,trace=log)
        print('seed zero changes in paid flow, round/active/carrying/cost',mode)
        for j,(t,e,f,c) in enumerate(log):
            if not j or log[j-1][1:3]!=(e,f):print(t,e,f,round(c,6))
    for L,n,beta,kappa in [(8,3,.25,0),(8,3,.25,.005),(8,3,.05,0),(10,4,.25,0),(8,3,0.,0.)]:
        for mode in ('keep','random','shed'):
            rows=np.array([run(L,n,mode,j,beta,kappa) for j in range(8)])
            print(L,n,beta,kappa,mode,*np.round(np.median(rows,axis=0),6),min(rows[:,0]),max(rows[:,0]),flush=True)
if __name__=='__main__':main()
