"""Local supply until first failure. All charges use dimensionless model units."""
from math import hypot,log
from scipy.integrate import solve_ivp
from asymmetric import cases, start, advance, totals
import numpy as np

def run(args,k=1.,f=(2.,2.),floor=.5,delta=.01,tag=0.,limit=None,step=.15):
    ends,rays=start(**args)
    T=2.; H=totals(ends,rays,T)[0]
    stock=np.array(f,dtype=float)
    t=0.; direct=0.; paid=0.; n=[0,0]
    seen=[(t,*stock,0.,0.)]
    for _ in range(1000):
        m=[z.m for z in ends]; p=[z.p for z in ends]
        half_light=sum(r.e for r in rays)
        dt,hits,peak,act,light,proper=advance(ends,rays,T)
        def rhs(s,y):
            def loss(i):
                q=p[i]+(1-2*i)*T*s
                E=hypot(q,m[i])
                return delta*(E+q*q/E+half_light)
            j=k*log(max(y[0],floor/2)/max(y[1],floor/2))
            return [-loss(0)-j,-loss(1)+j]
        def stop(s,y): return min(y)-floor
        stop.terminal=True
        sol=solve_ivp(rhs,[0,dt],stock,events=stop,rtol=2e-12,atol=1.e-13,
                      max_step=step,method='DOP853')
        assert sol.success
        d=sol.t[-1]; stock=sol.y[:,-1].copy()
        # Independent integrated withdrawals up to the stop, even for an unfinished flight.
        draw=2*half_light*d
        for i in range(2):
            s=2*i-1
            q=p[i]-s*T*d
            draw+=s*(p[i]*hypot(p[i],m[i])-q*hypot(q,m[i]))/T
        direct+=delta*draw
        assert abs(sum(stock)+direct+paid-sum(f))<1.e-9
        t+=d
        failed=sol.status==1
        if not failed:
            assert abs(draw-sum(act)-light)<1.e-9
            for s,*_ in hits:
                n[int(s>0)]+=1
                # Pay only at right arrivals. Optional marking ceases if unaffordable.
                if s==1 and tag and (limit is None or n[1]<=limit) and stock[1]-tag>=floor:
                    stock[1]-=tag; paid+=tag
        seen.append((t,*stock,direct,paid))
        if failed:break
    else:raise RuntimeError
    assert abs(min(stock)-floor)<1.e-9
    return np.array([t,*n,*stock,direct,paid]),np.array(seen)

def rate_feedback(f0=2.,k=1.,floor=.5,delta=.01,alter=True):
    # Separate static mapping control. Feeds both set F and pay the draw.
    # An accumulated transit completes at integral dt/L=1. No moving mirrors here.
    def rhs(t,y):
        a,b=y[:2]
        J=k*log(max(a,.1)/max(b,.1))
        L=f0*(1/a+1/b)/2 if alter else 1.
        return [-delta*6-J,-delta*18+J,1/L]
    def stop(t,y):return min(y[:2])-floor
    stop.terminal=True
    sol=solve_ivp(rhs,[0,100],[f0,f0,0.],rtol=1.e-12,atol=1.e-13,events=stop,max_step=.05)
    a,b,z=sol.y[:,-1]; t=sol.t[-1]
    assert sol.status==1 and abs(2*f0-a-b-t*24*delta)<1.e-9
    return t,a,b,z

def main():
    print('local threshold .5 each, delta .01. k, time to stop, left/right hits, F left/right, direct draw, extra readout')
    for name in ('repeat','mass only','mixed','single','three'):
        for k in (0,.05,.2,1.,5.):
            vals,_=run(cases[name],k)
            check,_=run(cases[name],k,step=.0375)
            assert max(abs(vals-check))<1.e-8
            print(name,k,*(f'{x:.9g}' for x in vals))
    for f in ((1.,3.),(2.,2.),(3.,1.)):
        row,_=run(cases['mass only'],f=f)
        print('starting stocks, k=1 masses 4/16',f,*(f'{x:.8g}' for x in row))
    print('alternative speed rule. k, stop time, stocks, unit-speed progress, feed-based progress')
    for k in (0,.05,.2,1.,5.):
        a=rate_feedback(k=k,alter=False); b=rate_feedback(k=k)
        assert np.allclose(a[:3],b[:3])
        print(k,*(f'{x:.9g}' for x in (*a,b[3])))

if __name__=='__main__':main()
