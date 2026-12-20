"""Screen the ordinary continuous-time tangent Hamiltonian, with no speed fit."""
import numpy as np
from scipy.special import eval_laguerre

def coefficients(t,n):
    L=eval_laguerre(np.arange(n+1),4*t)
    return (-1.)**np.arange(n+1)*np.exp(-2*t)*np.diff(L,prepend=0.)

def gauge(n):
    # Exclude the pole for this fixed-background check.
    rng=np.random.default_rng(31)
    U=np.roll(np.eye(n),-1,axis=0)*np.exp(1j*rng.normal(size=n))[:,None]
    g=np.diag(np.exp(1j*rng.normal(size=n)))
    def H(u):
        return -2j*(u-np.eye(n))@np.linalg.inv(u+np.eye(n))
    h=H(U)
    assert np.linalg.norm(h-h.conj().T)<1e-10
    assert np.linalg.norm(H(g@U@g.conj().T)-g@h@g.conj().T)<1e-10
    print('ring size',n,'min/max absolute offsite matrix element',
          np.min(abs(h[~np.eye(n,dtype=bool)])),np.max(abs(h[~np.eye(n,dtype=bool)])))

def thermal(n):
    # antiperiodic x and odd y,z sides, avoiding all pi eigenvalues
    shape=(n,n-1,n-1)
    k=np.indices(shape).reshape(3,-1).T
    p=2*np.pi*(k+[.5,0,0])/shape
    E=np.linalg.norm(2*np.tan(p/2),axis=1)
    r=np.exp(-4*E)
    weights=np.zeros((64,n))
    weights[0,0]=1
    for a,px in zip(r,k[:,0]):
        for sign in (-1,1):
            for _ in range(2):
                weights=(weights+a*np.roll(weights,(sign,sign*px),axis=(0,1)))/(1+a)
    assert np.min(weights)>=0 and abs(np.sum(weights)-1)<1e-11
    print('thermal',shape,'charge one',weights[1].sum(),'min charge-one momentum bin',weights[1].min())

if __name__=='__main__':
    for n in (8,16,32):
        gauge(n)
    for n in (6,10):
        thermal(n)
    for delta in (.2,.02,.002):
        f=lambda k:(2+delta)*np.sin(k)/(1+np.cos(k)+delta)
        assert abs(f(np.pi))<1e-10
        print('smooth delta',delta,'central slope',1.,'corner slope',-(2+delta)/delta)
    for t in (.1,1.):
        a=coefficients(t,512)
        for n in (4,16,64,256,512):
            print('time',t,'beyond',n,'probability',1-a[:n+1]@a[:n+1])
        # Direct midpoint Fourier sum at increasing resolution
        for m in (2**17,2**20,2**22):
            k=(np.arange(m)+.5)*2*np.pi/m
            U=np.exp(-2j*t*np.tan(k/2))
            z=np.fft.ifft(U)[:513]*np.exp(1j*np.pi*np.arange(513)/m)
            err=np.max(abs(z-a))
            print('midpoints',m,'max absolute error',err)
        assert err<.0001
