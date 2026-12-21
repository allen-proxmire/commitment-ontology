"""Auditing accessible output distributions for repeated draws and physical marks."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from clock import read
from local import law,models

def main():
    for n in (2,3,5,10):
        j=np.arange(n+1)
        p=np.linspace(0,1,n+1)
        B=binom.pmf(j[None,:],n,p[:,None])
        assert np.linalg.matrix_rank(B)==n+1
        single=j/n
        assert np.allclose(B@single,p)
        both=single**2
        assert np.allclose(B@both,p*p+p*(1-p)/n)
        print('n, 1 random mark P(left) at p=.5, 2 random marks P(both left) gap Z-X',
              n,.5,.25*(1-1/n))
    # count j drawn on A leaves k=3-j free; Z and X ensemble differences
    # in k order are identical to those in j order by reflection.
    z=np.array([.5,0,.5]); x=np.array([.25,.5,.25])
    for m in models:
        k,p,Q=law(4,m)
        print(m,'between beats, tick probabilities from k=1,2,3, P(X)-P(Z), gap if delayed start')
        for t in (0.,.25,1.,5.,30.):
            r=read(4,m,1.9,t)
            e=np.exp(-np.log(3)*t/p[1])
            gap=(x-z)@r
            assert np.isclose(gap,(p[1]+(2-p[1])*e)/4.)
            # Delay clock activation by t, then make the two observations one unit apart.
            later=(x-z)@expm(t*Q)@read(4,m,1.9,1.)
            assert np.isclose(later,e*((x-z)@read(4,m,1.9,1.)))
            print(t,*np.round(r,9),round(gap,9),round(later,9))
    # A location-blind test between preparations with different TOTAL retained.
    # Start at 3,3, distribute a total D equally by stipulation, do not mix
    # this control with C10 localized dents. Two beats, H=2.5 and fixed stocks.
    # The statically assigned hold is independent of the new debits here.
    for D in (0.,2.):
        k=3.-D/2
        f=k/(2.5+k)
        assert 2*k+D==6
        click=int(2*f>=1 and k>=2.)
        law_given_count=np.full(3,click)
        assert np.isclose((x-z)@law_given_count,0.)
        print('total-only control: D, free per side, 2-beat progress, tick for both',D,k,round(2*f,8),click)
    # Local disturbing measurement control. Sum all length-two branches.
    Z=[np.eye(2)[:,i] for i in range(2)]
    X=[np.array([1,s])/np.sqrt(2) for s in (-1.,1.)]
    for eta in (0.,.2,.6,1.):
        K=[np.diag(np.sqrt([(1+s*eta)/2,(1-s*eta)/2])) for s in (1,-1)]
        assert np.allclose(sum(a.T@a for a in K),np.eye(2))
        seq=[a@b for a in K for b in K]
        def outcomes(states):
            return np.mean([[np.linalg.norm(u@v)**2 for u in seq] for v in states],axis=0)
        assert np.allclose(outcomes(Z),outcomes(X))
        plus=np.array([1.,1.])/np.sqrt(2)
        rho=sum(np.outer(u@plus,u@plus) for u in seq)
        assert np.isclose(2*rho[0,1],1-eta**2)
        print('mark strength, two-read contrast, max ensemble gap',eta,
              round(2*rho[0,1],9),round(max(abs(outcomes(Z)-outcomes(X))),12))
if __name__=='__main__': main()
