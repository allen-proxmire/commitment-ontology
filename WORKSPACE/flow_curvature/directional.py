"""Directional first-order flux update. Flat Fourier and layered controls."""
import numpy as np

def flat():
    k=np.array([.03,.02,.01])
    q=2*np.sin(k/2)
    dt=.5
    omega=2*np.arcsin(dt*np.linalg.norm(q)/2)/dt
    # Orthogonal states for Maxwell (transverse potential) and spatial TT.
    n=q/np.linalg.norm(q)
    a=np.cross(n,[1,0,0])
    a/=np.linalg.norm(a)
    b=np.cross(n,a)
    modes=[a,b,np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)]
    worst=0.
    for u0 in modes:
        u=u0.copy()
        flux=np.zeros((3,*u.shape),complex)
        for t in range(600):
            exact=u0*np.cos((t+.5)*dt*omega)/np.cos(.5*dt*omega)
            worst=max(worst,abs(u-exact).max(),abs(u@n).max())
            if u.ndim==2:
                worst=max(worst,abs(u.trace()))
            flux+=1j*dt*np.multiply.outer(q,u)
            u=u+1j*dt*np.tensordot(q,flux,axes=1)
    assert worst<1.e-10
    print('flat speed, worst mode check',round(omega/np.linalg.norm(k),9),f'{worst:.3g}')
    # An axial tip in n steps has coefficient (dt^2)^n for unit initial
    # displacement and zero initial staggered flux.
    v=np.zeros(101)
    v[50]=1
    f=np.zeros_like(v)
    for t in range(8):
        f+=dt*(np.roll(v,-1)-v)
        v+=dt*(f-np.roll(f,1))
    assert v[58]==dt**16
    print('after time 4 at distance 8',v[58])

def packet(mult,case):
    dx=1./mult
    dt=dx/2
    x=np.arange(-400,601,dx)
    w=1.+.10*(1+np.tanh(x/22))
    n=1/w
    if case=='vacuum':
        w=n=np.ones_like(x)
    if case=='gravity':
        A,M=n*w,w**3/n
    else:
        A,M=n/w,w/n
    edge=2/(1/A+1/np.roll(A,-1))
    p,q=[np.argmin(abs(x-x0)) for x0 in (-100,100)]
    # Velocity pulse centered far to the left. Staggered flux at -dt/2.
    peak=lambda x: np.exp(-.5*((x+180)/9)**2)
    u=peak(x)
    flux=-peak(x+dx/2+dt/2)
    obs=[]
    energy=[]
    for t in range(int(440/dt)):
        obs.append([t*dt,u[p],u[q]])
        d=(np.roll(u,-1)-u)/dx
        last=flux
        flux=flux+dt*edge*d
        energy.append(np.sum(M*u*u+last*flux/edge))
        u=u+dt*(flux-np.roll(flux,1))/(dx*M)
    # Here u is the time derivative of a potential. For the launched
    # right-moving profile the staggered flux must be -u in vacuum.
    obs=np.array(obs)
    def event(y):
        i=np.argmax(y)
        return dt*(i+.5*(y[i-1]-y[i+1])/(y[i-1]+y[i+1]-2*y[i]))
    ray=np.trapezoid(w[p:q+1]/n[p:q+1],x[p:q+1])
    drift=np.ptp(energy)/energy[0]
    assert drift<1e-11
    return ray,event(obs[:,2])-event(obs[:int(150/dt),1]),max(obs[:,2]),drift

if __name__=='__main__':
    flat()
    print('refinement, case, ray time, peak interval, peak height, energy drift')
    for mult in (1,2,4):
        for case in ('vacuum','light','gravity'):
            ray,t,h,e=packet(mult,case)
            print(mult,case,*np.round([ray,t,h],6),f'{e:.3g}')
