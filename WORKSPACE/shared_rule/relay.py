"""One travelling feed reads stored local log increments over aligned windows."""
from math import log,exp,cos,pi
from fractions import Fraction as Q
import numpy as np

def charge(x):
    return x/(1+x)

def local_mark(samples,convert):
    # All bins have equal duration. Both endpoints use the same complete window.
    return sum(convert(f) for f in samples)/len(samples)

def relay(r,l):
    assert len(r)==len(l)
    # End R keeps its mark up to the mid-lap boundary. End L hands off
    # at that boundary. They meet at R after half a lap. No earlier read.
    decode=lambda g:log(g/(1-g))
    z=0.
    first=None
    for n,(a,b) in enumerate(zip(r,l),1):
        sr,sl=([charge(x) for x in xs] for xs in (a,b))
        held=local_mark(sr,decode)
        carried=local_mark(sl,decode)
        assert abs(held-carried-local_mark([x/y for x,y in zip(a,b)],log))<1e-12
        z+=held-carried
        if first is None and abs(z)>=1-1e-12:
            first=(n,n+.5,1 if z>0 else -1)
    return z,first

def main():
    hi,lo=2*exp(.25),2*exp(-.25)
    fixed=relay([[hi]]*2,[[lo]]*2)
    common=lambda t:2*exp(.25*cos(2*pi*t))
    x=[[common((j+.5)/100) for j in range(100)]]*2
    matched=relay(x,x)
    print('fixed gradient, score and first threshold (end of window, right-end report, sign)',fixed)
    print('equal oscillation, score and threshold',matched)
    assert fixed[1]==(2,2.5,1) and matched==(0.,None)
    # Same clock gain in a full window, and same stocks at every visit.
    steady=Q(7,3)
    flat=[steady]*8
    swing=[Q(1)]*3+[steady,steady]+[Q(9)]*3
    assert swing[3:5]==flat[3:5]  # R is visited halfway through each window.
    assert list(map(charge,flat))[0]==Q(7,10)
    for v in (flat,swing):
        assert sum(map(charge,v))/8==Q(7,10)
    a=relay([flat]*6,[flat]*6)
    b=relay([swing]*6,[flat]*6)
    assert a[1] is None and b[1]==(6,6.5,1)
    assert abs(b[0]-6*.75*log(9/7))<1e-12
    print('two histories, common clock gain per lap',.7,'scores at 6 laps',round(a[0],9),round(b[0],9))
    print('threshold and report for varying supply',b[1])
    # Clamp free stocks externally. Stop at authorization, before a shipment.
    # A change at L after departure cannot update R in less than .5.
    assert abs(log(exp(3))*.4-1.2)<1e-12
    print('post-departure change, extra net progress before earliest report, evaluated at t=.4',1.2)
    # Stamping errors for the earlier common-input oscillation:
    # R at j, L at j+e, repeated point samples. Both are equal at all times.
    for e in (0,.01,.05,.1,.25,.5):
        step=.25*(1-cos(2*pi*e))
        print('offset, false gain per sampled lap, first false whole',e,round(step,10),
              int(np.ceil((1-1e-12)/step)) if step else 'never')
    # Clock offset makes no difference to full integrals of a perfectly
    # periodic signal. Now check a log ramp of slope .2 instead.
    for e in (0,.01,.1,.5):
        delta=.2*e
        print('ramp, window offset, magnitude of bias per lap',e,round(delta,10))
    # Fixed total starting stock plus protected share as in the older ledger.
    for n in (1,2):
        print('feeds and maximum whole cargo at 3.5 total, one protected',n,int(3.5-1-n))
if __name__=='__main__':
    main()
