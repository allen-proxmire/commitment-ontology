"""Unit edge cost, infinite longitudinal direction. No input area function."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'pair_exchange'))
from pair import K,R,k,r
from math import pi,asinh,sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

g0=2*pi/137
def modes(d,nodes=96,width=None):
    if width is not None:
        y=2*pi*np.arange(width)/width
        Y,Z=np.meshgrid(y,y)
        return 2*np.arcsinh(np.hypot(np.sin(Y/2),np.sin(Z/2))).ravel(),np.full(width**2,1/width**2)
    if d==1:return np.array([0.]),np.array([1.])
    x,w=roots_legendre(nodes)
    x=(x+1)/2; w=w/2
    if d==2:return 2*np.arcsinh(np.sin(x*pi/2)),w
    # One ordered triangle of the transverse quadrant. y=pi*u, z=pi*u*v.
    Y=pi*x[:,None]; Z=Y*x[None,:]
    alpha=2*np.arcsinh(np.hypot(np.sin(Y/2),np.sin(Z/2)))
    return alpha.ravel(),(2*x[:,None]*w[:,None]*w[None,:]).ravel()

def spread(n,mode):
    a,w=mode
    nz=a!=0
    den=np.where(nz,np.sinh(a),1.)
    cost=np.where(nz,-np.expm1(-n*a)/den,n)
    extra=np.exp(-n*a)*2/(1+np.exp(a))
    return w@cost,w@extra

def energy(n,cost,g=g0):
    H=K/n+g*cost*R
    vac=np.linalg.eigvalsh(H)[0]
    return np.linalg.eigvalsh(k/n+g*cost*r)-vac

def finite(shape,n):
    # Periodic box. Direct grounded graph solve, for an independent check.
    ids=np.arange(np.prod(shape)).reshape(shape)
    a=np.tile(ids.ravel(),len(shape))
    b=np.concatenate([np.roll(ids,-1,axis=i).ravel() for i in range(len(shape))])
    X=coo_matrix((np.ones(len(a)),(a,b)),shape=(ids.size,ids.size)).tocsr()
    X=X+X.T
    from scipy.sparse import eye
    L=2*len(shape)*eye(ids.size,format='csr')-X
    q=np.zeros(ids.size); q[0]=1; q[ids[n].flat[0]]=-1
    v=np.r_[spsolve(L[:-1,:-1],q[:-1]),0.]
    assert np.max(abs(L@v-q))<1.e-10
    assert abs((v[a]-v[b])@(v[a]-v[b])-v@q)<1.e-10
    alpha,w=modes(3,width=shape[1])
    N=shape[0]; y=2*pi*np.arange(N)/N
    z=np.cosh(alpha)[:,None]-np.cos(y[None,:])
    z[0,0]=1
    spec=w@np.mean((1-np.cos(n*y))/z,axis=1)
    assert abs(spec-q@v)<1.e-11
    return spec

def results(maxn=512):
    rows={}
    for name,mode in [('line',modes(1)),('plane',modes(2)),('cubic',modes(3))]+[
            ('tube'+str(w),modes(3,width=w)) for w in (4,8,16,32)]:
        rows[name]=np.array([(n,c,s,*energy(n,c)) for n in range(1,maxn+1)
                              for c,s in [spread(n,mode)]])
    return rows

if __name__=='__main__':
    print('unit current. n, electrical cost, next increment, n(n+1) increment, upper excitation energy')
    rows=results()
    for name,A in rows.items():
        print(name)
        assert np.max(abs(np.diff(A[:,1])-A[:-1,2]))<1e-10
        for i in (1,2,8,32,128,512):
            n,c,s,l,h=A[i-1]
            print(i,*(f'{x:.10g}' for x in [c,s,s*n*(n+1),h]))
        idx=A[:,4].argmin()
        print('upper min in scan',idx+1,'positive increments',sum(np.diff(A[:,4])>0).item())
    for d,name in enumerate(('line','plane','cubic'),1):
        assert abs(rows[name][0,1]-1/d)<1e-12
        print(name,'direct flux at separation 1, marginal cost of changing just direct edge',1/d,1/d**2)
    err=0
    for d in (2,3):
        a=modes(d,96);b=modes(d,180)
        for i in (1,8,32,128,512):
            err=max(err,max(abs(np.subtract(spread(i,a),spread(i,b)))))
    print('quadrature check 96 vs 180, max absolute discrepancy',err)
    assert err<1e-7
    for N in (12,24,48,96):
        print('periodic length, width 4, separation 3, direct solve',N,finite((N,4,4),3))
    print('infinite width-4 tube',spread(3,modes(3,width=4))[0])
    c=sqrt(2)*asinh(sqrt(2))/pi
    bound=1/(pi*c*c)
    print('cubic: c, increment bound coefficient, g bound for outward, g0 times coefficient',c,bound,.5/bound,g0*bound)
    assert g0*bound<.5
    for g in (g0,.5,2.,8.):
        A=rows['cubic']
        e=np.array([energy(n,Rn,g)[1] for n,Rn in A[:,:2]])
        print('cubic g, lowest upper within scan, last discrete change times n(n+1)',g,1+e.argmin(),(e[-1]-e[-2])*512*511)
    # Shunt check: hold the rest of a large finite network unchanged as
    # only one edge's electric coefficient goes from one to L.
    N=18
    for d in (2,3):
        ids=np.arange(N**d).reshape((N,)*d)
        a=np.tile(ids.ravel(),d)
        b=np.concatenate([np.roll(ids,-1,axis=i).ravel() for i in range(d)])
        q=np.zeros(ids.size);q[a[0]]=1.;q[b[0]]=-1.
        shunt=d*N**d/(N**d-1)-1
        for length in (1.,2.,6.):
            weight=np.ones(len(a));weight[0]=1/length
            lap=coo_matrix((np.r_[weight,weight,-weight,-weight],
                          (np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(ids.size,ids.size)).tocsr()
            v=np.r_[spsolve(lap[:-1,:-1],q[:-1]),0.]
            assert abs(q@v-length/(1+shunt*length))<1e-11
            print('single bond d,L, direct finite, infinite formula',d,length,q@v,length/(1+(d-1)*length))
