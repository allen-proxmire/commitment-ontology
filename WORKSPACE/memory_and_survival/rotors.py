"""Free planar angles and a two-column mixture. No scheduled boundary motion."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'retained_information'))
from moving import N,H,TH,fixed,initial,edge,overlap,L

Z=initial()
M=4*N
P=3+4*np.arange(N)


def unpack(y):
    return y[:N].real,y[N:2*N].real,y[2*N:].reshape(-1,2*M,2)


def field(theta,w):
    a,b=w[:M],w[M:]
    q=np.exp(1j*theta)[:,None]
    h=np.vstack([H@a,-H@b])
    h[P]+=q.conj()*b[P]
    h[P+M]+=q*a[P]
    torque=(b[P].conj()*q*a[P]).sum(axis=1).imag
    return h,torque


def rhs(t,y,g,f):
    theta,v,states=unpack(y)
    s=np.sin(np.roll(theta,-1)-theta)
    force=s-np.roll(s,1)
    rates=[]
    for sign,weight,w in zip((1,-1),(f,1-f),states):
        h,torque=field(sign*theta,w)
        force+=g*weight*sign*torque
        rates.append(-1j*h.ravel())
    return np.concatenate([v,force,*rates])


def measure(y,g,f):
    theta,v,states=unpack(y)
    grad=1-np.cos(theta-np.roll(theta,1))
    kinetic=v@v/2
    angular=v.sum()
    state=mass=retained=0.
    for sign,weight,w in zip((1,-1),(f,1-f),states):
        state+=weight*np.vdot(w,field(sign*theta,w)[0]).real/2
        angular-=weight*sign*g*np.linalg.norm(w[M:])**2/2
        assert np.max(abs(w.conj().T@w-np.eye(2)))<2e-7
        assert np.max(abs(L.conj().T@w))<2e-8
        mass+=weight*edge(w)
        retained+=weight*overlap(Z,w)
    energy=kinetic+grad.sum()+g*state
    return [grad[[0,N//2]].sum()/4,mass,retained,kinetic,state,energy,angular]


def run(eps,g,tol,f=1):
    # Start all rotors at rest with half of the angles reduced by eps radians.
    y0=np.concatenate([(1-eps/np.pi)*TH,np.zeros(N),Z.ravel(),Z.ravel()])
    t=np.arange(81)/4
    sol=solve_ivp(rhs,(0,t[-1]),y0,method='DOP853',args=(g,f),
                  t_eval=t,rtol=tol,atol=tol*.01,max_step=.2)
    assert sol.success
    m=np.array([measure(y,g,f) for y in sol.y.T])
    return m


def check():
    rng=np.random.default_rng(7)
    th=rng.normal(size=N)
    w=np.linalg.qr(rng.normal(size=Z.shape)+1j*rng.normal(size=Z.shape))[0]
    h,t=field(th,w)
    assert np.allclose(h,fixed(th)@w)
    for j,u in enumerate(1e-5*np.eye(N)):
        delta=fixed(th+u)-fixed(th-u)
        assert abs(np.vdot(w,delta@w).real/4e-5+t[j])<1e-9
    # Check for a force at the exact reversal before assuming equilibrium.
    print("initial torques",np.round(field(TH,Z)[1],9).tolist())


if __name__=='__main__':
    check()
    print('eps g fraction | first original gradients and site mass below half | peak errors E, angular, step refinement')
    for eps,g,f in [(0,0,1),(0,1,1),(0,1,0),(0,1,.75),(0,1,.51),(0,1,.5),
                    (.001,1,.5),(.01,1,.5),(.1,1,.5),(.01,1,1),(.01,0,1),(.01,2,1)]:
        m=run(eps,g,1e-11,f)
        coarse=run(eps,g,1e-9,f)
        errors=abs(m[:,-2:]-m[0,-2:]).max(axis=0)
        diff=abs(m-coarse).max()
        def first(j):
            return next((k/4 for k,x in enumerate(m[:,j]) if x<.5),None)
        print(eps,g,f,first(0),first(1),*(format(v,'.1e') for v in (*errors,diff)))
        for k in (0,8,16,24,32,40,60,80):
            print('sample',k/4,*np.round(m[k,:5],6).tolist())
