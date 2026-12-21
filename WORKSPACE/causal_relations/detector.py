"""One projected P7f bond in a free-fall frame, then an ideal C8 gate."""
import numpy as np
from scipy.linalg import expm_frechet
from scipy.special import gammainc
from emitter import experiment

# One of two equivalent spin blocks on an x line. Open truncation.
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
M=.3*np.kron(np.eye(2),Z)
K=.5*np.kron(np.eye(2),Z).astype(complex)
K[:2,2:]=X/(2j)-.25*Z
K[2:,:2]=K[:2,2:].conj().T
H=M+K

def sample(lengths,gain=0):
    # Initially upper component at near site, same probe in both branches.
    u=np.eye(4,dtype=complex)[:,0]
    v=u*0
    for h in lengths:
        rate=np.diag(np.repeat(-h/2,2))
        d=(rate@K+K@rate)/2
        U,V=expm_frechet(-1j*(H+gain*d),-1j*d)
        v=U@v+V@u
        u=U@u
    assert abs(np.linalg.norm(u)-1)<1e-12
    return np.vdot(u[2:],u[2:]).real,2*np.vdot(v[2:],u[2:]).real

def read(m=8,r=.25,graph=False):
    s=experiment(m,r,graph,local=True)
    # Field samples m+1 and m+2. Contact gate [m+3,m+4].
    f=s[m+1:m+3]
    assert not np.any(s[:m+1])
    assert m+4<np.sqrt(3)*m-1
    a,b=[sample(x) for x in f.transpose(1,0,2)]
    def split(gain):
        return sample(f[:,0],gain)[0]-sample(f[:,1],gain)[0]
    numerical=(split(.01)-split(-.01))/.02
    assert abs(numerical-(a[1]-b[1]))<2e-13
    return a[0],a[1]-b[1]

if __name__=='__main__':
    for m,r in ((8,.1),(8,.25),(8,.45),(9,.25),(10,.25)):
        p,dp=read(m,r)
        assert dp!=0
        print('m, r, far probability, x-y derivative',m,r,f'{p:.9f}',f'{dp:+.10e}')
    p,dp=read()
    # Map the far-site branch into a success-only optical route, probability
    # p. At resonance, homogeneous successive contacts with unit exposure.
    rate=4*.05**2
    for n in (1,2,10,50):
        eff=gammainc(n,rate)
        print('hand-ons remaining, efficiency, record derivative',n,f'{eff:.9e}',f'{eff*dp:+.9e}')
    assert read(graph=True)[1]==0
    print('matched graph, far derivative',read(graph=True)[1])
    # Finite opening as a separate check. Loss from the 2-level system
    # into its sink through the final state. This assumes a Markov bath.
    from scipy.linalg import expm
    u=expm(np.array([[0.,-.05j],[-.05j,-.5]]))[:,0]
    lost=1-np.vdot(u,u).real
    assert 0<lost<gammainc(1,rate)
    print('finite opening loss, one remaining record derivative',f'{lost:.9e}',f'{lost*dp:+.9e}')
