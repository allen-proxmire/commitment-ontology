"""Local opposing contacts. Unit durations are in the flat step's time units."""
from math import exp, expm1, sqrt
from itertools import permutations
import numpy as np
from scipy.integrate import solve_ivp

def evolve(u,F,H,a=0.125,b=None,dt=1.):
    # Exact propagation for constant contact rates. The physical rule
    # is u'=a F (1-u) - b H u, work'=u. Division is the solver's.
    b=a if b is None else b
    opened=a*F
    speed=opened+b*H
    if speed==0:
        return u,dt*u
    eq=opened/speed
    gain=-expm1(-speed*dt)
    return u+(eq-u)*gain,dt*eq+(u-eq)*gain/speed

def direct(u,F,H,a,b,dt):
    def rhs(t,y):
        # Evaluate each kind of contact separately, no total or ratio.
        return [a*F*(1-y[0])-b*H*y[0],y[0]]
    sol=solve_ivp(rhs,(0,dt),[u,0],method='DOP853',rtol=1e-12,atol=1e-14)
    assert sol.success
    return sol.y[:,-1]

def periodic(seq,a=.125,b=None,dt=1.):
    # Iteration to the attracting periodic orbit. The starting state
    # depends on the past, never on a new offer in the evolution.
    u=0.
    for _ in range(2000):
        old=u
        for F,H in seq:
            u,_=evolve(u,F,H,a,b,dt)
        if abs(old-u)<2e-15:
            break
    else:
        raise ArithmeticError('not converged')
    start=u
    area=target=error=0.
    for F,H in seq:
        old=u
        u,w=evolve(u,F,H,a,b,dt)
        area+=w
        target+=dt*F/(F+H)
        if b is None:
            error-=(u-old)/(a*(F+H))
    assert abs(u-start)<1e-12
    if b is None:
        assert abs(area-target-error)<1e-12
    T=len(seq)*dt
    return target/T,area/T,error/T

def finite_variance(F,H,n,M,a=.125):
    # A two-state gate observed at integer times in stationarity.
    # Independent replicas; input samples are correlated in time.
    f=F/(F+H)
    lam=exp(-a*(F+H))
    return f*(1-f)*(n+2*sum((n-k)*lam**k for k in range(1,n)))/M

def check():
    err=0
    for u in (0,.2,.8,1.):
        for F,H in [(0,0),(3,0),(0,5),(2,1),(4,2),(2,6),(9,3)]:
            for a,b in [(.125,.125),(.25,.1)]:
                for dt in (.1,1.,8.):
                    e=abs(direct(u,F,H,a,b,dt)-evolve(u,F,H,a,b,dt)).max()
                    err=max(e,err)
    assert err<1e-10
    print('max direct integration difference',format(err,'.3g'))
    # Independent variance check by exact propagation of probabilities
    # on (last state,total) for a single two-state gate.
    p=np.zeros((2,51))
    p[:,0]=.5
    s=(1+exp(-1))/2
    for _ in range(50):
        p=np.array([[s,1-s],[1-s,s]])@p
        p[1]=np.roll(p[1],1)
    assert abs(p.sum(axis=0)@((np.arange(51)-25)**2)-finite_variance(4,4,50,1))<1e-10

if __name__=='__main__':
    check()
    old=[(2,1),(4,2)]
    seqs=[old,old[::-1],old[:1]*3+old[1:]*3,[(1,3),(3,1)],[(1,3),(6,2)],
          [(2,6),(3,1)],[(2,6),(6,2)]]
    print('F,H offers | target, result, predicted bias')
    for seq in seqs:
        print(seq,*np.round(periodic(seq),10).tolist())
    print('equal shares 2/3, H coupling relative to F, result')
    for b in (.5,1.,2.):
        print(b,round(periodic(old,b=b*.125)[1],10))
    print('vary time in each offer for (1,3) then (6,2)')
    for dt in (.05,.25,1,4,16,64):
        print(dt,*np.round(periodic(seqs[4],dt=dt),10).tolist())
    # Hold all individual offers fixed, change their order.
    ss=sorted(set(permutations([(1,3),(3,1),(2,6),(6,2)])))
    scored=sorted((periodic(seq)[1],seq) for seq in ss)
    print('all permutations',len(ss),'min and max',scored[0],scored[-1])
    print('standard deviation of integrated samples, 4096 reads, not rounded tick count')
    for m in (1,16,256,4096):
        print(m,round(sqrt(finite_variance(4,4,4096,m)),8))
