"""Post-hoc control. Erase a fraction of coherences before each scattering."""
import numpy as np
from scipy.sparse import csr_matrix
from field import step,flow,grad,poisson,div

def matrix(n):
    shape=(6,n,n,n)
    m=np.prod(shape)
    # vectorize over starting ports
    U=csr_matrix(step(np.eye(m).reshape(shape+(m,))).reshape(m,m))
    assert np.max(np.abs((U.T@U).toarray()-np.eye(m)))<1e-13
    return shape,U

def run(shape,U,p,T):
    a=np.zeros(shape); a[:,0,0,0]=1/np.sqrt(6.)
    source=(a*a).sum(axis=0)
    rho=np.outer(a.ravel(),a.ravel())
    target=grad(poisson(source))
    acc=np.zeros_like(target); total=acc.copy()
    def norm(x): return np.linalg.norm(x)/np.linalg.norm(target)
    for t in range(1,T+1):
        diag=np.diag(rho).copy()
        rho*=1-p
        np.fill_diagonal(rho,diag)
        rho=U@(U@rho).T
        w=np.diag(rho).reshape(shape)
        acc+=flow(w); total+=acc
        if t in (32,128,256,512):
            assert np.isclose(w.sum(),1.)
            assert np.allclose(div(acc),source-w.sum(axis=0))
            q=total/t
            g=grad(poisson(div(q)))
            print(p,t,*np.round([norm(q-target),norm(g-target),norm(q-g)],8),flush=True)
    # Control with one phase-sensitive transverse intensity.
    for s in (1,-1):
        z=np.zeros(shape); z[0,0,0,0]=1/np.sqrt(2); z[1,0,0,0]=s/np.sqrt(2)
        intensity=(1-p)*step(z)[3,0,1,0]**2 + p*(U.power(2)@(z.ravel()**2)).reshape(shape)[3,0,1,0]
        assert np.isclose(intensity,(1+s*(1-p))/9)
        print('sign, intensity',s,round(intensity,8),flush=True)

if __name__=='__main__':
    print('erased fraction, T, full field error, gradient part error, residual divergence-free fraction')
    shape,U=matrix(5)
    for p in (0.,.1,.5,1.): run(shape,U,p,256)
