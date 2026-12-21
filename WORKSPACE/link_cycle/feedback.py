"""Conditional classical amplitude dynamics. No change to C6 or P1."""
from math import atanh,sqrt,pi
from scipy.integrate import solve_ivp
import numpy as np
from motion import bond

_,_,E,d=bond()
a=(E[1]-E[0])/2
b=d/3

def potential(x):
    return 2*np.arctanh(b*x)**2

def integrate(lam,duration=40):
    def rhs(t,v):
        x,y,z=v
        h=4*lam*b*atanh(b*x)/(1-(b*x)**2)
        return [-2*a*y,2*a*x-2*h*z,2*h*y]
    def cross(t,v):return v[0]
    def extreme(t,v):return v[1]
    sol=solve_ivp(rhs,[0,duration],[1.,0.,0.],method='DOP853',events=[cross,extreme],
                  max_step=.08,rtol=2.e-12,atol=1.e-13,dense_output=True)
    assert sol.success
    x,y,z=sol.y
    defect=max(abs(lam*potential(x)+a*z-lam*potential(1)))
    assert max(abs(x*x+y*y+z*z-1))<1.e-9 and defect<1.e-9
    return sol,defect

if __name__=='__main__':
    crit=a/potential(1.)
    print('half gap, maximum work for lambda 1, critical coupling',a,potential(1.),crit)
    print('coupling, first balance time, next turning X, period in full state, maximum energy error')
    for lam in (0,.5,1,1.5,2,2.16,2.17,2.5,3):
        sol,err=integrate(lam)
        times,turns=sol.t_events
        assert (len(times)>0)==(lam<crit)
        x=sol.y_events[1][1][0]
        if lam<crit:
            assert abs(x+1)<1.e-9
            y=sol.y_events[0][0][1]
            assert abs(y-sqrt(1-(lam/crit)**2))<1.e-9
        else:assert x>0
        if lam==0:assert abs(turns[2]-4*pi)<1.e-10
        print(lam,round(times[0],8) if len(times) else '-',round(x,8),round(turns[2],8),'%.3g'%err)
