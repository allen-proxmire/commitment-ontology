"""Vary transverse area as L**s. Check the analytic outward sign and confinement conditions."""
import numpy as np
from pair import K,R,k,r,expect
from scipy.optimize import minimize_scalar

def change(L,s,g):
    H=K/L+g*L**(1-s)*R
    F=-K/L**2+(1-s)*g*L**(-s)*R
    eig,V=np.linalg.eigh(H)
    v=V[:,0]
    h=k/L+g*L**(1-s)*r
    f=-k/L**2+(1-s)*g*L**(-s)*r
    X=h-eig[0]*np.eye(2)
    Y=f-expect(v,F)*np.eye(2)
    W=k-expect(v,K)*np.eye(2)
    assert np.linalg.eigvalsh(W)[0]>=.5-1.e-10
    assert np.allclose(Y,-(2-s)*W/L**2-(s-1)*X/L,rtol=2.e-10,atol=1.e-10)
    return np.linalg.eigvalsh(X),np.linalg.eigvalsh(Y),expect(v,K)

if __name__=='__main__':
    e,v=np.linalg.eigh(R)
    null=v[:,e<.5]
    w,U=np.linalg.eigh(null.T@K@null)
    z=null@U[:,0]
    print('trial null-field state in six-state basis',np.round(z,7))
    print('compressed kinetic energies',np.round(w,8))
    assert np.allclose(w,[-1,0,0,1]) and np.allclose(R@z,0)
    worst=-np.inf; n=0
    for s in np.linspace(1,2,9):
        for g in (.001,2*np.pi/137,.1,1.,2.,10.):
            for L in np.geomspace(.05,50,61):
                X,Y,w=change(L,s,g)
                assert max(Y)<0
                worst=max(worst,max(Y)*L**2)
                n+=1
    print('outward-only test count, largest inward eigenvalue times L^2',n,worst)
    print('s, g, upper-branch minimum L, energy, upper and lower at L=100')
    for s in (0.,.5,.75,.9,1.,1.5,2.):
        g=2.
        def energy(L):return change(L,s,g)[0][1]
        Lstar='-';E='-'
        if s<1:
            res=minimize_scalar(energy,bounds=(.02,100),method='bounded')
            assert .021<res.x<99.99
            Lstar=round(res.x,7); E=round(res.fun,8)
        print(s,g,Lstar,E,*np.round(change(100,s,g)[0][::-1],8))
