"""One pinned link, one pulse. Dynamic extensions of a static relation."""
import numpy as np
from scipy.integrate import solve_ivp

# Units chosen so initial P, g, pulse duration are all one.
def run(height,tau,kind):
    pieces=[]
    z=[1.,0.,0.,0.]
    for start,end,d in [(0.,1.,height),(1.,max(45.,45*tau),0.)]:
        def rhs(t,y):
            P,u,logarea,fieldarea=y
            if kind=='instant':
                field=d
            elif kind=='delay':
                field=u
            elif kind=='stock':
                # Deliberate comparison: partly compensate stock gradient.
                field=u+.5*np.log(P)
            else:
                raise ValueError(kind)
            j=field-np.log(P)
            return [j-d,(d-u)/tau,np.log(P),field]
        sol=solve_ivp(rhs,(start,end),z,method='DOP853',atol=1e-13,rtol=1e-11,
                      max_step=min(.05,tau/4),dense_output=True)
        assert sol.success
        z=sol.y[:,-1]
        pieces.append(sol)
    assert abs(z[0]-1)<1e-8 and abs(z[2])<1e-8 and abs(z[3]-height)<1e-8
    t=np.linspace(1,1+20*max(1,tau),20001)
    p,u=pieces[1].sol(t)[:2]
    if kind=='instant': u=np.zeros_like(t)
    if kind=='stock': u+=.5*np.log(p)
    j=u-np.log(p)
    i=np.argmin(j)
    if kind=='delay':
        assert u[i]>0 and j[i]<0 and max(p)>1
    return pieces[0].y[0,-1],max(p),t[i],u[i],j[i]


if __name__=='__main__':
    print('law pulse response_time P_at_end peak_P t_min_flow U_then min_inflow')
    for kind in ('instant','delay','stock'):
        for height in (.1,.001):
            for tau in (.25,1.,4.):
                print(kind,height,tau,*(f'{x:.9g}' for x in run(height,tau,kind)))
