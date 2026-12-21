"""Static source on a cube. Distinguish stock response from a metric weight."""
import numpy as np
from scipy.fft import dstn,idstn
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from finite import build

def run():
    # Pinned outer reservoir one site outside. Conductances all unity.
    x,L=build('cube',12)
    r2=(x*x).sum(axis=1)
    n=25
    L=L+diags(6-L.diagonal())
    d=np.exp(-r2/18)
    k=2-2*np.cos(np.pi*np.arange(1,n+1)/(n+1))
    eig=k[:,None,None]+k[None,:,None]+k[None,None,:]
    ix=tuple((x+12).T)
    mesh=np.empty((n,n,n))
    mesh[ix]=d
    v=idstn(dstn(mesh,type=1,norm='ortho')/eig,type=1,norm='ortho')[ix]
    d*=.05/v[0]
    u=.05*v/v[0]
    assert max(abs(L@u-d))<1e-14
    # At fixed rest h, F=N*P. Linearize dP/dt= -L log(F/F0)-d.
    N=np.exp(-u)
    P0=8.
    rng=np.random.default_rng(711)
    perturb=rng.normal(size=len(N))
    def rhs(p):
        return -L@np.log(p*N/P0)-d
    a=1.e-4
    derivative=P0*(rhs(P0+a*perturb)-rhs(P0-a*perturb))/(2*a)
    err=max(abs(derivative+L@perturb))
    assert err<1.e-7 and max(abs(rhs(P0)))<1.e-13
    print('peak U, integrated draw, derivative error',u[0],round(d.sum(),7),f'{err:.2g}')
    # Symmetric similarity of M^-1 L. Its normalized heat overlap is the
    # same as the kernel relative to M. Use fixed probe 2 steps away.
    def heat(M,s):
        a=diags(1/np.sqrt(M))
        b=np.zeros((len(u),2))
        b[0,0]=b[1,1]=1
        H=expm_multiply(-s*(a@L@a),b)[:2]
        return np.sqrt(-4*s*np.log(H[0,1]/np.sqrt(H[0,0]*H[1,1])))
    print('route e^U, optical e^2U at peak',*np.round(np.exp([.05,.10]),7))
    print('s, stock ratio, imposed spatial mass ratio, imposed optical mass ratio')
    for s in (1.,2.,4.):
        d0=heat(np.ones_like(N),s)
        ratio=[heat(N**(-p),s)/d0 for p in (0,2,4)]
        assert abs(ratio[0]-1)<1e-12
        print(s,*np.round(ratio,8))

if __name__=='__main__':
    run()
