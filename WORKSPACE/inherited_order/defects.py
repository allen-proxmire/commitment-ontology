"""Static planar turns of the previous singlet model, transverse momenta zero."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'traveling_cues'))
from gradient import normal,rotation,rep,E5,matrix,bdg,helix,P


def full(theta):
    # Initial coordinates. Identity links, varying pair fields.
    n=len(theta)
    shift=np.roll(np.eye(n),-1,axis=0)
    field=np.zeros((16*n,16*n))
    for j,x in enumerate(theta):
        field[16*j:16*j+16,16*j:16*j+16]=matrix(rotation(x)@E5).real
    H=bdg(normal(np.kron(shift,np.eye(16))),np.kron(field,P))
    return np.sort(abs(np.linalg.eigvalsh(H)))


def reduced(theta,sign=1):
    n=len(theta)
    shift=np.roll(np.eye(n),-1,axis=0)
    twist=np.roll(theta,-1)-theta
    a=normal(shift)
    b=normal(np.diag(np.exp(1j*sign*twist))@shift)
    d=np.kron(np.eye(n),P)
    return np.block([[a,d],[d,-b]])


def summary(theta,check=False):
    n=len(theta)
    H=reduced(theta)
    e,v=np.linalg.eigh(H)
    e=abs(e)
    order=np.sort(e)
    if check:
        assert np.allclose(order,np.sort(abs(np.linalg.eigvalsh(reduced(theta,-1)))))
        assert np.allclose(np.repeat(order,16),full(theta))
    group=abs(e-order[2])<1e-10
    w=np.sum(abs(v[:,group].reshape(2,n,4,-1))**2,axis=0).mean(axis=-1)
    assert np.isclose(w.sum(),1)
    sites=w.sum(axis=1)
    cost=sum(1-np.cos(theta-np.roll(theta,1)))
    return np.array([cost,(e<1e-9).sum()*16,order[2],w[:,3].sum(),1/(sites@sites),max(sites)])


def spread(n,budget):
    # Zero net winding, equal link cost, forward then backward.
    return np.minimum(np.arange(n),n-np.arange(n))*np.arccos(1-budget/n)


def patch(n,width,angle=np.pi):
    return angle*(np.arange(n)<width)


def extra_profile(theta):
    # Remove the two analytically known ordinary L solutions
    # from the full zero eigenspace of this reduced block.
    n=len(theta)
    H=reduced(theta)
    eig,v=np.linalg.eigh(H)
    z=v[:,abs(eig)<1e-10]
    a=np.zeros((8*n,2),complex)
    a[:4*n:4,0]=1/np.sqrt(n)
    a[4*n::4,1]=np.exp(-1j*theta)/np.sqrt(n)
    assert np.max(abs(H@a))<1e-10
    assert np.max(abs(z@(z.conj().T@a)-a))<1e-9
    assert z.shape[1]==4
    w=(abs(z)**2).sum(axis=1)-(abs(a)**2).sum(axis=1)
    w=w.reshape(2,n,4).sum(axis=0)/2
    assert w.min()>-1e-9 and np.isclose(w.sum(),1)
    sites=w.sum(axis=1)
    return w[:,3].sum(),1/(sites@sites),sites


def line(label,z):
    print(label,*[round(float(u),10) for u in z])


if __name__=='__main__':
    for theta in (np.array([0,.2,-.3,1.8]),np.array([0,1.5,0.,0.,0.]),
                  np.array([1.,0.,.4,-1.,1.,.1]),patch(8,4)):
        summary(theta,True)
    print('full spectrum comparison passed for N=4,5,6,8')
    for n in [16,32]:
        for m in [0,1,n//4,n//2]:
            approx=np.repeat(np.sort(abs(np.linalg.eigvalsh(reduced(2*np.pi*m*np.arange(n)/n)))),16)
            assert np.allclose(approx,helix(n,m))
    print('uniform comparison passed, two lengths and four windings each')
    print('case cost zeros E33 mirror_fraction effective_sites largest_site')
    for n in (16,24,32,48,64):
        line(f'N{n}:spread',summary(spread(n,4)))
        line(f'N{n}:eight',summary(patch(n,8)))
        if n==32:
            for l in range(1,17):
                line(f'N32:width{l}',summary(patch(32,l)))
        weight,size,sites=extra_profile(patch(n,n//2))
        line(f'N{n}:extra_mirror_size_boundary_mass',
             (weight,size,sites[[0,n//2-1,n//2,n-1]].sum()))
        if n==32:
            line('profile',sites)
    for angle in [150,165,175,178,179,179.9,180]:
        x=patch(32,8,np.deg2rad(angle))
        z=summary(x)
        line(f'width8:{angle}',z)
        assert np.allclose(z,summary(np.roll(x,7)))
        assert np.allclose(z,summary(-x))
        if angle==180:
            assert z[2]<.01 and z[3]>.6 and z[4]<6
    for m in [1,2,12]:
        # One reference at exactly the cost of the corresponding winding.
        total=32*(1-np.cos(2*np.pi*m/32))
        line(f'uniform_m{m}',summary(2*np.pi*m*np.arange(32)/32))
        if total<4:
            line(f'equal_budget_m{m}',summary(patch(32,8,np.arccos(1-total/2))))
    print('half-ring symmetry check (N, residual antisymmetry, reduced D nullity)')
    for n in (8,16,24,32,48,64):
        shift=np.roll(np.eye(n),-1,axis=0)
        h=normal(shift)
        t=np.roll(np.eye(n),n//2,axis=0)
        J=np.kron(t,np.diag([-1.,1.,-1.,1.]))
        sign=np.where(np.arange(n)<n//2,-1.,1.)
        Q=np.kron(np.diag(sign),P)
        D=h+1j*Q
        K=D@J
        defect=np.max(abs(K+K.T))
        assert defect<1e-12
        zero=np.zeros(4*n)
        zero[::4]=1
        assert np.max(abs(D@zero))<1e-12
        sv=np.linalg.svd(D,compute_uv=False)
        assert np.allclose(np.sort(np.repeat(sv,2)),
                           np.sort(abs(np.linalg.eigvalsh(reduced(patch(n,n//2))))))
        print(n,float(defect),int(sum(sv<1e-10)))
    for k in (1,2,4,8,16):
        # Spread each of two boundaries over k links at the same cost.
        a=np.arccos(1-2/k)
        bends=np.zeros(32)
        bends[:k]=a
        bends[16:16+k]=-a
        line(f'32:links_per_boundary{k}',summary(np.cumsum(bends)))
