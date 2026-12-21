"""Local expiry after a tolerated gap. Debit endpoint activity even in the gaps."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_passage'))
from credit import best,check,rates

def solve(h,f,g):
    # In credit.py the only use of f is the maximum time between launches.
    # R=1+h remains the actual time to release.
    G=1+h*f+g
    if g<h*(1-f)-1.e-10:
        t,s=best(h,f+g/h)
    else:
        T,n=max((min(1+(i-1)*G,(2-.01*(i+i//2))/rates[1]),i)
                for i in range(1,135))
        assert T>1/rates[1]
        t=np.r_[0.,T-1-G*np.arange(n-2,-1,-1)]
        s=np.arange(n)%2
        check(t,s,h,(G-1)/h)
    gaps=np.maximum(np.diff(t)-1-h*f,0.)
    assert max(gaps)<=g+1e-8
    if G<1+h-1e-10:assert t[-1]+1<=1+1/rates[1]-(1+h-G)+1e-8
    return t,s,gaps

if __name__=='__main__':
    print('hold, credited fraction, grace, finish, flights, largest gap, total gaps, spent, launches')
    for h,f in [(.001,0.),(1.,0.),(1.,.9),(1.,.99),(2.,0.)]:
        crit=h*(1-f)
        last=0
        for g in sorted({0.,.001,.01,.05,.1,round(.999*crit,8),round(crit,8),round(crit+.01,8)}):
            t,s,gaps=solve(h,f,g)
            T=t[-1]+1
            assert T>=last-1e-8
            last=T
            print(h,f,g,round(T,8),len(s),*np.round([max(gaps),sum(gaps),T*sum(rates)+.03*len(s)],8),
                  ' '.join(f'{x:.6f}' for x in t))
