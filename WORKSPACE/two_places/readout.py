"""Prospective tests only. Stationary ensemble snapshots and passive clock correlations."""
from math import log
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from exchange import models,law

def covariance(p,Q,obs,t):
    z=obs-p@obs
    return (p*z)@expm(Q*t)@z

def test_clocks(model):
    k,p,Q=law(4,model)
    a=log(3)
    b=-Q[1,1]
    assert np.isclose(p[1],a/(a+b))
    # A fixed held share of one amount per end. Static passive readout proxy.
    f=k/(k+1)
    minus=f-f[::-1]
    plus=f+f[::-1]
    assert np.allclose(minus,(k-2)/4)
    assert np.allclose(plus,1.25+(k==2)/12)
    rates=[]
    for x,r in ((minus,a),(plus,a+b)):
        z=x-p@x
        assert np.allclose(Q@z,-r*z)
        # Finite rectangular averages. Use disjoint windows and two positive lags.
        times=np.arange(11)*.02
        def observed(lag):
            return np.mean([covariance(p,Q,x,lag+t-s) for t in times for s in times])
        est=log(observed(.4)/observed(.8))/.4
        assert abs(est-r)<1e-11
        rates.append(est)
    assert np.isclose(rates[1]/rates[0],1/p[1])
    blind=np.full(3,.8)
    assert abs(covariance(p,Q,blind,.4))<1.e-15
    print(model,'equal fraction, mean single clock, decay minus, plus, ratio',
          *np.round([p[1],p@f,*rates,rates[1]/rates[0]],9))

def classify(size,error):
    # Independent preparations; equal prior weights, maximum likelihood on balance counts.
    k=np.arange(size+1)
    prob=np.array([law(4,m)[1][1] for m in models])
    seen=error+(1-2*error)*prob
    L=binom.logpmf(k[None,:],size,seen[:,None])
    selected=np.argmax(L,axis=0)
    assert np.allclose(np.exp(L).sum(axis=1),1)
    limits=[]
    for m in ('uniform','sender','mobile'):
        use=k[selected==models.index(m)]
        limits.append((int(use.min()),int(use.max())))
    wrong=[float(np.exp(row[selected!=i]).sum()) for i,row in enumerate(L)]
    print(size,error,'limits uniform/sender/mobile',limits,'error probabilities sender/uniform/mobile',
          *np.round(wrong,7))

def challenge(M):
    # An adversarial, post-hoc example. It adds reciprocal activity at unequal
    # interior splits. It vanishes at every split through M=4.
    k,p,Q=law(M,'sender')
    extra=np.where(2*k!=M,np.minimum(np.log(k),np.log(M-k)),0.)
    R=Q.copy()
    for i,v in enumerate(extra):
        if v:
            R[i,i]-=2*v
            R[i,i+1]+=v
            R[i,i-1]+=v
    w=np.r_[1,np.cumprod(np.diag(R,1)/np.diag(R,-1))]
    w/=w.sum()
    assert np.allclose(R@k,Q@k) and np.allclose(R[::-1,::-1],R)
    assert np.allclose(w[:,None]*R,(w[:,None]*R).T)
    if M<=4: assert np.allclose(R,Q)
    print('challenge M, same generator, central split probabilities',M,np.allclose(R,Q),
          *np.round([p[M//2-1],w[M//2-1]],9))

if __name__=='__main__':
    for m in models: test_clocks(m)
    for n in [1000,2000,4000]:
        for err in (0.,.1):
            classify(n,err)
    for m in (2,3,4,6): challenge(m)
    for m in models:
        k,p,Q=law(6,m)
        print('M=6',m,'balanced probability',round(p[2],9))
    # Shift caused by a detector gain mismatch: a little difference signal
    # enters the weaker sum channel. Noise floors and detector dynamics omitted.
    k,p,Q=law(4,'sender')
    f=k/(k+1)
    for gain in (1.,1.05,1.2):
        x,y=gain*f,f[::-1]
        r=[log(covariance(p,Q,z,.4)/covariance(p,Q,z,.8)) for z in (x-y,x+y)]
        print('relative gain',gain,'apparent ratio',round(r[1]/r[0],7))
    print('six free units, start 4 to 2. Model, forward, reverse, first toward balance, net, gross')
    for m in models:
        k,p,Q=law(6,m)
        forward,reverse=Q[3,2],Q[3,4]
        assert np.isclose(forward-reverse,log(2))
        if m=='sender': assert np.isclose(forward/(forward+reverse),2/3)
        print(m,*np.round([forward,reverse,forward/(forward+reverse),
                            forward-reverse,forward+reverse],9))
    print('individual 99% central acceptance ranges, 2000 trials and 10% known flip rate')
    for m in models:
        prob=.1+.8*law(4,m)[1][1]
        lo,hi=binom.ppf([.005,.995],2000,prob).astype(int)
        assert binom.cdf(lo-1,2000,prob)+binom.sf(hi,2000,prob)<=.01
        print(m,lo,hi)
