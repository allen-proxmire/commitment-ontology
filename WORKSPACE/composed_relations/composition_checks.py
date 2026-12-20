"""Stationary P1 graph reduction and existing C6/G4 curved-route desk tests.
No new physical graph, feed, or nonlinear matter rule.
Run from repo root: OPENBLAS_NUM_THREADS=1 python WORKSPACE/composed_relations/composition_checks.py
"""
from pathlib import Path
import sys,itertools as it
from collections import defaultdict
import numpy as np
from scipy.linalg import eigh,expm
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/n) for n in ("three_d_reciprocal","relation_variation","tetrahedral_geometry")]
from three_d_checks import ALPHA,BETA,SIGMA,B
from relation_variation import kernel
from tetrahedral_checks import orient,Lfrom,angles,connection,tet

I=np.eye(4,dtype=complex)
def norm(a):return np.linalg.norm(a)
def lap(n,es):
    L=np.zeros((n,n))
    for i,j,k in es:
        L[i,i]+=k;L[j,j]+=k;L[i,j]-=k;L[j,i]-=k
    return L
def reduce(L,b):
    i=[x for x in range(len(L)) if x not in b]
    bb=L[np.ix_(b,b)]
    if not i:return bb,np.zeros((0,len(b))),i
    ib=L[np.ix_(i,b)];ii=L[np.ix_(i,i)]
    A=-np.linalg.solve(ii,ib);S=bb+L[np.ix_(b,i)]@A
    return S,A,i
def check_network(n,es,b,name):
    L=lap(n,es);S,A,i=reduce(L,b)
    rng=np.random.default_rng(246);u=np.zeros(n);u[b]=np.log(rng.uniform(3,30,len(b)))
    u[i]=A@u[b]
    j=L@u;jb=S@u[b]
    e0=u@L@u;e1=u[b]@S@u[b]
    S2=S-np.diag(np.diag(S));newpairs=np.count_nonzero(np.triu(S2< -1e-12,1))
    err=max(norm(j[i]),norm(j[b]-jb),abs(e0-e1),norm(S@np.ones(len(b))))
    print(f"{name}: physical edges={len(es)}, reduced pairs={newpairs}, fixed-stock flux/power/rows defect={err:.3e}, total boundary flux={sum(jb):.3e}")
    assert err<1e-9 and np.max(S2)<1e-10
    # Harmonic logs lie between boundary extrema; stocks geometric average.
    if i:assert u[i].min()>=u[b].min()-1e-12 and u[i].max()<=u[b].max()+1e-12
    return S,A
