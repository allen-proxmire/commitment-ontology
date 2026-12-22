"""A local projection on two bound internal modes in the previous C6/P7f model."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import bmat,eye,diags
from scipy.sparse.linalg import expm_multiply

# (mass multiplier, two integrated strengths at N=1). Model units.
A=(1.,.35,.50)
B=(2.,.50,.70)
R=.5
DT=10.  # reference-time sampling schedule fixed across patches


def mode(m,g,N,p,n):
    # In H/N use the upper-component Green function at the origin.
    W=1/N
    k=2*np.pi*np.fft.fftfreq(n)
    a=m+R*(1-np.cos(k))/W
    b=np.sin(k)/W
    v=g/W**p
    def green(e):
        den=a*a+b*b-e*e
        return (a+e)/den,b/den
    e=brentq(lambda e:v*green(e)[0].mean()-1,0,m*(1-1e-10),xtol=2e-16)
    assert 0<e<m
    psi=np.fft.ifft(green(e),axis=1)
    psi/=np.linalg.norm(psi)
    prob=np.sum(abs(psi)**2,axis=0)
    x=np.minimum(np.arange(n),n-np.arange(n))
    width=W*np.sqrt(prob@(x*x))
    return N*e,psi,width


def read(t,E,z,shift=0.):
    # Initial weights 1/sqrt(2). The local upper-component projection
    # on the symmetric channel has another factor of 1/sqrt(2).
    return abs(np.exp(-1j*np.outer(t,E+shift))@z/2)**2


def from_samples(y,dt):
    # First differences remove the baseline. An undamped single frequency
    # then has a two-step recurrence. Recover the frequency below Nyquist.
    d=np.diff(y)
    mid=d[1:-1]
    c=mid@(d[:-2]+d[2:])/(2*(mid@mid))
    assert -1<c<1
    return np.arccos(c)/dt


@lru_cache(None)
def device(spec,scale,N,p,n=16384):
    factor,*gg=spec
    sol=[mode(factor*scale,g,N,p,n) for g in gg]
    E=np.array([s[0] for s in sol])
    z=np.array([s[1][0,0] for s in sol])
    width=np.sqrt(np.mean([s[2]**2 for s in sol]))
    t=DT*np.arange(8193)
    y=read(t,E,z)
    w=from_samples(y,DT)
    gap=abs(E[1]-E[0])
    assert 0<gap*DT<np.pi and gap*t[-1]>4*np.pi
    assert abs(w/gap-1)<2e-9
    return np.array([w,width,(max(y)-min(y))/(max(y)+min(y)),gap])


def compare(scale,N,p,n=16384):
    # Absolute rates, proper widths and dimensionless local comparisons.
    values=[]
    for spec in (A,B):
        w,L,_,_=device(spec,scale,N,p,n)/device(spec,scale,1.,p,n)
        values.extend([w,L])
    a,x,b,y=values
    return np.array([a,b,a/b,x,y,x/y,a*x/N,b*y/N])


def direct_check():
    # Evolve the full lattice vector without supplying either energy to
    # the propagator. Check both channel amplitudes and their projection.
    N=.9
    n=512
    results=[]
    eye_n=eye(n,format='csr')
    shift=diags([1.,1.],[1,1-n],shape=(n,n),format='csr')
    X=N*(shift-shift.T)/(2j)
    Z=.05*eye_n+R*N*(eye_n-(shift+shift.T)/2)
    t=np.linspace(0,600,61)
    for g in A[1:]:
        E,psi,_=mode(.05,g,N,1,n)
        potential=diags(np.r_[g*N,np.zeros(n-1)])
        H=N*bmat([[Z-potential,X],[X,-Z]],format='csr')
        assert np.linalg.norm(H@psi.ravel()-E*psi.ravel())<1e-11
        u=expm_multiply(-1j*H,psi.ravel(),start=0.,stop=t[-1],num=len(t))
        assert np.max(abs(u[:,0]-psi[0,0]*np.exp(-1j*E*t)))<1e-10
        results.append((E,psi[0,0],u[:,0]))
    E,z,out=map(np.asarray,zip(*results))
    y=abs(out.sum(axis=0)/2)**2
    err=max(abs(y-read(t,E,z)))
    assert err<1e-10
    print('full propagation maximum probability error',format(err,'.3g'))


if __name__=='__main__':
    direct_check()
    print('A, B at scale .01 | p N angular_rate period proper_width contrast')
    for spec in (A,B):
        for p in (1,0):
            for N in (1.,.99,.9,.75):
                w,L,C,_=device(spec,.01,N,p)
                print('A' if spec==A else 'B',p,N,*(f'{x:.10g}' for x in (w,2*np.pi/w,L,C)))
    print('p scale N | freqA freqB A/B widthA widthB widthA/B lightA lightB | max change on doubling ring')
    for p in (1,0):
        for s in (.05,.01,.005,.0025):
            for N in (.99,.90,.75):
                n=32768 if s<.005 else 16384
                out=compare(s,N,p,n)
                err=max(abs(out/compare(s,N,p,2*n)-1))
                print(p,s,N,*(f'{x:.9f}' for x in out),f'{err:.2g}')
