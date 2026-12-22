"""Recoverable contrast of a coherent two-branch history with limited access."""
import numpy as np
from numpy.linalg import svd
def norm1(a):return svd(a,compute_uv=False).sum()

def test(a,b):
    # Rows accessible, columns out of reach. Here the states are real.
    lost=.5*norm1(a.T@a-b.T@b)
    cross=a@b.T
    u,s,v=svd(cross)
    rotate=v.T@u.T
    visibility=np.trace(rotate@cross)
    assert np.isclose(visibility,s.sum())
    assert np.isclose(np.linalg.norm(a),1) and np.isclose(np.linalg.norm(b),1)
    return np.vdot(a,b),lost,visibility

if __name__=='__main__':
    z=np.array([1.,0.]);o=z[::-1]
    for name,a,b,want in [
        ('one escaped copy',z[None,:],o[None,:],(0,1,0)),
        ('two copies, one retained',np.outer(z,z),np.outer(o,o),(0,1,0)),
        ('relative sign, one retained',np.eye(2)/np.sqrt(2),np.diag([1.,-1.])/np.sqrt(2),(0,0,1)),
        ('relative sign, both escaped',np.eye(2).reshape(1,4)/np.sqrt(2),np.diag([1.,-1.]).reshape(1,4)/np.sqrt(2),(0,1,0)),
        ('all retained',z[:,None],o[:,None],(0,0,1))]:
        r=test(a,b)
        assert np.allclose(r,want)
        print(name,'initial contrast, lost distinguishability, recoverable contrast',*(round(float(i),8) for i in r))
    for k in [1,2,4,8,12,49,50,51,64]:
        c=.98
        if k<=12:
            a=b=np.ones(1)
            for _ in range(k):
                a=np.kron(a,z);b=np.kron(b,[c,np.sqrt(1-c*c)])
            assert np.isclose(a@b,c**k)
        print('escaped weak copies, recovered contrast',k,round(c**k,8))
    # Explicit branch-controlled flip, followed by inverse, with and without
    # an intervening imposed deletion of the inter-branch coherences.
    flip=np.eye(4)[[0,1,3,2]]
    psi=np.kron((z+o)/np.sqrt(2),z)
    ent=flip@psi
    for projected in [False,True]:
        rho=np.outer(ent,ent)
        if projected:rho[:2,2:]=0;rho[2:,:2]=0
        inv=flip.T@rho@flip
        p=float(psi@inv@psi)
        print('imposed unread projection, original plus and blank probability',projected,round(p,6))
        assert np.isclose(p,.5 if projected else 1)
