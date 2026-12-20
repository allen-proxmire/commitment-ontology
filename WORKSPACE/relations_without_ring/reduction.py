"""Eliminate the ring exactly and test what reappears in the reduced dynamics."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import null_space
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'wall_comparison'))
from walls import ring,lift
from spatial import X,Z


def reduce(L,kind,p):
    a,f,lam,u=ring(L,kind)
    # Controlled zero mass normalization used in wall_light.
    proj=np.outer(u,u)
    a=a-lam*proj
    b=lift(1-np.cos(p),kind)
    h=np.kron(X,np.sin(p)*np.eye(2*L))+np.kron(Z,a+b*f)
    U=np.kron(np.eye(2),np.column_stack([u,null_space(u[None,:])]))
    order=[0,2*L]+[i for i in range(4*L) if i not in (0,2*L)]
    U=U[:,order]
    h=U.T@h@U
    x,v,y=h[:2,:2],h[:2,2:],h[2:,2:]
    def sigma(z):
        return v@np.linalg.solve(z*np.eye(len(y))-y,v.T)
    def slog(m):
        phase,mag=np.linalg.slogdet(m)
        return np.log(phase)+mag
    def test(z):
        full=z*np.eye(len(h))-h
        rest=z*np.eye(len(y))-y
        eff=z*np.eye(2)-x-sigma(z)
        assert np.linalg.norm(np.linalg.inv(full)[:2,:2]-np.linalg.inv(eff))<1e-10
        assert abs(np.exp(slog(full)-slog(rest)-slog(eff))-1)<1e-10
    test(.2j)
    test(.51j)
    variation=np.linalg.norm(sigma(.2j)-sigma(.51j),2)
    comm=np.linalg.norm((a+b*f)@proj-proj@(a+b*f),2)
    assert abs(comm-b*np.sqrt(1-(u@f@u)**2))<1e-10
    print(L,kind,p,'mixing %.7g frequency change %.7g'%(comm,variation))


def localized_charge():
    # Translation-independent generator R on spin x inner space, same at each
    # ordinary site and independent of the gauge field. Use the original,
    # uncalibrated ring. In reflected variables its two chiral blocks must be
    # related by F. The remaining condition is [R,A F]=[R,F A]=0.
    for L in (4,6,8):
        for kind in 'CQ':
            a,f,_,_=ring(L,kind)
            d=a@f
            eye=np.eye(len(a))
            constraints=np.vstack([np.kron(eye,x)-np.kron(x.T,eye) for x in (d,d.T)])
            s=np.linalg.svd(constraints,compute_uv=False)
            print('charge commutant',L,kind,'dimension',sum(s<1e-10),'first positive %.7g'%s[-2])
            assert s[-2]>1e-6 and s[-1]<1e-10


if __name__=='__main__':
    for l in (8,16,24):
        for k in 'CQ':
            for p in (0.,.2,1.,2.):
                reduce(l,k,p)
    localized_charge()
