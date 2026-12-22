"""Closed ring slice of the earlier singlet toy, no dynamical gauge field."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'returns'))
from singlets import matrix,pairs,folded,bdg

R=.5
B=.5
E5=np.eye(5)[4]
P=np.diag([0.,0.,0.,1.])
Z=np.diag([-1.,1.,-1.,1.])
C=np.diag([1.,0.,1.],1)
C+=C.T.copy()
M=np.zeros((4,4))
M[1,2]=M[2,1]=B


def rotation(a):
    u=np.eye(5)
    u[3:,3:]=[[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]
    return u


def rep(g):
    # Real subgroup on the last two coordinates. 1 plus 5-bar plus 10.
    d=np.eye(16)
    d[1:6,1:6]=g
    for i,(a,b) in enumerate(pairs,6):
        for j,(c,e) in enumerate(pairs,6):
            d[i,j]=g[a,c]*g[b,e]-g[a,e]*g[b,c]
    return d


def normal(shift):
    # Shift includes the link, sin k is signed along a single axis.
    ds=(shift-shift.conj().T)/(2j)
    dw=np.eye(len(shift))-(shift+shift.conj().T)/2
    return np.kron(ds,Z)+R*np.kron(dw,C)+np.kron(np.eye(len(shift)),M)


def spectrum(h,p):
    a=bdg(h,p)
    assert np.allclose(a,a.conj().T)
    return np.abs(np.linalg.eigvalsh(a))


def helix(n,m):
    # Rotate to constant X and a uniform transported step g. Closure
    # imposes integral winding m. All ring momenta, ky=kz=0.
    step=2*np.pi*m/n
    u=rep(rotation(step))
    p=np.kron(matrix(E5),P)
    return np.sort(np.concatenate([spectrum(normal(np.exp(2j*np.pi*k/n)*u),p)
                                  for k in range(n)]))


def realspace(n,m,carry=False):
    # Independent coordinate check. When carry=True rotate the original
    # hopping links as well, leaving a covariantly constant field.
    shift=np.zeros((16*n,16*n))
    field=np.zeros_like(shift)
    step=2*np.pi*m/n
    for j in range(n):
        row=slice(16*j,16*(j+1))
        k=(j+1)%n
        col=slice(16*k,16*(k+1))
        g=rotation(j*step)
        field[row,row]=matrix(g@E5).real
        assert np.allclose(field[row,row],rep(g)@matrix(E5)@rep(g).T)
        shift[row,col]=rep(g@rotation(-k*step)) if carry else np.eye(16)
    return np.sort(spectrum(normal(shift),np.kron(field,P)))


if __name__=='__main__':
    assert np.allclose(helix(2,1),folded(1))
    for n,m in [(4,1),(4,2),(6,1),(6,2)]:
        assert np.allclose(realspace(n,m),helix(n,m))
        assert np.allclose(realspace(n,m,True),helix(n,0))
    print('folded extreme and four independent real-space tests with both link choices passed')
    for n in (16,32):
        base=helix(n,0)
        print('N',n,'winding, degrees, cost per link, total, zeros, 33rd, uniform lower bound')
        for m in range(n//2+1):
            a=2*np.pi*m/n
            cost=1-np.cos(a)
            v=helix(n,m)
            lower=max(0,base[32]-(1+R)*np.sqrt(2*cost))
            assert v[32]>=lower-1e-10 and np.allclose(v,helix(n,-m))
            print(m,360*m/n,round(float(cost),8),round(float(cost*n),8),
                  int(sum(v<1e-9)),round(float(v[32]),9),round(float(lower),8))
    for n in (4,8,16,32,64):
        g=helix(n,0)[32]
        print('N, reference 33rd, sufficient local price below',n,
              round(float(g),9),round(float(g*g/(2*(1+R)**2)),10))


def character(n,m):
    # Find the full eigenspace at the 33rd absolute energy. Average
    # projections over degeneracies, both particle and hole coordinates.
    u=rep(rotation(2*np.pi*m/n))
    p=np.kron(matrix(E5),P)
    data=[]
    for k in range(n):
        h=normal(np.exp(2j*np.pi*k/n)*u)
        eig,vec=np.linalg.eigh(bdg(h,p))
        mass=np.sum(abs(vec.reshape(32,4,-1))**2,axis=0)
        assert np.allclose(mass.sum(axis=0),1)
        data.extend(zip(abs(eig),mass.T))
    data.sort(key=lambda r:r[0])
    val=data[32][0]
    group=[w for v,w in data if abs(val-v)<1e-9]
    return val,len(group),np.mean(group,axis=0)


if __name__=='__main__':
    corner=C+M+1j*P
    a=4*corner.conj().T@corner-np.eye(4)
    assert np.allclose([np.linalg.det(a[:j,:j]) for j in range(1,5)],[3,12,32,0])
    print('bound on max link cost for non-L weight under half at energy .01',
          ((np.sqrt(.1)-.01)/1.5)**2/2)
    print('32 ring m, energy 33, multiplicity, L R Lprime Rprime weights')
    for m in range(17):
        e,num,mass=character(32,m)
        assert abs(e-helix(32,m)[32])<1e-9
        print(m,round(float(e),9),num,*[round(float(v),8) for v in mass])
