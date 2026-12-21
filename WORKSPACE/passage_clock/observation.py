"""Three observation protocols on a single fair-stop process from cadence.py."""
from cadence import S,law
import numpy as np

def move(M,t):
    # Conditional on a proposal ending on its t-th neutral passage.
    def grant(n): return sum((2/(j+1))**t for j in range(1,n))/(2*S*t)
    L=np.array([grant(k) for k in range(1,M)])
    R=L[::-1]
    P=np.diag(1-L-R)+np.diag(L[1:],-1)+np.diag(R[:-1],1)
    assert P.min()>=0 and np.allclose(P.sum(axis=1),1)
    return P

def audit(M):
    k,pi,Q=law(M,'sender')
    center=M//2-1
    T=np.eye(M-1)+Q/(2*S)
    kernels=[move(M,n)*2.**(-n) for n in range(1,161)]
    assert np.allclose(sum(kernels),T,atol=1.e-13,rtol=0)
    assert np.allclose(pi@T,pi)
    observed=pi*(-np.diag(Q));observed/=sum(observed)
    jump=Q/(-np.diag(Q))[:,None]+np.eye(len(k))
    assert np.allclose(observed@jump,observed)
    print('M, equilibrium balance at passages and after accepted changes',M,
          round(pi[center],9),round(observed[center],9))
    # Start immediately after leaving the middle, one step to the right by symmetry.
    # If still unbalanced, the chance that the first return is the next event.
    prob=np.zeros(len(k));prob[center+1]=1
    fresh=[prob]; prop=prob.copy(); survival=1.
    print('elapsed count, conditional chance to return at next passage or next completed proposal')
    for t in range(1,121):
        arrival=sum(v@kernels[t-1-i] for i,v in enumerate(fresh))
        hit=arrival[center]
        phit=prop@T[:,center]
        if t in (1,2,3,4,5,10,20,50,100):
            print(t-1,round(hit/survival,9),round(phit/sum(prop),9))
        if M==4: assert np.isclose(phit/sum(prop),np.log(3)/(2*S))
        arrival[center]=0; fresh.append(arrival)
        survival-=hit
        prop=prop@T;prop[center]=0
        # The unfinished portion of an ongoing trial may be in any live state.
        check=sum(v.sum()*2.**(i-t) for i,v in enumerate(fresh))
        assert abs(survival-check)<1.e-12

def main():
    for M in (4,6): audit(M)
    print('duration, net per completed attempt from 2-1 and 4-2 conditional on duration, ratio')
    for t in (1,2,3,4,8):
        a=(move(3,t)[1,0])
        b=move(6,t)[3,2]-move(6,t)[3,4]
        assert np.isclose(b/a,(2/3)**t+(.5)**t)
        print(t,*np.round([a,b,b/a],9))
if __name__=='__main__': main()
