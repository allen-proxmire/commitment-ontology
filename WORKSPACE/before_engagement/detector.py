"""Explicit conditional B marker, later contact and completion. No early clicks."""
from setup_pair import np, rho, timing, operators
from window import gap
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammainc

X=np.array([[0,1],[1,0]])
I=np.eye(2)

def prob(d):
    return float(np.trace(E@rho(d)).real)

E=sum(timing(operators((1,4)),.5)[:2])

def marker(sign,alpha):
    # Remove common phase, center two conditional rotations about zero.
    return np.array([np.cos(alpha/4),sign*np.sin(alpha/4)])

def projector(u):
    return np.outer(u,u.conj())

def effect_root(A):
    w,V=np.linalg.eigh(A)
    assert min(w)>0
    return (V*np.sqrt(w))@V.conj().T

def coherent(d,alpha):
    # Separate the two possible values of the time predicate from B.
    # The rotations can be undone, followed by inverse of the first block.
    u=np.array([np.cos(np.deg2rad(d)),1j*np.sin(np.deg2rad(d))])
    h,g=effect_root(E),effect_root(I-E)
    W=np.block([[g,-h],[h,g]])
    c,s=np.cos(alpha/4),np.sin(alpha/4)
    R=np.array([[c,-s],[s,c]])
    z=np.zeros((4,4))
    C=np.block([[np.kron(I,R.T),z],[z,np.kron(I,R)]])
    V=C@np.kron(W,I)
    start=np.kron(np.r_[u,0*u],[1.,0.])
    state=V@start
    assert np.linalg.norm(V.conj().T@state-start)<1e-12
    m=state.reshape(4,2)
    b=m.T@m.conj()
    brute=(1-prob(d))*projector(marker(-1,alpha))+prob(d)*projector(marker(1,alpha))
    assert np.linalg.norm(b-brute)<1e-12
    return b

def complete(T,n=50,v=.05,gamma=1.,drive=0):
    # One broad opening, n serial autonomous deliveries. An absorbing
    # comparison for readout AFTER the reversible part is over.
    if v>=gamma/4 or drive>=n:
        return 0.
    rate=4*v*v/gamma
    assert drive==0
    A=np.zeros((n+2,n+2))
    for i in range(n+1):
        k=rate if i==0 else .01
        A[i,i]=-k
        A[i+1,i]=k
    y=expm_multiply(A*T,np.eye(n+2)[:,0])
    assert min(y)>-1e-13 and abs(sum(y)-1)<1e-12
    if abs(rate-.01)<1e-14:
        assert abs(y[-1]-gammainc(n+1,.01*T))<1e-12
    return float(y[-1])

if __name__=='__main__':
    print('probability of A4 by 9, probabilistic clock',*[round(prob(d),9) for d in (81,82)])
    for n in [10,50,100]:
        print('N, completion by 3000, 5100, 6000, 10000',n,
              *[round(complete(t,n),10) for t in [3000,5100,6000,10000]])
    assert complete(6000,v=.25)==complete(6000,drive=50)==0
    eta=complete(6000)
    print('width fails or all deliveries driven: no qualifying completion in this comparator')
    print('angle; optimal conditional success, contrast, delayed yes gaps for sharp and probabilistic inputs, sharp mixture gap')
    for alpha in [0,float(gap)*.001,float(gap)*.1,float(gap),np.pi/2,np.pi]:
        l,h=[marker(s,alpha) for s in (-1,1)]
        D=np.sin(alpha/2)
        visibility=abs(l@h)
        assert abs(D**2+visibility**2-1)<1e-12
        assert abs(.5*sum(abs(np.linalg.eigvalsh(projector(l)-projector(h))))-D)<1e-12
        plus=(I+X)/2
        r={d:eta*np.trace(plus@coherent(d,alpha)).real for d in (81,82,171,172)}
        assert abs(r[81]+r[171]-r[82]-r[172])<1e-12
        assert abs((r[82]-r[81])-eta*D*(prob(82)-prob(81)))<1e-12
        assert abs(r[82]-r[81])<=np.sin(np.pi/180)
        print(*[round(float(x),10) for x in
                (alpha,(1+D)/2,visibility,eta*D,r[82]-r[81],eta*D/2)])
    # Continuous inputs around the known sharp boundary.
    G=operators((1,4))
    def early(d):
        return next(i for i,g in enumerate(G,1) if np.trace(rho(d)@g).real>=4)<=9
    for d in [81,82,171,172]:
        assert early(d)==(d!=81)
    a,b=81.,82.
    for _ in range(44):
        mid=(a+b)/2
        if early(mid):
            b=mid
        else:
            a=mid
    print('sharp boundary in degrees',round(mid,10))
    for size in [1,.1,.01,.001,.0001]:
        assert not early(mid-size/2) and early(mid+size/2)
        print('separation, maximum yes gap for a quantum measurement',size,round(float(np.sin(np.deg2rad(size))),10))