def classical():
    direct=[(0,1,1.)]
    chain=[(0,2,1.),(2,1,1.)]
    diamond=chain+[(0,3,1.),(3,1,1.)]
    for n,es,name,value in [(2,direct,"direct",1.),(3,chain,"chain",.5),(4,diamond,"diamond",1.)]:
        S,A=check_network(n,es,[0,1],name)
        assert abs(-S[0,1]-value)<1e-12
        print(f"  effective kappa={-S[0,1]:.9f}; minimum physical feed={len(es)} q")
    # Stronger inverse problem: same node/edge/degree counts and complete
    # two-boundary steady response, yet different shortest physical path.
    for lengths in [(2,8,8),(3,3,12)]:
        es=[];nextid=2
        for length in lengths:
            path=[0]+list(range(nextid,nextid+length-1))+[1];nextid+=length-1
            es.extend([(a,b,1.) for a,b in zip(path,path[1:])])
        S,_=check_network(nextid,es,[0,1],f"parallel paths {lengths}")
        degrees=np.diag(lap(nextid,es));Adj=np.diag(degrees)-lap(nextid,es)
        K=np.eye(nextid);first=None
        for p in range(1,13):
            K=K@Adj
            if K[0,1]>0:
                first=p;break
        # Under the *conditional* previously used occupation model
        # feed q=1 and equal transit duration tau=1, these mean currents
        # admit positive lambda_±=(1±J)/2 on every edge.
        maxJ=.3/min(lengths)
        print(f"  kappa_eff={-S[0,1]:.9f}, places={nextid}, feed floor={len(es)}q, degree counts={list(zip(*[z.astype(int).tolist() for z in np.unique(degrees,return_counts=True)]))}, first scalar adjacency power={first}, leading route count={K[0,1]:.0f}, min allowed mean rate for boundary log gap .3={(1-maxJ)/2:.6f}")
        assert abs(-S[0,1]-.75)<1e-12 and nextid==17 and len(es)==18 and first==min(lengths)
        assert np.array_equal(np.sort(degrees),[2]*15+[3]*2)
        # Linearized P1 step about a uniform positive stock P*. With
        # prescribed boundary log perturbation 1 at A and 0 at C, in
        # normalized comparison parameter s=kappa*t/P*, interior evolves
        # du/ds=-L_II u-L_IA. This is a derivative per infinitesimal
        # log contrast, not a finite contrast 1 imposed on P1.
        L=lap(nextid,es);Lii=L[2:,2:];drive=-L[2:,0];read=-L[1,2:]
        deriv=[]
        x=drive.copy()
        for j in range(3):
            deriv.append(read@x);x=-Lii@x
        expected=[1.,-2.,4.] if first==2 else [0.,2.,-8.]
        # The leading nonzero derivative order and route count are graph
        # support statements; higher orders also see returns/leakage.
        assert np.allclose(deriv,expected)
        uinf=np.linalg.solve(Lii,drive)
        print(f"  linearized sink step derivatives in reference parameter 1..3={np.array(deriv)}; stationary={read@uinf:.9f}")
        for t in [.1,1.,10.]:
            flow=read@(uinf-expm(-Lii*t)@uinf)
            print(f"    normalized progression={t:.1f}, sink flux response={flow:.9f}")
    # A star reduction is dense without any new directly fed relation.
    for n in [6,12,32]:
        es=[(i,n,1.) for i in range(n)]
        S,A=check_network(n+1,es,list(range(n)),f"{n}-arm star")
        assert np.max(abs(S-(np.eye(n)-np.ones((n,n))/n)))<1e-12
        print(f"  effective pair kappa={-S[0,1]:.9f}; physical vs falsely independent reduced feed={n}q vs {n*(n-1)//2}q")
    # 3D irregular conductance network, keep 8 corners only.
    n=4;rng=np.random.default_rng(783);es=[]
    idx=lambda a:np.ravel_multi_index(a,(n,)*3)
    for xyz in it.product(range(n),repeat=3):
        for a in range(3):
            if xyz[a]+1==n:continue
            p=list(xyz);p[a]+=1
            es.append((idx(xyz),idx(p),rng.uniform(.5,1.5)))
    b=[idx(p) for p in it.product([0,n-1],repeat=3)]
    S,A=check_network(n**3,es,b,"3D grid, eight retained corners")
    assert np.count_nonzero(np.triu(S< -1e-12,1))==28
    # Controlled transient: keep boundary stocks fixed (reservoirs). P1
    # applied to accumulating intermediate places, NOT a closed subsystem
    # or derived clock. Unit kappa and arbitrary supplied rate parameter.
    PA,PC=20.,5.;target=np.log(PA/PC)
    sol=solve_ivp(lambda t,p: 2*np.log(np.sqrt(PA*PC)/p),[0,100],[5.],
                  t_eval=[0,1,5,20,100],rtol=1e-11,atol=1e-12)
    for t,mid in zip(sol.t,sol.y[0]):
        outgoing=2*np.log(PA/mid);incoming=2*np.log(mid/PC)
        acc=2*(2*np.log(np.sqrt(PA*PC)/mid))
        assert abs(outgoing-incoming-acc)<1e-12
        print(f"diamond transient parameter={t:5.1f}: midpoint stock={mid:.8f}, source out={outgoing:.8f}, sink in={incoming:.8f}, accumulation={acc:.8f}; direct={target:.8f}")
    assert abs(sol.y[0,-1]-10)<1e-6
    # Same fixed scalar conductance & feed, two routes; coherent amplitudes
    # can cancel. This simple scalar control is not the actual C6 spinor.
    for phi in [0,np.pi/2,np.pi]:
        amp=1+np.exp(1j*phi)
        print(f"scalar two-path control: flux={phi:.6f}, coherent two-step intensity={abs(amp)**2:.9f}, P1 stationary kappa=1, physical feed floor=4q")
    print("Classical stationary reductions exact: no new transfer law or relation count charge.")

