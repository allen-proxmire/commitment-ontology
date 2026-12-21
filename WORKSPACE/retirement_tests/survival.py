"""A conditional identifiability test. One unit-rate attempt per sample.
Compare stochastic completions of the same P1 conditional mean on a two-site link."""
from math import log
import numpy as np

def transition(p):
    # States indexed by amount of A. B has 3-A. At A=0 or 3 an unfed edge
    # has been removed and there are no ordinary hops. Neither site is erased.
    T=np.eye(4)
    for a in (1,2):
        b=3-a
        down,up=(p,p+log(2)) if a==1 else (p+log(2),p)
        T[a]=0.
        T[a,a-1:a+2]=[down,1-down-up,up]
        assert abs(T[a]@(a-np.arange(4))-log(a/b))<1e-14
        assert abs(T[a]@(a-np.arange(4))**2-(log(2)+2*p))<1e-14
    assert T.min()>-1.e-14 and np.allclose(T.sum(axis=1),1)
    return T

def main():
    print('p, conditional gross hop chance, variance, mean attempts to lose link, survival at 1 5 10 20 50')
    for p in (0.,.01,.05,.1,(1-log(2))/2):
        T=transition(p)
        u=np.array([0,1,0,0.])
        vals=[]
        for k in (1,5,10,20,50):
            v=u@np.linalg.matrix_power(T,k)
            assert abs(v@[0,1,2,3]+v@[3,2,1,0]-3)<1e-12
            survival=v[1]+v[2]
            assert abs(survival-(1-p)**k)<1e-13
            vals.append(survival)
        print(*np.round([p,log(2)+2*p,log(2)+2*p-log(2)**2,1/p if p else np.inf,*vals],9))
    # Fluctuation measurement recovers p; the mean alone does not.
    # A positive transition into an absorbing state has no reverse on this state space.
    assert transition(.05)[1,0]>0 and transition(.05)[0,1]==0
if __name__=='__main__':
    main()
