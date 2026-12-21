"""Equal integrated retention does not imply equal remaining free stock.
A chosen continuous P1 flow comparator, all stocks free, no field dynamics.
"""
import numpy as np
from scipy.integrate import solve_ivp
from schedules import paired


def run(a,g,wait,dose=1.):
    # One reservoir (index 6) linked to six leaves. Each prescribed
    # traversal at a leaf consumes dose free units in a .5-us window.
    times=sorted((t,int(j)) for u,v,j in a for t in (u,v))
    z=np.r_[np.full(7,100.),np.zeros(7)]
    def advance(start,end,recipient=None):
        nonlocal z
        if start==end:
            return
        draw=np.zeros(7)
        if recipient is not None:
            draw[recipient]=2*dose
        def rhs(t,z):
            flow=g*np.log(z[:6]/z[6])
            return np.r_[np.r_[-flow,flow.sum()]-draw,draw]
        sol=solve_ivp(rhs,(start,end),z,rtol=1.e-11,atol=1.e-12,method='DOP853')
        assert sol.success and np.max(abs(sol.y.sum(axis=0)-700))<1.e-8
        assert np.min(sol.y[:7])>0 and np.min(np.diff(sol.y[7:],axis=1))>-1.e-10
        z=sol.y[:,-1]
    prev=0.
    for t,j in times:
        assert t>=prev
        advance(prev,t)
        advance(t,t+.5,j)
        prev=t+.5
    advance(prev,prev+wait)
    assert np.allclose(z[7:],np.r_[np.full(6,2*dose),0])
    return z[:7],z[7:]


if __name__=='__main__':
    print('g, after last pulse (us), total retained, free total, maximum free-stock difference, record difference')
    for g in (0,1,5):
        for wait in (0,50,500):
            (a,r),(b,s)=[run(x,g,wait) for x in paired().values()]
            print(g,wait,round(sum(r)),round(sum(a)),f'{max(abs(a-b)):.8f}',f'{max(abs(r-s)):.8f}')