# Intrinsic spin holonomy as a comparison datum from the previous 3D hinge.
def hinge(factor):
    x=np.array([[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[0.,0.,0.],[1.,1.,1.]])
    T=orient([[0,1,3,4],[1,2,3,4],[2,0,3,4]],x)
    L=Lfrom(x,T);L[3,4]*=factor
    _,a=angles(T,L);omega=2*np.pi-a[3,4]
    hol=connection(T,L);R=hol[0,2]@hol[2,1]@hol[1,0]
    rv=Rotation.from_matrix(R).as_rotvec()
    assert abs(norm(rv)-abs(omega))<1e-11
    z=tet(T[0],L)[0];axis=z[T[0].index(4)]-z[T[0].index(3)];axis/=norm(axis)
    assert norm(R@axis-axis)<1e-11
    signed=axis@rv
    # Align the oriented hinge axis with the body-diagonal axis in the cube
    # comparator. This supplies just the loop holonomy, NOT a derivation
    # of a primal spin connection from the tetrahedral dual connection.
    n=np.ones(3)/np.sqrt(3)
    U=np.cos(signed/2)*I-1j*np.sin(signed/2)*sum(n[i]*SIGMA[i] for i in range(3))
    assert norm(U.conj().T@U-I)<1e-12
    assert abs(np.trace(U).real/4-np.cos(omega/2))<1e-12
    return omega,U

ORDER_A=[(2,0,1),(0,2,1),(2,1,0),(1,2,0)]
ORDER_B=[(0,1,2),(0,2,1),(1,0,2),(1,2,0)]
N=4
def idx(a):return np.ravel_multi_index(tuple(np.array(a)%N),(N,)*3)
def sl(a):
    i=idx(a);return slice(4*i,4*i+4)
V=list(it.product(range(N),repeat=3))
def step(a,d):return tuple(np.array(a)+d)
def axis_dirs(a,b):
    d=np.array(b)-a
    return [(j,int(np.sign(d[j]))) for j in range(3) for _ in range(abs(d[j]))]
def shortest(a,b):
    return sorted(set(it.permutations(axis_dirs(a,b))))
def product(a,route,lookup):
    p=tuple(a);R=I.copy()
    for j,s in route:
        d=np.eye(3,dtype=int)[j]*s;R=R@lookup(p,j,s);p=step(p,d)
    return R

class Connection:
    """Chosen connection on primal cubic comparison graph, with one edge
    carrying the hinge's Spin(3) rotation; not all cube holonomies from Regge.
    Stored U_ab maps end-frame b to start-frame a. Link reversal adjoints.
    """
    def __init__(self,U,r,G=None):
        self.u=U;self.r=r;self.G=G if G is not None else [I for _ in V]
    def u0(self,a,j,s):
        if s==-1:return self.u0(step(a,-np.eye(3,dtype=int)[j]),j,1).conj().T
        return self.u if idx(a)==idx((0,0,0)) and j==2 else I
    def transport(self,a,j,s):
        b=step(a,s*np.eye(3,dtype=int)[j])
        return self.G[idx(a)]@self.u0(a,j,s)@self.G[idx(b)].conj().T
    def hop0(self,a,j,s):
        if s==-1:return self.hop0(step(a,-np.eye(3,dtype=int)[j]),j,1).conj().T
        T=ALPHA[j]/(2j)-self.r*BETA/2
        # Symmetric endpoint placement. At zero connection this is actual T.
        # With curvature it is a specified Hermitian trial transport.
        U=self.u0(a,j,s)
        return (T@U+U@T)/2
    def hop(self,a,j,s):
        b=step(a,s*np.eye(3,dtype=int)[j])
        return self.G[idx(a)]@self.hop0(a,j,s)@self.G[idx(b)].conj().T

def blockdict(m,r):
    # Full single anchored P_xy operator, not only its body-diagonal block.
    out=defaultdict(lambda:np.zeros((4,4),complex))
    for (o,a,b,j),v in kernel(m,r).items():
        if o==("P",0,1):out[tuple(a),tuple(b)]+=v*B[j]
    return out
def blocklift(a,b,C,g,which):
    d=np.array(b)-a
    if np.all(abs(d)==1):
        order=ORDER_A if which=="A" else ORDER_B
        return -int(d[0]*d[1])*sum(product(a,tuple((j,int(d[j])) for j in p),g.hop) for p in order)/8
    # All remaining blocks use identical chosen shortest path average.
    # Frame matrix at row endpoint times endpoint-covariant transport.
    F=g.G[idx(a)]@C@g.G[idx(a)].conj().T
    paths=shortest(a,b)
    return F@sum(product(a,p,g.transport) for p in paths)/len(paths)
def shear(blocks,g,which):
    H=np.zeros((4*N**3,4*N**3),complex)
    for (a,b),C in blocks.items():
        if a>b:continue
        assert norm(C-blocks[b,a].conj().T)<1e-12
        f=blocklift(a,b,C,g,which)
        if a==b:H[sl(a),sl(b)]+=f
        else:
            H[sl(a),sl(b)]+=f;H[sl(b),sl(a)]+=f.conj().T
    assert norm(H-H.conj().T)<1e-12
    return H
def generator(m,r,g):
    H=np.zeros((4*N**3,4*N**3),complex)
    for a in V:
        G=g.G[idx(a)];H[sl(a),sl(a)]+=G@(BETA*(m+3*r))@G.conj().T
        for j in range(3):
            b=step(a,np.eye(3,dtype=int)[j]);T=g.hop(a,j,1)
            H[sl(a),sl(b)]+=T;H[sl(b),sl(a)]+=T.conj().T
    return H
def test_routes():
    m=.3;r=.5;blocks=blockdict(m,r);a=(0,0,0);b=(1,1,1)
    target=blocks[a,b]
    pred=1j*r**2/32*(ALPHA[0]+ALPHA[1])+r**3/16*BETA
    assert norm(target-pred)<1e-12
    flat=Connection(I,r)
    for (x,y),C in blocks.items():
        if x>=y:continue
        for method in ["A","B"]:assert norm(blocklift(x,y,C,flat,method)-C)<1e-12
    Aflat=shear(blocks,flat,"A");Bflat=shear(blocks,flat,"B")
    assert norm(Aflat-Bflat)<1e-12
    print(f"actual full single-carrier P_xy: {len(blocks)} block entries, flat ordering difference={norm(Aflat-Bflat):.3e}; target body diagonal norm={norm(target):.9f}")
    # Test other r values using independent extracted coefficients
    for rr in [.3,.8]:
        bl=blockdict(m,rr)
        for (x,y),C in bl.items():
            if x>=y:continue
            for method in ["A","B"]:assert norm(blocklift(x,y,C,Connection(I,rr),method)-C)<1e-12
        print(f"flat orderings reproduce every P_xy block at r={rr}")
    vals=[]
    for fac in [1.,.999,.998,.97,1.03]:
        om,U=hinge(fac)
        g=Connection(U,r)
        # check primal plaquette (one chosen edge has the lifted hinge angle)
        loop=product((0,0,0),((2,1),(0,1),(2,-1),(0,-1)),g.transport)
        assert norm(loop-U)<1e-12
        CA=blocklift(a,b,target,g,"A");CB=blocklift(a,b,target,g,"B")
        P1=shear(blocks,g,"A");P2=shear(blocks,g,"B")
        H=generator(m,r,g)
        # P1/P2 both derivatives of a Hermitian trial H0+epsilon P. Exact
        # curved Ward identities not assumed. A different spectrum is a
        # counterexample to selecting the completion from flat data alone.
        eps=.2
        A=H+eps*P1;Bmat=H+eps*P2
        dm=norm(CA-CB);diff=norm(P1-P2)
        spec=max(abs(np.linalg.eigvalsh(A)-np.linalg.eigvalsh(Bmat)))
        msq=np.trace(A@A-Bmat@Bmat).real
        msq_pred=eps**2*(norm(P1)**2-norm(P2)**2)
        assert abs(msq-msq_pred)<1e-10 # difference only on absent H0 links
        print(f"hinge factor={fac:.3f}, deficit={om:+.9f}, target order defect={dm:.9e}, full P_xy defect={diff:.9e}, full trial spectrum defect={spec:.9e}, tr(H_A^2-H_B^2)={msq:.9e}")
        if fac!=1.:assert dm>1e-7 and diff>1e-7 and spec>1e-8
        else:assert diff<1e-12
        vals.append((om,dm))
        if fac==.97:
            rng=np.random.default_rng(732)
            G=[]
            for v in V:
                w=rng.normal(size=3);th=norm(w);n=w/th
                G.append(np.cos(th/2)*I-1j*np.sin(th/2)*sum(n[j]*SIGMA[j] for j in range(3)))
            gg=Connection(U,r,G);big=np.zeros_like(H)
            for x in V:big[sl(x),sl(x)]=G[idx(x)]
            errs=[norm(generator(m,r,gg)-big@H@big.conj().T)]
            for p,method in [(P1,"A"),(P2,"B")]:errs.append(norm(shear(blocks,gg,method)-big@p@big.conj().T))
            print(f"  independent site frame rotations H0,P_A,P_B covariance defects={[float(x) for x in errs]}")
            assert max(errs)<1e-11
            # No new physical link: use same underlying graph and same
            # fixed P1 conductances and feed for BOTH completions.
            print(f"  unchanged primal graph 4^3 periodic, {3*N**3} undirected axis links, feed floor {3*N**3}q under independent floor allocation; same P1 flux for identical stocks/kappa")
    # Both arise from identical flat order identity: [Z,{X,Y}]=0.
    # For weak background connection, difference in the shear coupling is
    # at second order if shear amplitude also goes to zero with curvature.
    r1=vals[1][1]/abs(vals[1][0]);r2=vals[2][1]/abs(vals[2][0])
    print(f"small-deficit target difference / |Omega| = {r1:.9f}, {r2:.9f}; if shear scales with curvature effective difference is second order")
    assert abs(r1/r2-1)<.01
def effective_matter(H,z,retained,D=None):
    hidden=np.setdiff1d(np.arange(len(H)),retained)
    BB=np.ix_(retained,retained);BI=np.ix_(retained,hidden)
    IB=np.ix_(hidden,retained);II=np.ix_(hidden,hidden)
    RHB=np.linalg.solve(z*np.eye(len(hidden))-H[II],H[IB])
    eff=H[BB]+H[BI]@RHB
    if D is None:return eff
    derivative=D[BB]+D[BI]@RHB+H[BI]@np.linalg.solve(z*np.eye(len(hidden))-H[II],D[IB]+D[II]@RHB)
    return eff,derivative

def resolvent():
    # Exact Schur elimination of the *same given* elementary operator.
    # This is energy-dependent, not an instantaneous extra elementary hop.
    m=.3;r=.5;x=(0,0,0);y=(1,1,1)
    keep=np.r_[np.arange(sl(x).start,sl(x).stop),np.arange(sl(y).start,sl(y).stop)]
    for fac in [1.,.97]:
        om,U=hinge(fac);g=Connection(U,r);H=generator(m,r,g)
        H3=(H@H@H)[sl(x),sl(y)]
        h2=(H@H)[sl(x),sl(y)]
        assert norm(H[sl(x),sl(y)])==0 and norm(h2)==0
        # Specified variation of one elementary axis bond, including
        # its adjoint; NOT a derivation of a P7 length response.
        p=step(x,np.array([0,0,1]));D=np.zeros_like(H)
        D[sl(x),sl(p)]=g.hop(x,2,1);D[sl(p),sl(x)]=D[sl(x),sl(p)].conj().T
        for z in [10.,20.,40.]:
            he,dhe=effective_matter(H,z,keep,D)
            full=np.linalg.solve(z*np.eye(len(H))-H,np.eye(len(H))[:,keep])[keep,:]
            red=np.linalg.inv(z*np.eye(len(keep))-he)
            err=norm(full-red)
            eps=1e-5
            num=(effective_matter(H+eps*D,z,keep)-effective_matter(H-eps*D,z,keep))/(2*eps)
            de=norm(dhe-num);diag=norm(he[:4,4:]);lead=norm(H3)
            print(f"exact C6-form elimination factor={fac:.2f}, z={z:.0f}: resolvent defect={err:.3e}, elementary variation derivative defect={de:.3e}, body-diagonal effective norm={diag:.9f}, z² times block norm={z*z*diag:.9f}, H³ leading norm={lead:.9f}")
            assert err<1e-12 and de<1e-9
            assert norm(z*z*he[:4,4:]-H3)<(1. if z==10 else .3)
        assert norm(dhe[:4,4:])>1e-6
if __name__=="__main__":
    classical();test_routes();resolvent()
    print("All assertions passed. Exact stationary P1 and actual flat G4 factorization; two conditional curved completions, not a derived nonlinear CO web.")
