"""Local bond force. Test the original sites, the angular error and the heat account."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_capacity'))
from balance import initial,unpack,coupling,N,TH

def diff(x):
    return np.roll(x,-1)-x

def force(z,b):
    return np.sin(z)+2*b*np.sin(2*z)

def potential(z,b):
    return (1-np.cos(z)+b*(1-np.cos(2*z))).sum()

def rhs(t,y,b,gamma,mu):
    theta,v,w=unpack(y[:-1])
    h,torque=coupling(theta,w,mu)
    s=force(diff(theta),b)
    return np.concatenate([v,s-np.roll(s,1)+torque-gamma*v,-1j*h.ravel(),[gamma*(v@v)]])

def run(b,gamma,f=.5,eps=.1,mu=0.,tol=2e-9,single=False):
    y=np.r_[initial(f,0 if single else eps),0.]
    if single:
        y[0]-=eps
    ts=np.arange(161)/4
    sol=solve_ivp(rhs,(0,40),y,method='DOP853',t_eval=ts,args=(b,gamma,mu),
                  rtol=tol,atol=tol*.01,max_step=.2)
    assert sol.success
    rows=[]
    for u in sol.y.T:
        theta,v,w=unpack(u[:-1])
        heat=u[-1].real
        z=diff(theta)
        energy=v@v/2+potential(z,b)+np.vdot(w,coupling(theta,w,mu)[0]).real/2
        mass=(abs(w.reshape(2,2,N,4,4))**2).sum(axis=(0,1,3,4))/2
        assert abs(mass.sum()-1)<2e-6
        error=abs(np.angle(np.exp(1j*(z-diff(TH))))).max()
        rows.append((error,mass[[-1,0,N//2-1,N//2]].sum(),heat,energy+heat))
    a=np.array(rows)
    assert abs(a[:,3]-a[0,3]).max()<2e-6
    return a

def show(a):
    return [round(float(v),7) for v in (a[:,0].max(),a[120:,0].max(),
        a[:,1].min(),a[120:,1].min(),a[-1,2])]+[format(abs(a[:,3]-a[0,3]).max(),'.2e')]

if __name__=='__main__':
    print('b drag positive_share mixing single_site | max_error late_max_error min_mass late_min_mass dissipation energy_drift')
    for b,gamma in [(0,0),(0,.4),(.2,.4),(.25,.4),(.3,.4),(.5,0),(.5,.4),(1,.4)]:
        a=run(b,gamma)
        print(b,gamma,.5,0,False,*show(a))
    for f,mu,single in [(.5,0,True),(.5,1,False),(.75,0,False),(.75,1,False),(.75,1,True)]:
        a=run(.5,.4,f,mu=mu,single=single)
        print(.5,.4,f,mu,single,*show(a))
    for f in (.5,.75):
        a=run(.5,.4,f)
        b=run(.5,.4,f,tol=2e-11)
        print('refinement',f,format(abs(a-b).max(),'.3e'))
