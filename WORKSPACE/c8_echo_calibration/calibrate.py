"""Exact small-cluster calibration, not a CO simulation or adamantane fit."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import gammaln

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
I=np.eye(2)
def check(a,b,tol=1e-9):
    np.testing.assert_allclose(a,b,atol=tol,rtol=0)
def local(L,j,m):
    p=np.array([[1.]])
    for i in range(L):p=np.kron(p,m if i==j else I)
    return p
def sec(L,edges):
    xs=[local(L,i,X) for i in range(L)]
    ys=[local(L,i,Y) for i in range(L)]
    zs=[local(L,i,Z) for i in range(L)]
    H=sum(d*(2*zs[i]@zs[j]-xs[i]@xs[j]-ys[i]@ys[j])/4 for i,j,d in edges)
    return H,sum(xs)/2,sum(zs)/2,zs
def dipole(points,b):
    b=np.asarray(b,dtype=float);b/=np.linalg.norm(b)
    edges=[]
    for i,p in enumerate(points):
        for j,q in enumerate(points[:i]):
            r=np.array(p)-np.array(q);dist=np.linalg.norm(r)
            d=(1-3*(r@b/dist)**2)/dist**3
            edges.append((j,i,d))
    return edges
def moment(G,O):
    return np.linalg.norm(G@O-O@G,'fro')**2/np.linalg.norm(O,'fro')**2
def distribution(O,G):
    v,Q=eigh(G)
    B=Q.conj().T@O@Q
    q=np.rint(v[:,None]-v[None,:]).astype(int)
    check(v[:,None]-v[None,:],q)
    intens=np.bincount((q-q.min()).ravel(),weights=abs(B).ravel()**2)
    intens/=intens.sum()
    orders=np.arange(q.min(),q.max()+1)
    return orders,intens
def run(name,L,edges,rows):
    dim=2**L
    H,Gx,Gz,zs=sec(L,edges)
    check(H@Gz-Gz@H,0)
    sq=sum(d*d for i,j,d in edges)
    # Normalize evolution by RMS coupling per spin; no fitting.
    unit=np.sqrt(sq/L)
    w,V=eigh(H/unit)
    # Hamming distance between every pair of z-occupation states.
    bits=np.array([[(b>>i)&1 for i in range(L)] for b in range(dim)])
    hd=np.abs(bits[:,None,:]-bits[None,:,:]).sum(axis=2)
    def calc(t):
        U=(V*np.exp(-1j*t*w))@V.conj().T
        O=U@Gx@U.conj().T
        P=abs(U)**2
        D=np.sum(hd*P)/(2*dim)
        # Same quantity from average normalized longitudinal autocorrelation.
        zvals=np.array([np.diag(z).real for z in zs])
        Cz=np.einsum('ib,bc,ic->',zvals,P,zvals)/(dim*L)
        check(D,L*(1-Cz)/4)
        M=moment(Gx,O)
        check(moment(Gz,O),1)
        echo=np.trace(Gx@(U.conj().T@O@U)).real/np.trace(Gx@Gx).real
        check(echo,1)
        return U,O,M,D,Cz
    tiny=1e-4
    _,_,m,d,_=calc(tiny)
    # H scaled so sum of squared couplings / L = 1.
    check(m/tiny**2,18,1e-5);check(d/tiny**2,L/8,1e-6)
    print(f"{name}, L={L}, RMS scale={unit:.8f}: M2/t²={m/tiny**2:.6f}, (D/L)/t²={d/L/tiny**2:.6f}")
    for t in [0.,.1,.25,.5,1.,2.,3.,4.]:
        U,O,M,D,C=calc(t)
        # Reproduce phase-encoding and Fourier decomposition at one time.
        if t==1.:
            q,p=distribution(O,Gx)
            check(np.sum(q*q*p),M)
            phases=2*np.pi*np.arange(2*L+1)/(2*L+1)
            v,Q=eigh(Gx)
            S=[]
            for phi in phases:
                R=(Q*np.exp(-1j*phi*v))@Q.conj().T
                S.append(np.trace(O@R@O@R.conj().T).real/np.trace(O@O).real)
            check(S,np.cos(phases[:,None]*q)@p)
            check(np.fft.ifft(S)[q%(2*L+1)].real,p)
        r=M/(D/L) if D>1e-12 else np.nan
        print(f"  t={t:4.2f} M2={M:9.6f} Kvar={2*M:9.6f} D={D:8.6f} ratio={r:10.5f}")
        rows.append((name,L,t,M,2*M,D,C,r))

rows=[]
for L in [4,6,8]:
    run("NN chain",L,[(i,i+1,1.) for i in range(L-1)],rows)
    run("dipolar line",L,dipole([(i,0,0) for i in range(L)],(0,0,1)),rows)
run("dipolar cube",8,dipole([(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)],(.23,.46,1)),rows)
# exact combinatorial distribution underlying the conventional width model
for K in [2,5,50,100]:
    q=np.arange(-K,K+1)
    p=np.exp(gammaln(2*K+1)-gammaln(K+q+1)-gammaln(K-q+1)-2*K*np.log(2))
    check(p.sum(),1)
    check(np.dot(q*q,p),K/2)
print("Binomial width check: variance K/2 exactly for normalized binomial law.")
# Select a pair of different geometries at equal endpoint D/L via dense
# interpolation on monotonically increasing early-time window, without
# adjusting any Hamiltonian coefficients. Bracket and solve numerically.
from scipy.optimize import brentq
def at_D(L,edges,target):
    H,Gx,Gz,zs=sec(L,edges);H/=np.sqrt(sum(d*d for i,j,d in edges)/L)
    w,V=eigh(H)
    zvals=np.array([np.diag(z).real for z in zs])
    def calc(t):
        U=(V*np.exp(-1j*t*w))@V.conj().T
        C=np.einsum('ib,bc,ic->',zvals,abs(U)**2,zvals)/(2**L*L)
        return (1-C)/4,moment(Gx,U@Gx@U.conj().T)
    t=brentq(lambda t:calc(t)[0]-target,0,0.9)
    return t,calc(t)[1]
for name,edges in [("chain",[(i,i+1,1.) for i in range(7)]),("cube",dipole([(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)],(.23,.46,1)))]:
    t,m=at_D(8,edges,.05)
    print(f"Matched D/L=0.05: {name} t={t:.8f} M2={m:.8f}, Kvar={2*m:.8f}")
# Same Hamiltonian, same measured second moment, different endpoint displacement:
L=8; edges=[(i,i+1,1.) for i in range(L-1)]
H,Gx,Gz,zs=sec(L,edges);H/=np.sqrt(sum(d*d for i,j,d in edges)/L)
w,V=eigh(H)
zvals=np.array([np.diag(z).real for z in zs])
def pair(t):
    U=(V*np.exp(-1j*t*w))@V.conj().T
    C=np.einsum('ib,bc,ic->',zvals,abs(U)**2,zvals)/(2**L*L)
    return moment(Gx,U@Gx@U.conj().T), L*(1-C)/4
m_late,d_late=pair(1.)
t_early=brentq(lambda t:pair(t)[0]-m_late,0,.5)
m_early,d_early=pair(t_early)
check(m_early,m_late)
assert d_late/d_early>3
print(f"Matched M2 within same NN chain: M2={m_late:.8f}, early t={t_early:.8f}, D={d_early:.8f}; late t=1, D={d_late:.8f}; ratio={d_late/d_early:.5f}")
with open(Path(__file__).with_name("curves.csv"),"w",newline="") as f:
    wr=csv.writer(f);wr.writerow(["geometry","L","rms_scaled_time","M2_transverse","Kvar","D_endpoint","Cz","M2_over_D_per_site"]);wr.writerows(rows)
print("All analytic, Fourier, occupation and reversal checks passed.")
