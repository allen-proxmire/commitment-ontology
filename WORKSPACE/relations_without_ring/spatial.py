"""Spatial sign Hamiltonian. Static symmetry and one-loop additive mass tests."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad_vec

X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
B=np.kron(Z,np.eye(2))
A=np.array([np.kron(X,i) for i in (X,Y,Z)])
I=np.eye(4)
G=np.kron(X,np.eye(2))


def sign(h):
    e,v=np.linalg.eigh(h)
    return (v*np.sign(e))@v.conj().T


def lift(t,kind):
    return .5*t if kind=='C' else 2/9*t**2


def loop(n,kind,M=.5,improved=True):
    # Fold the zone into the octant. Cubic map resolves k=0.
    x,w=leggauss(n)
    u=(1+x)/2
    k=np.pi*u**3
    w=1.5*w*u**2
    result=np.zeros(5)
    for i in range(0,n,8):
        p=np.array(np.meshgrid(k[i:i+8],k,k,indexing='ij'))
        wt=w[i:i+8,None,None]*w[None,:,None]*w[None,None,:]
        hat=2*np.sin(p/2)
        t=hat**2/2
        f2=1+t/6 if improved else np.ones_like(t)
        om=np.sqrt(np.sum(hat**2*f2,axis=0))
        s=np.sin(p)
        mass=lift(t,kind).sum(axis=0)-M
        r=np.sqrt((s*s).sum(axis=0)+mass**2)
        # Stable at small momentum.
        en=M*np.sqrt(((s/r)**2).sum(axis=0)+(1+mass/r)**2)
        c=np.cos(p/2)
        b=lift(t,kind)/hat
        # V=M/(M+r) (J+beta J S), J=c alpha_j+b beta.
        # Tr(V V*)/4 from Clifford algebra.
        q=2*(M/(M+r))**2*((c*c+b*b)*(1-mass/r)+2*b*(c*s+b*mass)/r)
        total=(q/f2).sum(axis=0)
        # Feynman gauge contact, spatial exchange, temporal exchange.
        contact=total/(4*M*om)
        exchange=-contact*en/(om+en)
        temporal=en/(4*M*om*(om+en))
        # Coulomb gauge transverse and instantaneous parts.
        transverse=(total-en**2/om**2)/(4*M*(om+en))
        coul=en/(4*M*om**2)
        assert np.min(transverse)>-1e-10
        result+=np.array([np.sum(wt*z) for z in (contact,exchange,temporal,transverse,coul)])
    assert abs(sum(result[:3])-sum(result[3:]))<1e-12
    return result


def check(k,kind,M=.5):
    # Independently differentiate the matrix sign and integrate the loop frequency.
    t=1-np.cos(k)
    hat=2*np.sin(k/2)
    f2=1+t/6
    om=np.linalg.norm(hat*np.sqrt(f2))
    mass=lift(t,kind).sum()-M
    K=sum(a*x for a,x in zip(A,np.sin(k)))+mass*B
    r=np.linalg.norm(K[:,0])
    S=sign(K)
    H=M*(B+S)
    en=np.linalg.norm(H[:,0])
    c=np.cos(k/2)
    b=lift(t,kind)/hat
    J=[c[i]*A[i]+b[i]*B for i in range(3)]
    V=[M/(M+r)*(j+B@j@S) for j in J]
    assert np.linalg.norm(sum(x*v for x,v in zip(hat,V))-H)<1e-12
    unit=I
    def tr(mat):
        return np.trace(B@mat).real/4
    err=0.
    contact=0.
    q=0.
    for i,v in enumerate(V):
        # Off-diagonal perturbation connecting 0 and k.
        # A direct second-order shift of K has zero beta trace in sign(K) at 0.
        def h(z):
            pair=np.block([[-M*B,z*J[i]],[z*J[i],K]])
            return M*(np.kron(np.eye(2),B)+sign(pair))
        eps=.0003
        def fd(d):
            shift=h(d)
            return shift[:4,4:]/d,tr(shift[:4,:4])/d**2
        v1,d1=fd(eps)
        v2,d2=fd(2*eps)
        val=(4*d1-d2)/3
        err=max(err,np.linalg.norm((4*v1-v2)/3-v))
        power=np.trace(v@v.conj().T).real/4
        err=max(err,abs(val-power/(2*M)))
        assert abs(tr(v@H@v.conj().T)-power*en**2/(2*M))<1e-12
        contact+=val/f2[i]
        q+=power/f2[i]
    def integrand(x):
        prop=np.linalg.inv(1j*x*unit+H)
        return (contact+tr(prop)-sum(tr(v@prop@v.conj().T)/g for v,g in zip(V,f2)))/(2*np.pi*(om*om+x*x))
    scalar=2*(M/(M+r))**2*((c*c+b*b)*(1-mass/r)+2*b*(c*np.sin(k)+b*mass)/r)
    assert abs(sum(scalar/f2)-q)<1e-12
    longitudinal=sum(x*v for x,v in zip(hat,V))/om
    assert abs(np.trace(longitudinal@longitudinal.conj().T).real/4-en**2/om**2)<1e-12
    direct=quad_vec(integrand,-np.inf,np.inf,epsabs=1e-11)[0]
    pred=(q+en/om)/(4*M*(om+en))
    assert err<2e-7 and abs(direct-pred)<1e-7
    return err,abs(direct-pred)


def static(kind):
    # Arbitrary fixed links, followed by a time-dependent change.
    n=3
    N=n**3
    rng=np.random.default_rng(492)
    ids=np.arange(N).reshape((n,)*3)
    M=.5
    ident=np.eye(N)
    beta=np.kron(B,ident)
    gamma=np.kron(G,ident)
    theta=rng.normal(size=(3,N))*.085
    def build(phases):
        h=-M*beta
        for i,phase in enumerate(phases):
            shift=np.exp(1j*phase[:,None])*ident[np.roll(ids,-1,axis=i).ravel()]
            diff=ident-(shift+shift.conj().T)/2
            w=diff/2 if kind=='C' else 2/9*diff@diff
            h=h+np.kron(A[i],(shift-shift.conj().T)/(2j))+np.kron(B,w)
        ham=M*(beta+sign(h))
        axial=gamma@(np.eye(4*N)-beta@ham/(2*M))
        return ham,axial
    h,q=build(theta)
    norm=lambda a:np.linalg.norm(a,2)
    comm=norm(h@q-q@h)
    circle=norm(q@q+h@h/(4*M*M)-np.eye(4*N))
    ch=rng.normal(size=N)
    unitary=np.kron(I,np.diag(np.exp(1j*ch)))
    theta2=np.array([theta[i]+ch-ch[np.roll(ids,-1,axis=i).ravel()] for i in range(3)])
    gp,_=build(theta2)
    gauge=norm(gp-unitary@h@unitary.conj().T)
    theta[0,0]+=.05
    _,q2=build(theta)
    assert max(comm,circle,gauge)<1e-12
    print(kind,'static commutator, circle, gauge error, change in Q after link change',
          *['%.5g'%z for z in (comm,circle,gauge,norm(q2-q))])


if __name__=='__main__':
    rng=np.random.default_rng(47)
    for kind in 'CQ':
        static(kind)
        print('direct sign and frequency max errors',
              np.max([check(k,kind) for k in rng.uniform(.03,3.1,(14,3))],axis=0))
        print('kind M improved n contact spatial temporal transverse Coulomb total per e^2')
        for m,imp in ((.5,True),(.5,False),(.35,True),(.65,True)):
            for n in (16,28,44,60) if m==.5 and imp else (44,):
                row=loop(n,kind,m,imp)
                print(kind,m,imp,n,*['%.9f'%x for x in row], '%.9f'%sum(row[:3]))
