"""Transport a prepared small device on a prescribed trajectory.

The patch follows the source. Internal tidal and support-force terms are
omitted. Two mappings between successive radial bases are compared.
"""
import numpy as np
from scipy.linalg import solve_banded
from binding import mesh,solve,bands

def route(t,T):
    # Reference distance 1 in light travel units. Rest at the endpoints.
    u=t/T
    X=u-np.sin(2*np.pi*u)/(2*np.pi)
    v=(1-np.cos(2*np.pi*u))/T
    N=1-.1*X
    W=1/N
    lapse=np.sqrt(N*N-(W*v)**2)
    logWdot=.1*v/N
    return lapse,W,logWdot

def gap(W,dx):
    # Centered radial difference with sampled Coulomb potential.
    # Independently verified at endpoints by diagonalization.
    def energy(n):
        return -1/(n*n*(1+np.sqrt(1+(W*dx/n)**2)))
    return energy(2)-energy(1)

def propagate(T,frame,dx=.05,dt=.02,outer=80.):
    x=mesh(dx,outer)
    size=x.size
    e,u=solve(x,mid=False)
    ee,final=solve(x,.9,1/.9,mid=False)
    assert abs(np.diff(e)[0]-gap(1.,dx))<1e-9
    assert abs(np.diff(ee)[0]-gap(1/.9,dx))<1e-9
    y=u.astype(complex)
    # Both initial modes get transported without re-preparation.
    A=np.zeros((3,size),dtype=complex)
    dt=T/round(T/dt)
    half=.5j*dt
    tau=0.
    phase=0.
    hop=1/(2*dx*dx)
    V=-1/x
    upper=1j*(x[1:]+x[:-1])/(4*dx)
    for j in range(round(T/dt)):
        D,W,rate=route((j+.5)*dt,T)
        if frame=='site':
            rate=0.
        h=hop*D/W**2
        diag=2*h+V*(D/W)
        up=-h+rate*upper
        A[1]=1+half*diag
        A[0,1:]=half*up
        A[2,:-1]=half*up.conj()
        rhs=(1-half*diag[:,None])*y
        rhs[1:]-=A[2,:-1,None]*y[:-1]
        rhs[:-1]-=A[0,1:,None]*y[1:]
        y=solve_banded((1,1),A,rhs,check_finite=False,overwrite_b=True)
        tau+=D*dt
        phase+=D*gap(W,dx)*dt
    err=np.max(abs(y.conj().T@y-np.eye(2)))
    assert err<2e-10
    P=final.T@y
    # Ground state arrival in the excited state, leakage out of the pair
    # for an initial 2s, and phase shift in an initial equal superposition.
    z=P@np.array([1.,1.])/np.sqrt(2)
    phase_error=np.angle(z[1]*z[0].conj()*np.exp(1j*phase))
    return [tau,abs(P[1,0])**2,1-np.linalg.norm(P[:,1])**2,phase_error,err]

if __name__=='__main__':
    print('T frame dx dt outer | proper duration, 1s->2s probability, 2s outside pair, phase residual, orthonormality error')
    for T in (8.,32.,128.):
        for frame in ('local','site'):
            for dx,dt,outer in [(.10,.04,80),(.05,.02,80),(.025,.01,80)]:
                out=propagate(T,frame,dx,dt,outer)
                print(T,frame,dx,dt,outer,*(f'{x:.7g}' for x in out),flush=True)
    for dx,dt,outer in [(.05,.01,80),(.025,.02,80),(.025,.01,120)]:
        for frame in ('local','site'):
            print(8.,frame,dx,dt,outer,*(f'{x:.7g}' for x in propagate(8.,frame,dx,dt,outer)),flush=True)
