"""A reduced, fixed-field toy. No gauge dynamics, no interacting gap claim."""
from pathlib import Path
import sys
from fractions import Fraction as F
from itertools import product
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'same_rule'))
from pairing import matrix,terms,pairs


def charges():
    y=[F(-1,3)]*3+[F(1,2)]*2
    Y=[F()]+[-v for v in y]+[y[i]+y[j] for i,j in pairs]
    chi=[5]+[-3]*5+[1]*10
    bl=[(c+4*v)/5 for c,v in zip(chi,Y)]
    bx=[(-2+4*v)/5 for v in y]
    for i,j,_,a,s in terms():
        assert chi[i]+chi[j]-2*s==Y[i]+Y[j]+s*y[a]==bl[i]+bl[j]+s*bx[a]==0
    for q in (chi,bl,Y):
        assert sum(q)==sum(t**3 for t in q)==0
    # A Dirac mixing has one conjugate field, the old pair has none.
    print('singlet B-L, old pair, new mixing',bl[0],2*bl[0],bl[0]-bl[0])
    print('light chi linear and cubic, 15 then 16',
          [(sum(q),sum(t**3 for t in q)) for q in (chi[1:],chi)])
    assert bl[0]==1 and all(q==0 for q in bx[3:])


def block(k,b=.5,wilson=.5):
    # L,R,Lp,Rp. Positive helicity. Negative helicity has same uniform energies.
    v=np.linalg.norm(np.sin(k))
    w=wilson*np.sum(1-np.cos(k))
    return np.array([[-v,w,0,0],[w,v,b,0],[0,b,-v,w],[0,0,w,v]])


def bdg(h,p):
    return np.block([[h,p],[p.conj().T,-h]])


def spectrum(h,p):
    a=bdg(h,p)
    assert np.allclose(a,a.conj().T)
    return np.sort(np.abs(np.linalg.eigvalsh(a)))


def folded(contrast,delta=1,b=.5,wilson=.5,links=False):
    # Exact at the two folded momenta with sin k=0, one spin block.
    # Even and odd X point at two real unit vectors, angle contrast*pi.
    even=np.eye(5)[4]
    odd=np.cos(np.pi*contrast)*even+np.sin(np.pi*contrast)*np.eye(5)[3]
    ne,no=matrix(even),matrix(odd)
    for n in (ne,no):
        assert np.allclose(n@n.conj().T,np.eye(16))
    diag=(ne+no)/2
    cross=(ne-no)/2
    pr=np.diag([0.,0.,0.,1.])
    p=delta*np.kron(np.block([[diag,cross],[cross,diag]]),pr)
    h=np.zeros_like(p)
    for j,k in enumerate(([0,0,0],[np.pi,0,0])):
        h[64*j:64*(j+1),64*j:64*(j+1)]=np.kron(np.eye(16),block(k,b,wilson))
    if links:
        # Odd sites transformed by the SU(2) center. It changes the
        # weak doublet's sign. Rotate hopping terms as well as X.
        assert contrast==1
        z=[1,1,1,-1,-1]
        g=np.diag([1]+z+[z[a]*z[b] for a,b in pairs])
        assert np.allclose(g@ne@g.T,no)
        u=(np.eye(16)+g)/2
        v=(np.eye(16)-g)/2
        rot=np.kron(np.block([[u,v],[v,u]]),np.eye(4))
        assert np.allclose(rot@rot.T,np.eye(128))
        assert np.allclose(rot@p@rot.T,delta*np.kron(np.eye(2),np.kron(ne,pr)))
        h=rot@h@rot.T
    return spectrum(h,p)


def uniform():
    # Uniform orientation factors out because N N^dagger is the identity.
    pr=np.diag([0.,0.,0.,1.])
    for b,w,d in ((.5,.5,1),(0,.5,1),(.5,0,1),(.5,.5,0)):
        corners=[]
        for n in range(4):
            k=np.array([np.pi]*n+[0.]*(3-n))
            u=spectrum(block(k,b,w),d*pr)
            corners.append((sum(u<1e-9).item(),round(float(u[u>1e-9][0]),7)
                            if max(u)>1e-9 else None))
        print('b r delta',b,w,d,'corner nullity and next energy',corners)
    for b,r,d in ((.5,.5,1),(.25,.5,1),(1,.5,1),(.5,.25,1),(.5,.5,.2)):
        best=np.inf
        for k in product(np.linspace(0,np.pi,11),repeat=3):
            v=np.linalg.norm(np.sin(k))
            w=r*np.sum(1-np.cos(k))
            h=block(k,b,r)
            m=h-np.diag(np.diag(h))
            assert np.isclose(np.linalg.det(m+1j*d*pr),w**4)
            # Squared eigenvalues are v^2 plus the squared singular values.
            s=np.sort(np.linalg.svd(m+1j*d*pr,compute_uv=False))
            u=spectrum(h,d*pr)
            assert np.allclose(u,np.repeat(np.hypot(v,s),2))
            best=min(best,u[2])
            assert (u[0]<1e-9)==(max(k)==0)
        print('uniform grid b r delta second branch min',b,r,d,round(float(best),7))


if __name__=='__main__':
    charges()
    uniform()
    print('angle/pi, zero count, energy #33, first nonzero at folded origin')
    for f in [0,.25,.5,.75,.9,.99,1]:
        u=folded(f)
        n=int(sum(u<1e-9))
        print(f,n,round(float(u[32]),8),round(float(u[n]),8))
        assert n==(64 if f==1 else 32)
    for b,w,d in product([.25,.5,1.],repeat=3):
        assert sum(folded(0,d,b,w)<1e-9)==32
        assert sum(folded(1,d,b,w)<1e-9)==64
    print('27 parameter triples at both endpoints passed')

    cov=folded(1,links=True)
    assert np.allclose(cov,folded(0))
    print('field plus links rotated, zero count and #33',int(sum(cov<1e-9)),round(float(cov[32]),8))
