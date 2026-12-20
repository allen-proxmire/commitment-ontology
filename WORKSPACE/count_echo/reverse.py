"""Explicit time-bin unitary and inverse. Every photon, time and direction is retained."""
import numpy as np
from echo import model,overlap,count,visibility

def run(m,steps,dt,d,N):
    gaps,width,rates,v=model(m)
    v=.18  # stronger but still broad opening for this short algebra test
    # New bin: vacuum or a photon in one of two directions spanning the two
    # arm states at each frequency. Each arm has one source and m+1 levels.
    s=overlap(gaps,d)
    dim=1+2*m
    amp=np.zeros((2,m+2)+(dim,)*steps,dtype=complex)
    amp[(slice(None),)+(0,)*(steps+1)]=1/np.sqrt(2)
    start=amp.copy()
    def apply(psi,back=False,correct=False):
        a=-1 if back else 1
        for j in (reversed(range(steps)) if back else range(steps)):
            z=np.moveaxis(psi,j+2,2)
            def source():
                x,y=z[:,0].copy(),z[:,1].copy()
                c,b=np.cos(v*dt),-1j*np.sin(a*v*dt)
                z[:,0],z[:,1]=c*x+b*y,b*x+c*y
            if not back and not correct:
                source()
            for i in range(m):
                lo,hi=1+2*i,2+2*i
                r,t=s[i],np.sqrt(1-s[i]**2)
                if correct:
                    x,y=z[1,:,lo].copy(),z[1,:,hi].copy()
                    z[1,:,lo],z[1,:,hi]=r*x+t*y,-t*x+r*y
                    continue
                c,b=np.exp(-rates[i]*dt/2),a*np.sqrt(-np.expm1(-rates[i]*dt))
                for arm,(f,g) in enumerate(((1.,0.),(r,t))):
                    x=z[arm,1+i,0].copy()
                    y=f*z[arm,i+2,lo]+g*z[arm,i+2,hi]
                    z[arm,1+i,0]=c*x-b*y
                    h=b*x+(c-1)*y
                    z[arm,i+2,lo]+=f*h
                    z[arm,i+2,hi]+=g*h
            if back:
                source()
        return psi
    def X(state):
        return 2*np.vdot(state[0],state[1]).real
    def ret(state):
        return abs(np.vdot(start,state))**2
    final=apply(amp)
    p=count(m,steps*dt,dt,opening=v)
    # Nonuniform joint cases are tested using the exact ladder from echo.py.
    observed=np.sum(abs(final.reshape(2,m+2,-1))**2,axis=(0,2))
    assert np.max(abs(np.r_[observed[:2].sum(),observed[2:]]-p))<1e-13
    assert abs(X(final)-visibility(p,s))<1e-12
    ordinary=apply(final.copy(),back=True)
    assert np.linalg.norm(ordinary-start)<1e-12
    erased=apply(final.copy(),correct=True)
    assert abs(X(erased)-1)<1e-12
    # Unread projection, with no-completion branch kept coherent.
    pending=final.copy()
    pending[:,N+1:]=0
    branches=[pending]
    for arm in range(2):
        event=np.zeros_like(final)
        event[arm,N+1:]=final[arm,N+1:]
        branches.append(event)
    corrected=sum(X(apply(a.copy(),correct=True)) for a in branches)
    reduced=[apply(a,back=True) for a in branches]
    f=p[N:].sum()
    assert abs(corrected-(1-f))<1e-12
    assert abs(sum(X(a[:,0].reshape(2,-1)) for a in reduced)-(1-f)**2)<1e-12
    assert abs(sum(map(ret,reduced))-((1-f)**2+f*f/2))<1e-12
    print(m,steps,dt,d,N,'P_reached %.9g, X_raw %.9g, X_corrected %.9g, return %.9g, X_corrected_selected %.9g, X_inverse_selected %.9g, return_selected %.9g'%
          (f,X(final),X(erased),ret(ordinary),corrected,sum(map(X,reduced)),sum(map(ret,reduced))))
if __name__=='__main__':
    # Use a short explicit chain; use finite time bins only as a unitary
    # algebra check. The continuum comparison is separate in echo.py.
    for n in (1,2,3):
        m=3
        run(m,5,2.,6.,n)
