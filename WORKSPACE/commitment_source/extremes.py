"""Stress tests for the retained slow odd modes. No new rate parameters."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'two_places'))
from exchange import law,models
import numpy as np
from scipy.linalg import eigh_tridiagonal,expm
from scipy.optimize import linprog,minimize_scalar

def summarize(m,M=32):
    k,p,Q=law(M,m)
    x=k-M/2; s=np.sqrt(p)
    rates,V=eigh_tridiagonal(-Q.diagonal(),-np.sqrt(np.diag(Q,1)*np.diag(Q,-1)))
    modes=V[:,[1,3]]/s[:,None]
    modes=(modes-modes[::-1,:])/2 # exact reflection symmetry
    modes/=np.max(abs(modes),axis=0)
    assert np.allclose(Q@modes,-rates[[1,3]]*modes,atol=1.e-10)
    b=(modes.T@(p*x))/((modes**2).T@p)
    def reduced(t): return modes@(b*np.exp(-rates[[1,3]]*t))
    err=x-reduced(0.)
    rms=lambda w:100*np.sqrt(w@(err**2)/(w@(x**2)))
    print(m,'two-mode error percent at t=0, equilibrium, uniform, worst abs in units, split',
          *np.round([rms(p),rms(np.ones(len(k))),max(abs(err)),k[abs(err).argmax()]],8))
    for i in (15,12,8,4,2,1):
        print('A, equilibrium probability, absolute error in units, current error units per time',
              i,'%.5g'%p[i-1],*np.round([abs(err[i-1]),abs((Q@err)[i-1])],8))
    # Reflection allows an optimal pair of arbitrary ensembles for this linear objective
    # to be replaced by one ensemble and its mirror with all three odd means zero.
    W=np.vstack([np.ones(len(x)),x,modes.T])
    def solve(y):
        r=linprog(-y,A_eq=W,b_eq=[1,0,0,0],method='highs',
                  options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        assert r.success
        v=r.x
        assert max(abs(W@(v-v[::-1])))<1.e-9 and min(v)>=-1e-12
        return v
    y=Q@x
    v=solve(y)
    diff=v-v[::-1]
    print('mirror preparations matching mean and both modes. first weights',
          [(int(a),round(float(w),11)) for a,w in zip(k,v) if w>1.e-10])
    print('initial means',v@k,v[::-1]@k,'maximum initial gap in derivative',diff@y)
    def gap(t): return float(diff@expm(t*Q)@x)
    # The current-optimized preparations are kept fixed for these time samples.
    peak=minimize_scalar(lambda t:-gap(t),bounds=(0.,20.),method='bounded')
    print('peak in searched interval t, gap',round(peak.x,8),round(-peak.fun,8))
    print('t, same-preparation gap, reoptimized maximum gap, initial-extreme prediction error')
    for t in (0.,.1,.25,.5,1.,2.,5.,10.,20.,50.):
        y=expm(t*Q)@x
        z=solve(y)
        best=(z-z[::-1])@y
        assert abs(gap(t))<=best+1.e-8
        assert abs(diff@reduced(t))<1.e-8
        print(t,*np.round([gap(t),best,abs((y-reduced(t))[0])],9))
    return m,k,x,Q,v,err,p

if __name__=='__main__':
    for m in models: summarize(m)
