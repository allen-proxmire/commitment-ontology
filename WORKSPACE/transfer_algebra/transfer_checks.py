"""Finite transfer algebra desk checks. No new CO rule.
Requires NumPy and SciPy. All variables are dimensionless."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from itertools import product

EPS = 1e-9
rng = np.random.default_rng(19)

def seminorm(K,f):
    return np.linalg.norm(K*(f[None,:]-f[:,None]),2)

def min_norm(K,a,b):
    """Independent optimization with endpoint difference 1."""
    n=len(K)
    inside=[i for i in range(n) if i not in [a,b]]
    def obj(z):
        f=np.zeros(n); f[b]=1; f[inside]=z
        return seminorm(K,f)
    if not inside:
        return obj([])
    opts=[minimize(obj,z,method='Powell',options={'xtol':1e-12,'ftol':1e-13})
          for z in [np.full(len(inside),.5),*rng.uniform(0,1,(5,len(inside)))]]
    return min(o.fun for o in opts)

def path(N,w=1):
    A=np.zeros((N+1,N+1),complex)
    for i in range(N): A[i,i+1]=A[i+1,i]=w
    return A

print('0. Bare-stock vs coherent pattern test (conditional identification)')
# Hamiltonian sigma_x, state (1,+/-i)/sqrt(2); identical occupations.
X=np.array([[0,1],[1,0]],complex)
for sign in [1,-1]:
    psi=np.array([1,sign*1j])/np.sqrt(2); dot=-1j*X@psi
    drho=2*np.real(psi.conj()*dot)
    assert np.allclose(abs(psi)**2,[.5,.5])
    assert np.allclose(drho,[sign,-sign])
    print('  same stock (.5,.5); phase sign',sign,'coherent occupation derivative',drho)
print('  P1 net flux at equal free amounts = 0')
# Same spectrum but different record projector relation.
Z=np.diag([1.,-1.])
W=np.array([[1,1],[1,-1]])/np.sqrt(2)
assert np.allclose(W@Z@W.conj().T,X)
print('  one invariant spectrum, two choices of local record algebra:'
      ' diagonal off-block 0, rotated off-block 1')
print()

print('1. Transfer composition and generator ambiguity')
X=np.array([[0,1],[1,0]],complex)
B=expm(-1j*np.pi*X/4)
V=np.diag([1,-1])
U=B.conj().T@B
Uphase=B.conj().T@V@B
print('  unperturbed endpoint transfer',abs(U[1,0])**2)
print('  with intervening relative phase',abs(Uphase[1,0])**2)
assert np.allclose(U,np.eye(2)) and np.isclose(abs(Uphase[1,0])**2,1)
K2=np.pi*(np.eye(2)+X)    # eigenvalues zero and 2*pi
assert np.allclose(expm(-1j*K2),np.eye(2))
print('  identity transfer: log K=0 or 2pi P+; off-diagonal',K2[0,1].real)
print('  latter operator distance',1/seminorm(K2,np.array([0.,1.])))
assert np.isclose(1/seminorm(K2,np.array([0.,1.])),1/np.pi)

print('\n2. Exact uniform path certificate: d_operator vs additive d_edge')
for N in [1,2,3,4,5,7,10,20,100]:
    # N edges, N+1 vertices; use w=1. For N odd a perfect matching.
    n=N+1; a=(n+1)//2; b=n//2
    if n%2==0:
        x=np.array([1. if j%2==0 else 0. for j in range(N)])
    else:
        k=b
        x=np.array([v/np.sqrt(k*(k+1)) for j in range(1,k+1) for v in (k+1-j,j)])
    K=path(N)
    f=np.r_[0,np.cumsum(x)]
    exact=np.sqrt(a*b)
    assert np.isclose(seminorm(K,f),1)
    assert np.isclose(f[-1],exact)
    # In path there is a gauge for i[K,F] that is a positive bipartite adjacency.
    # Its norm bounds sum x by Cauchy-Schwarz on the two bipartitions.
    # Optimize independently in small cases.
    if N<=5:
        d_opt=1/min_norm(K,0,N)
        assert np.isclose(d_opt,exact,rtol=1e-7)
    print(f'  {N:3d} edges: {exact:.10f} ; additive {N}; ratio={exact/N:.10f}')

print('\n3. Square with same edge magnitudes, different U(1) loop phase')
for phi in [0,np.pi/3,np.pi/2,np.pi]:
    K=np.zeros((4,4),complex)
    for i,j in [(0,1),(1,2),(2,3)]: K[i,j]=K[j,i]=1
    K[3,0]=np.exp(1j*phi); K[0,3]=K[3,0].conj()
    f=np.array([0.,.5,1.,.5])
    L=np.sqrt((1+abs(np.cos(phi/2)))/2)
    exact=1/L
    assert np.isclose(seminorm(K,f),L)
    assert np.isclose(1/min_norm(K,0,2),exact,rtol=1e-8)
    D=np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,4)))
    assert np.isclose(seminorm(D@K@D.conj().T,f),L)
    mass=np.diag(rng.normal(size=4))
    assert np.isclose(seminorm(K+mass,f),L)
    p=rng.permutation(4)
    assert np.isclose(seminorm(K[np.ix_(p,p)],f[p]),L)
    print(f'  flux/pi={phi/np.pi:.6f}, d_operator={exact:.10f}, d_edge=2')

print('\n4. Current free Wilson generator: uniform affine commutator norm')
# K(k) is dimensionless C6. L(v) = sup_k ||v.grad_k K||, from Clifford identity.
# Exact bound uses Cauchy-Schwarz, equality at k=0 for 3r^2<=1.
ks=np.vstack([rng.uniform(-np.pi,np.pi,(10000,3)),np.zeros((1,3)),
              np.full((1,3),np.pi/2)])
s=np.sin(ks); c=np.cos(ks)
for r in [.5, .8]:
    for v in [np.array([1.,0,0]),np.ones(3)/np.sqrt(3),np.array([1.,2.,3.])/np.sqrt(14)]:
        L=np.sqrt(np.sum((c*v)**2,axis=1)+r*r*(s@v)**2)
        observed=L.max()
        if r==.5: assert np.isclose(observed,1)
        print(f'  r={r} slope={np.round(v,4)} max={observed:.10f}')
print('\nAll desk checks passed; exact scopes and limits in note.')
