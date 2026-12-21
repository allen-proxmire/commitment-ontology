"""Discrete local opportunities. Exact rational checks and an independent simulation."""
from fractions import Fraction as F
from math import log,log1p
import numpy as np

def partial(j,b):
    # j movable participants and one protected participant; repeat on protected.
    return sum(F(1,k*(j+1)**k) for k in range(1,b+1))

def targets(u):
    w=[0.,1.]
    for n in range(2,6): w.append(w[-1]/u[n])
    def middle(m):
        return w[m//2]**2/sum(w[i]*w[m-i] for i in range(1,m))
    return np.array([u[3]/u[2],(u[4]-u[2])/u[2],u[4]/(u[4]+u[2]),middle(4),middle(6)])
def collect(inc):
    return np.r_[0.,0.,np.cumsum(inc)]

def main():
    exact=collect([log1p(1/j) for j in range(1,6)])
    t=targets(exact)
    assert np.allclose(t[2:],[2/3,.442114109,.306037942])
    print('attempt clock. limit, u3/u2, J42/J21, richer first, P22, P33, max abs rate error n<=6, bound')
    for b in (1,2,4,8,12,16,32):
        u=collect([float(partial(j,b)) for j in range(1,6)])
        err=max(abs(exact-u))
        bound=sum(F(1,(b+1)*j*(j+1)**b) for j in range(1,6))
        assert err<=float(bound)+2e-15
        print(b,*np.round(targets(u),10),'%.7g'%err,'%.7g'%float(bound))
    print('uncapped',*np.round(t,10))
    j=np.arange(1.,6.)
    print('no time lottery',*np.round(targets(collect(1/j)),9))
    print('one draw per round per slot (throughput with fixed stock)',
          *np.round(targets(collect(j/(j+1)*np.log1p(1/j)))[:2],9))
    # Other contender sets admitted by the same stock and exchange symmetry.
    print('all send independently',*np.round(targets(collect(np.ones(5))),9))
    print('all compete at once (one accepted total if n>1)',*np.round(targets(collect([1,0,0,0,0])),9))
    for n in (2,3,4,6,16,32):
        assert abs(sum(log1p(1/j) for j in range(1,n))-log(n))<1e-13
        # Harmonic records from all permutations of eligible rank labels,
        # obtained recursively by choosing a uniformly smaller number.
        d=[F(0),F(0)]
        for r in range(2,n+1): d.append(1+sum(d[1:])/F(r-1))
        assert d[n]==sum(F(1,i) for i in range(1,n))
        print('stock, expected sequential elimination count, target',n,round(float(d[n]),9),round(log(n),9))
    # Each proposer assigned an independent fresh uniform rank per attempt.
    # Count the number of draws explicitly, with no call to a logarithm in the rule.
    rng=np.random.default_rng(20261221)
    N=400000
    for n in (2,3,4,6):
        ranks=rng.integers(1,n,N)
        draws=np.zeros(N,dtype=int)
        picks=np.zeros_like(draws)
        left=np.arange(N)
        while left.size:
            draws[left]+=1
            picks[left]=rng.integers(0,ranks[left]+1)
            left=left[picks[left]==0]
        accepted=(picks==1)&(rng.integers(0,draws)==0)
        rate=(n-1)*accepted.mean()
        se=(n-1)*np.sqrt(accepted.mean()*(1-accepted.mean())/N)
        assert abs(rate-log(n))<6*se
        print('trial n, average draws, largest draws, rate, SE, target',n,round(draws.mean(),7),
              draws.max(),round(rate,7),round(se,8),round(log(n),7))

if __name__=='__main__': main()
