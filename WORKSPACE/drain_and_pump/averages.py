"""Mean P1 pressure, clock proxy and a load which responds to the flow."""
from math import log,sqrt
from scipy.integrate import solve_ivp
from pump import g

def compare(x,y,source):
    mu=(x+y)/2
    G=sqrt(x*y)
    rate=(g(x)+g(y))/2
    v=(log(source/x)+log(source/y))/2
    assert abs(v-log(source/G))<1e-12
    assert abs(rate-g(G)-(mu-G)*(1-G)/((1+2*mu+G**2)*(1+G)))<1e-12
    lost=sum((f-mu)**2/(1+f) for f in (x,y))/(2*(1+mu)**2)
    assert abs(g(mu)-rate-lost)<1e-12
    assert abs(sum(f/4 for f in (x,y))/2-mu/4)<1e-12
    print('target pair, source, arithmetic and geometric means, gain, steady gain, mean J/k',
          *[round(z,10) for z in (x,y,source,mu,G,rate,g(mu),v)])

def settling(mu,a,dt=.5,k=.5):
    # Smooth coarse-grained response to a reversible amount a, alternately
    # released and locked away. The left reference is maintained externally.
    # No whole-unit claim, stall, or packet rounding in this separate limit.
    def pair(z):
        total=clock=supplied=0.
        for d in (-a,a):
            def evolve(_,s):
                f=s[0]+d
                assert f>0
                return (k*log(mu/f),f,g(f))
            s=solve_ivp(evolve,(0,dt),(z,0.,0.),rtol=1e-11,atol=1e-13)
            assert s.success
            q,F,G=s.y[:,-1]
            total+=F
            clock+=G
            supplied+=max(0.,q-z)
            z=q
        return z,total/(2*dt),clock/(2*dt),supplied
    from scipy.optimize import brentq
    z=brentq(lambda u:pair(u)[0]-u,a+.001*mu,mu+2*a)
    q,F,G,volume=pair(z)
    assert abs(q-z)<1e-10 and F>mu
    print('responsive target, reference, half-duration, mean F, gain, steady gain, inward per cycle',
          *[round(v,9) for v in (mu,dt,F,G,g(mu),volume)])
if __name__=='__main__':
    for x,y,ref in [(.5,1.5,1.),(.5,1.5,sqrt(.75)),(.5,1.5,.9),
                    (1.,3.,2.),(1.,3.,sqrt(3)),(.25,1.,.5)]:
        compare(x,y,ref)
    for mu,a in ((1.,.5),(2.,1.),(.5,.25)):
        for dt in (.1,.5,2.):
            settling(mu,a,dt)
