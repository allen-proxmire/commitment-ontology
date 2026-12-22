"""Travel-only budget for the measured waiting periods. Conditional P6 reading."""
from sector_maps import TA,cases,np
from paths import rho
from device import M
from math import sqrt,log
from scipy.special import lambertw
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

delta=.5
stock=.65
floor=.5
def rate(v):
    # c=hbar=1. Rest energy M from the walk, speed is a separate assumption.
    return 2*delta*M*v*v/sqrt(1-v*v)

def capacity(f,low,scale):
    return f-low+(log(f/low) if scale else 0.)

def clock(v,t,f=stock,low=floor,scale=True):
    h=capacity(f,low,scale)
    used=min(t,h/rate(v)) if v else t
    ut=f+log(f)-rate(v)*used
    final=lambertw(np.exp(ut)).real if scale else f-rate(v)*used
    assert final>=low-1e-10
    if used<t:
        assert abs(final-low)<1e-10
    # Actual permanent travel record at this end.
    draw=f-final
    assert abs(final+draw-f)<1e-12
    return draw,used

if __name__=='__main__':
    V,B,r=cases([(1,4)])
    W=V[0]
    starts=np.array([e[2][-1] for e in r])
    counts={k:sum(np.trace(m.conj().T@m@rho(81)).real for m in W[starts==k]) for k in (10,11,12)}
    print('pending mass by request beat, 81 degrees',[(k,round(float(z),9)) for k,z in counts.items()])
    for scale in (False,True):
        print('local gain scales rate',scale)
        for k in (10,11,12):
            t=7.7-k*TA
            limit=brentq(lambda v: rate(v)*t-capacity(stock,floor,scale),0,.99999999)
            print('beat, duration, largest affordable speed fraction',k,round(t,9),round(limit,9))
        for v in (.2,.3,.4,.5,.6):
            total=stop=0.
            for k,p in counts.items():
                t=7.7-k*TA
                d,h=clock(v,t,scale=scale)
                sol=solve_ivp(lambda t,y:-rate(v)*(y/(1+y) if scale else np.ones_like(y)),
                              (0,h),[stock],rtol=1e-11,atol=1e-13)
                assert abs(stock-sol.y[0,-1]-d)<1e-10
                total+=d*p
                stop+=p*(h<t-1e-12)
                assert stock-d+1>=1.5-1e-12 # two slots under the inherited atomic convention
                if k==10:
                    print('speed, longest case draw, time moving, all pending conditional mean draw and stopped fraction',v,
                          round(d,9),round(h,9),end=' ')
            print(round(total/sum(counts.values()),9),round(stop/sum(counts.values()),9))
    # If L has no protected half, a small further draw can lose the second slot.
    v=.5
    d,t=clock(v,7.7-10*TA,low=.01)
    assert .15<d<.65
    print('relaxed floor, speed .5, earliest claim debit and L just after refill',round(d,9),round(1.65-d,9))
    # All costs conditional on the specified travel carrier. No claim that
    # the abstract index shift itself is a photon or requires this energy.
    print('light comparator, energy .01, duration .1 per move, 8-sample mean and maximum draw',
          2*delta*.01*.1*8/3,2*delta*.01*.1*8)
    print('same probe at end of wait, initial progress .63, local scaling')
    for speed in (0.,.4,.5):
        prob=0.
        for k,p in counts.items():
            d,t=clock(speed,7.7-k*TA)
            f=stock-d
            y=.63+f/(1+f)
            if y>=1:
                prob+=p
            print('speed, start, leftover, probe progress, request',speed,k,round(f,9),round(y,9),int(y>=1))
        print('conditional chance ready if pending',round(prob/sum(counts.values()),9))
