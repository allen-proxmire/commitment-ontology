"""Follow-up. Drive two resolved locations alternately, allowing time to relax."""
import numpy as np
from source import green,field,lap

def run(n=13,q=.2,dt=.1):
    m=n//2; sites=[(m-2,m,m),(m+2,m,m)]
    G=[green(n,a) for a in sites]
    mid=(m,m,m); near=(m-1,m,m)
    one,d1=field([q,0],G,sites,True)
    both,d2=field([q/2,q/2],G,sites,True)
    print('total nominal, dt, fixed one-site midpoint U, fixed equal split, excess percent',
          q,dt,one[mid],both[mid],100*(both[mid]/one[mid]-1))
    results=[]
    print('time per side, periodic cycles, mean draw, midpoint increase %, mean U near, end-state mismatch')
    for dwell in (.1,1,10,100):
        steps=int(round(dwell/dt))
        assert steps*dt==dwell
        F=np.exp(-both)
        for cycle in range(10000):
            F0=F.copy()
            draw=0.; probe=0.; second=0.
            for a in sites:
                for _ in range(steps):
                    u0=-np.log(F)
                    half=F+(dt/2)*lap(u0)
                    half[a]-=(dt/2)*q*F[a]
                    u=-np.log(half)
                    debit=q*half[a]
                    F+=dt*lap(u)
                    F[a]-=dt*debit
                    probe+=u[mid]; second+=u[near]; draw+=debit
            err=max(abs((F-F0).ravel()))
            if err<1.e-12: break
        else: raise AssertionError
        draw/=2*steps; probe/=2*steps; second/=2*steps
        assert F.min()>.8
        # In a periodic cycle, the time-average log field solves the static
        # equation for the actual average draw, even for a changing input.
        assert abs(probe-G[0][mid]*draw)<1.e-10
        assert abs(second-(G[0][near]+G[1][near])*draw/2)<1.e-10
        results.append(100*(probe/one[mid]-1))
        print(dwell,cycle+1,round(draw,9),round(results[-1],8),round(second,9),'%.2e'%err)
    return np.array(results)
if __name__=='__main__':
    a=run(dt=.025); b=run(dt=.0125)
    print('max difference in percentage points on halving step',max(abs(a-b)))
