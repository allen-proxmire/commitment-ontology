"""Local admissions and finite common-rescaling constraints."""
from math import log
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,diags

def bounds(n):
    # Variables u(1)..u(n), with u(1)=0 and u(2)=1.
    entries=[]
    for a in range(2,int(n**.5)+1):
        for b in range(a,n//a+1):
            entries.append((a,b,a*b))
    rows=np.repeat(np.arange(len(entries)),3)
    cols=np.array(entries,dtype=int).ravel()-1
    A=coo_matrix((np.tile([1.,1.,-1.],len(entries)),(rows,cols)),shape=(len(entries),n))
    B=diags([1.,-1.],[0,1],shape=(n-1,n))
    c=np.zeros(n); c[2]=1
    def solve(sign):
        r=linprog(sign*c,A_ub=B,b_ub=np.zeros(n-1),A_eq=A,b_eq=np.zeros(len(entries)),
                  bounds=[(0,0),(1,1)]+[(0,None)]*(n-2),method='highs')
        assert r.success and np.max(abs(A@r.x))<1.e-7 and max(B@r.x)<1.e-7
        return r.x
    lo,hi=solve(1),solve(-1)
    assert lo[2]-1.e-7<=log(3)/log(2)<=hi[2]+1.e-7
    return lo[2],hi[2]

def summary(u):
    # The scale here is common within each model and cancels from all columns.
    w=np.r_[1.,1./np.cumprod(u[2:7])]
    def balance(M):
        p=w[:M-1]*w[:M-1][::-1]
        return p[M//2-1]/p.sum()
    return [u[3]/u[2],(u[4]-u[2])/u[2],u[4]/(u[4]+u[2]),balance(4),balance(6)]

def main():
    print('maximum amount | low and high u(3) in units of u(2)')
    for n in (4,5,6,8,12,16,32,64,128,256,512):
        print(n,*np.round(bounds(n),10))
    j=np.arange(1,1025,dtype=float)
    rules={'independent':np.ones_like(j),'rank':1/j,'midpoint':1/(j+.5),
           'uniform':[quad(lambda x:1/(r+x),0.,1.)[0] for r in j],
           'biased':[quad(lambda x:2*x/(r+x),0.,1.)[0] for r in j]}
    print('rule | u(3)/u(2), J(4,2)/J(2,1), P(4 sends first), P(2-2), P(3-3)')
    for name,inc in rules.items():
        u=np.r_[0.,0.,np.cumsum(inc)]
        if name=='uniform':
            assert max(abs(u[1:]-np.log(np.arange(1,len(u)))))<1e-12
            assert np.allclose(summary(u)[2:],[2/3,.442114109,.306037942])
        print(name,*np.round(summary(u),9))
        print('  unscaled J(2s,s) for s=1,2,10,100,500',
              *np.round([u[2*s]-u[s] for s in (1,2,10,100,500)],9))
    # Follow-up. Resolve a slot by repeated equal binary subdivisions.
    # A fixed depth uses the center of each subslot, taken with equal probability.
    print('bits, u(2), u(3)/u(2), J(4,2)/J(2,1), first hop, equilibrium M4 and M6')
    for depth in (0,1,2,4,8,12):
        U=(np.arange(2**depth)+.5)/2**depth
        extra=[np.mean(1/(r+U)) for r in range(1,7)]
        u=np.r_[0.,0.,np.cumsum(extra)]
        assert np.isclose(u[4]-u[2],sum(1/(np.arange(2**(depth+1))+.5+2**(depth+1))))
        print(depth,*np.round([u[2],*summary(u)],10))
    # For one redistribution of ranks, each extra slot has its own independent
    # trial stream. Only a single unit moves on each accepted attempt.
    rng=np.random.default_rng(8556)
    for n in (2,3,4,8):
        ranks=rng.integers(1,n,500000)
        x=rng.random(len(ranks))
        # Minimum exponential time of other contenders has rate rank-1+x.
        ok=rng.exponential(size=len(ranks)) < rng.exponential(1/(ranks-1+x))
        rate=(n-1)*ok.mean()
        se=(n-1)*np.sqrt(ok.mean()*(1-ok.mean())/len(ok))
        assert abs(rate-log(n))<6*se
        print('race simulation: n, rate, standard error, target',n,*np.round([rate,se,log(n)],7))

if __name__=='__main__': main()
