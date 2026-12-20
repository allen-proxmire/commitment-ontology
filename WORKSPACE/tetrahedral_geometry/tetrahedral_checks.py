"""3D intrinsic cell/transport/ledger desk comparators plus actual C6/G4 tests.
Run: OPENBLAS_NUM_THREADS=1 python WORKSPACE/tetrahedral_geometry/tetrahedral_checks.py
No new physical matter or topology-changing rule is assumed.
"""
from pathlib import Path
import sys, itertools as it
from collections import defaultdict
import numpy as np
from scipy.linalg import eigh, block_diag, expm
from scipy.spatial.transform import Rotation
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/"relation_variation"),str(HERE.parent/"three_d_reciprocal")]
from relation_variation import analytic,kernel
from three_d_checks import ALPHA,BETA,B,hsymbol,spinors

I=np.eye(4,dtype=complex)
def edge(a,b):return tuple(sorted((a,b)))
def edges(T):return {edge(a,b) for t in T for a,b in it.combinations(t,2)}
def Lfrom(x,T):return {e:np.linalg.norm(x[e[0]]-x[e[1]]) for e in edges(T)}
def norm(a):return np.linalg.norm(a)
def unit(x):return x/norm(x)
def orient(T,x): # only for initializing oriented combinatorial cells
    T=[list(t) for t in T]
    for t in T:
        if np.linalg.det(x[t[1:]]-x[t[0]])<0:t[2],t[3]=t[3],t[2]
    return T

def tet(t,L):
    # all intrinsic geometry from six lengths; each positively oriented cell
    # gets its own Cartesian frame, with Gram matrix D D^T.
    a=t[0];u=np.array([L[edge(a,b)]**2 for b in t[1:]])
    G=np.empty((3,3))
    for i,j in it.product(range(3),repeat=2):
        G[i,j]=(u[i]+u[j]-(0 if i==j else L[edge(t[i+1],t[j+1])]**2))/2
    z=np.vstack([np.zeros(3),np.linalg.cholesky(G)])
    V=np.linalg.det(z[1:])/6
    grad=np.linalg.inv(np.c_[np.ones(4),z])[1:,:]
    # dihedral angles internal to tetra around each edge: measure angle
    # between the transverse projections of the other two vertices.
    theta={}
    for i,j in it.combinations(range(4),2):
        k,l=[u for u in range(4) if u not in (i,j)]
        ax=unit(z[j]-z[i]);v=z[k]-z[i];w=z[l]-z[i]
        v-=v@ax*ax;w-=w@ax*ax
        theta[edge(t[i],t[j])]=np.arctan2(norm(np.cross(v,w)),v@w)
    return z,V,grad,theta

def angles(T,L):
    ar=defaultdict(float);volume=0.
    for t in T:
        _,v,_,theta=tet(t,L);volume+=v
        for e,a in theta.items():ar[e]+=a
    return volume,dict(ar)

def face_basis(z,t,face):
    a,b,c=[z[t.index(k)] for k in face]
    u=unit(b-a);v=unit(c-a-((c-a)@u)*u)
    return np.array([u,v,np.cross(u,v)]).T

def connection(T,L):
    zs=[tet(t,L)[0] for t in T];R={}
    for i,j in it.combinations(range(len(T)),2):
        f=sorted(set(T[i])&set(T[j]))
        if len(f)!=3:continue
        F=face_basis(zs[i],T[i],f);G=face_basis(zs[j],T[j],f)
        R[j,i]=G@F.T;R[i,j]=R[j,i].T
    return R

def map_across(z_src,t_src,z_dst,t_dst,face,p):
    # shared face fixes the translation and proper orientation of two cells.
    F=face_basis(z_src,t_src,face);G=face_basis(z_dst,t_dst,face)
    return z_dst[t_dst.index(face[0])]+G@F.T@(p-z_src[t_src.index(face[0])])

def geometry(x,A,B):
    # The old cells supply every boundary length. Unfold one into the other
    # across face (0,1,2) to get the NEW internal edge, not from coordinates.
    la=Lfrom(x,A);za=tet(A[0],la)[0];zb=tet(A[1],la)[0];f=[0,1,2]
    d=map_across(zb,A[1],za,A[0],f,zb[A[1].index(4)])
    lb=la.copy();lb[3,4]=norm(d-za[A[0].index(3)])
    v0,a0=angles(A,la);v1,a1=angles(B,lb)
    boundary=max(abs(a0[e]-a1[e]) for e in la)
    print(f"2->3 flat: V={v0:.12f},{v1:.12f}, new length={lb[3,4]:.12f}, boundary angle mismatch={boundary:.3e}, hinge deficit={2*np.pi-a1[3,4]:.3e}")
    assert abs(v1-v0)<1e-12 and boundary<1e-12 and abs(2*np.pi-a1[3,4])<1e-12
    assert abs(lb[3,4]-norm(x[3]-x[4]))<1e-12
    # Rotate around the shared interior edge in the three-cell dual cycle.
    # Alter only the internal length (all boundary edge lengths unchanged).
    for fac in [1.,.97,1.03]:
        l=lb.copy();l[3,4]*=fac
        v,ang=angles(B,l);omega=2*np.pi-ang[3,4]
        R=connection(B,l);loop=R[0,2]@R[2,1]@R[1,0]
        phi=Rotation.from_matrix(loop).magnitude()
        ax=unit(tet(B[0],l)[0][B[0].index(4)]-tet(B[0],l)[0][B[0].index(3)])
        axis_def=norm(loop@ax-ax)
        # Arbitrary independent oriented cell frame changes leave the
        # conjugacy class invariant, not the individual edge matrices.
        G=Rotation.from_rotvec([[.2,-.4,.1],[-.3,.1,.4],[.1,.2,-.5]]).as_matrix()
        Rp={(j,i):G[j]@u@G[i].T for (j,i),u in R.items()}
        lp=Rp[0,2]@Rp[2,1]@Rp[1,0]
        gdef=norm(lp-G[0]@loop@G[0].T)
        assert gdef<1e-12
        trace_spin=np.cos(phi/2) # continuous contractible spin lift from flat
        print(f"hinge length ratio={fac:.2f}: deficit={omega:+.9f}, SO3 angle={phi:.9f}, axis defect={axis_def:.3e}, frame covariance={gdef:.3e}, Spin(3) trace/4={trace_spin:.9f}, volume={v:.9f}")
        assert abs(phi-abs(omega))<1e-11 and axis_def<1e-11
        if fac!=1.:assert abs(omega)>1e-3
    return la,lb

def fe(x,T,L):
    # Flat comparison only: assemble gradient components in the frame of the
    # test patch by developing cells from intrinsic lengths. Coordinates x
    # independently align local frames for this *flat* comparator, not curvature.
    # This is a specified P1 finite-element matter trial, NOT CO's C6 graph lift.
    n=len(x);M=np.zeros((n,n));K=np.zeros_like(M);D=np.zeros((3,n,n))
    for t in T:
        z,V,g,_=tet(t,L)
        Q=np.linalg.solve(z[1:],x[t[1:]]-x[t[0]]) # z @ Q = global offset
        assert norm(Q.T@Q-np.eye(3))<1e-12 and np.linalg.det(Q)>0
        g=Q.T@g
        ix=np.ix_(t,t)
        M[ix]+=V*(np.ones((4,4))+np.eye(4))/20
        K[ix]+=V*g.T@g
        for a in range(3):
            w=V*np.tile(g[a],(4,1))/4
            D[a][ix]+=(w-w.T)/2 # weak Hermitian derivative, same boundary prescription
    return M,K,D

def matter_fe(x,A,B,la,lb):
    m=.3;r=.5 # C6 constants, only an illustrative continuum-like weak form
    affine=np.c_[np.ones(len(x)),x]
    mat=[];op=[];proj=[]
    for T,L in ((A,la),(B,lb)):
        M,K,D=fe(x,T,L)
        S=np.kron(M,I)
        H=np.kron(M,m*BETA)+np.kron(K,(r/2)*BETA)+sum(np.kron(-1j*D[a],ALPHA[a]) for a in range(3))
        assert norm(H-H.conj().T)<1e-12
        U=np.kron(affine,I)
        mat.append((M,K,D));op.append((H,S));proj.append((U.conj().T@H@U,U.conj().T@S@U))
    for name,F,G in zip(("mass","stiffness","derivative"),mat[0],mat[1]):
        print(f"unrestricted {name} matrix difference Frobenius={norm(F-G):.9f}")
    ranks=np.linalg.svd(mat[1][1]-mat[0][1],compute_uv=False)
    print(f"stiffness change singular values={ranks}")
    assert ranks[0]>1e-4 and max(ranks[1:])<1e-12
    v=np.array([-1.,-1.,-1.,2.,1.])
    assert norm(mat[1][1]-mat[0][1]-np.outer(v,v)/4)<1e-12
    print("exact stiffness mismatch for this bipyramid = v v^T/4, v=(-1,-1,-1,2,1)")
    pdef=max(norm(a-b) for a,b in zip(*proj))
    e0,e1=[eigh(H,S,eigvals_only=True) for H,S in op]
    ef0,ef1=[eigh(H,S,eigvals_only=True) for H,S in proj]
    print(f"four-component FE full positive spectra:\n  two cells {np.round(e0[10:],7)}\n  three cells {np.round(e1[10:],7)}")
    print(f"same globally affine trial spinors: form difference={pdef:.3e}, restricted spectral difference={max(abs(ef0-ef1)):.3e}; unrestricted max spectral difference={max(abs(e0-e1)):.9f}")
    assert pdef<1e-12 and max(abs(ef0-ef1))<1e-11 and max(abs(e0-e1))>1e-2
    # Orthogonal complement invariance test in generalized Hilbert norm. A
    # common subspace is not necessarily a closed physical evolution sector.
    for H,S in op:
        U=np.kron(affine,I);Q=U@np.linalg.inv(U.conj().T@S@U)@U.conj().T@S
        leak=norm((np.eye(len(S))-Q)@np.linalg.solve(S,H)@U)
        print(f"  restricted affine subspace closure defect={leak:.9f}")
    return mat

def actual_g4():
    # Genuine C6 positive-band spinors and analytic G4 tensor on fixed cubic
    # carrier system. Multi-axis static displacement with staggered phases.
    m=.3;r=.5;u=np.array([.21,-.37,.12]);maxward=0.
    for q in (np.array([.4,.6,.8]),np.array([1.1,.8,.3]),np.array([2.,1.5,1.])):
        d=2*np.sin(q/2);s=(np.outer(d,u)+np.outer(u,d))/2
        # Relative centered Fourier convention: physical displacement
        # derivative has factor i. First test a nondegenerate pair, so
        # the pure-redescription perturbation is NOT the zero operator.
        mid=np.array([.23,-.19,.32]);ko=mid+q/2;ki=mid-q/2
        ho=hsymbol(ko,m,r);hi=hsymbol(ki,m,r)
        _,J,P,*_=analytic(ko,ki,m,r)
        gen=sum(u[j]*J[j] for j in range(3))
        V=1j*sum(s[i,j]*P[i,j] for i,j in it.product(range(3),repeat=2))
        err=norm(V-1j*(ho@gen-gen@hi));maxward=max(err,maxward)
        # An exactly degenerate pair independently checks zero splitting.
        kd=q/2;vo,_=spinors(kd,m,r);vi,_=spinors(-kd,m,r)
        _,_,Pd,*_=analytic(kd,-kd,m,r)
        Vd=1j*sum(s[i,j]*Pd[i,j] for i,j in it.product(range(3),repeat=2))
        gauge=norm(vo.conj().T@Vd@vi)
        # Discrete curl-curl of strain (kinematic linearized Riemann proxy).
        t=unit(np.cross(d,[0,0,1.]));p=np.outer(t,t)
        cross=np.array([[0,-d[2],d[1]],[d[2],0,-d[0]],[-d[1],d[0],0]])
        curvg=norm(cross@s@cross.T);curvp=norm(cross@p@cross.T)
        H=block_diag(ho,hi);Z=np.zeros((4,4),complex)
        X=np.block([[Z,gen],[gen.conj().T,Z]])
        V8=np.block([[Z,V],[V.conj().T,Z]])
        assert norm(V8-1j*(H@X-X@H))<1e-11
        eps=.001;U=expm(-1j*eps*X)
        e0=np.linalg.eigvalsh(H);ee=np.linalg.eigvalsh(U@H@U.conj().T)
        linear=np.linalg.eigvalsh(H+eps*V8)
        half=np.linalg.eigvalsh(H+eps/2*V8)
        linerr=max(abs(linear-e0));halferr=max(abs(half-e0))
        print(f"actual C6/G4 q={q}: Ward={err:.3e}, nonzero perturbation norm={norm(V):.9f}, gauge degenerate block={gauge:.3e}, curlcurl gauge/physical={curvg:.3e}/{curvp:.6f}, exact unitary spectrum={max(abs(ee-e0)):.3e}, linearized spectrum error={linerr:.3e}, half-amplitude error={halferr:.3e}")
        assert err<1e-11 and norm(V)>1e-3 and gauge<1e-11 and curvg<1e-11 and curvp>0.1 and max(abs(ee-e0))<1e-12
        assert linerr>1e-10 and abs(linerr/halferr-4)<.01
    # Nonzero physical shear control at exactly degenerate +/-q_x/2 with
    # transverse moving momentum; uses full spin block, not a fitted coefficient.
    q=np.array([.8,0.,0.]);ko=np.array([.4,.35,.15]);ki=ko-q
    E,J,P,*_=analytic(ko,ki,m,r);a,ea=spinors(ko,m,r);b,eb=spinors(ki,m,r)
    assert abs(ea-eb)<1e-12
    w=a.conj().T@(P[1,1]+P[2,2])@b
    d=2*np.sin(q/2);s=(np.outer(d,u)+np.outer(u,d))/2
    v=1j*sum(s[i,j]*P[i,j] for i,j in it.product(range(3),repeat=2))
    gauge=norm(a.conj().T@v@b)
    print(f"moving degenerate pair: gauge block={gauge:.3e}, non-gauge transverse trace strain splitting={2*np.linalg.svd(w,compute_uv=False)}")
    assert norm(w)>1e-3 and gauge<1e-12

def actual_c6_link(x):
    # Actual regular cubic C6 operator, without any arbitrary tetra extensions.
    # Hypothetical additional *physical* body-diagonal block: not a part of C6.
    # A separate conditional no-go shows why it cannot be an innocent redraw.
    n=4;m=.3;r=.5;N=n**3
    def idx(p):return np.ravel_multi_index(tuple(np.array(p)%n),(n,)*3)
    H=np.zeros((4*N,4*N),complex)
    def sl(i):return slice(4*i,4*i+4)
    for p in it.product(range(n),repeat=3):
        i=idx(p);H[sl(i),sl(i)]=BETA*(m+3*r)
        for a in range(3):
            j=idx(np.array(p)+np.eye(3,dtype=int)[a]);v=ALPHA[a]/(2j)-r*BETA/2
            H[sl(i),sl(j)]+=v;H[sl(j),sl(i)]+=v.conj().T
    ev,vec=eigh(H)
    momenta=[np.array(k)*2*np.pi/n for k in it.product(range(n),repeat=3)]
    ref=np.sort(np.concatenate([np.linalg.eigvalsh(hsymbol(k,m,r)) for k in momenta]))
    print(f"actual periodic C6 spectrum vs Fourier: {max(abs(ev-ref)):.3e}")
    assert max(abs(ev-ref))<1e-11
    i,j=idx(x[3].astype(int)),idx(x[4].astype(int))
    assert norm(H[sl(i),sl(j)])==0
    # Exact C6 extended effective transport exists WITHOUT a new direct edge.
    H2=H@H;H3=H2@H;A3=H3[sl(i),sl(j)]
    hop=[a/(2j)-r*BETA/2 for a in ALPHA]
    routed=sum(hop[a]@hop[b]@hop[c] for a,b,c in it.permutations(range(3)))
    print(f"existing three-axis route: H block=0, H^2 block={norm(H2[sl(i),sl(j)]):.3e}, H^3 block={norm(A3):.9f}, six-order product defect={norm(A3-routed):.3e}")
    assert norm(H2[sl(i),sl(j)])<1e-12 and norm(A3)>1e-3 and norm(A3-routed)<1e-12
    for tau in (.04,.02,.01):
        U=(vec[sl(i)]*np.exp(-1j*tau*ev))@vec[sl(j)].conj().T
        leading=1j*tau**3*A3/6
        print(f"  existing C6 step tau={tau:.2f}: body-diagonal block/tau^3={norm(U)/tau**3:.9f}, leading coefficient={norm(A3)/6:.9f}, relative error={norm(U-leading)/norm(leading):.6f}")
        assert abs(norm(U)/tau**3-norm(A3)/6)<.005
    # Read the *actual* extended analytic G4 body diagonal coefficient.
    # P_xy carrier centered at (1/2,1/2,0), anchored at (0,0,0).
    for rr in (.3,.5,.8):
        k=kernel(m,rr)
        C=sum(c*B[kp] for (o,a0,b0,kp),c in k.items() if o==("P",0,1) and tuple(a0)==(0,0,0) and tuple(b0)==(1,1,1))
        pred=1j*rr**2/32*(ALPHA[0]+ALPHA[1])+rr**3/16*BETA
        print(f"existing G4 body-diagonal shear block r={rr}: norm={norm(C):.9f}, polynomial coefficient defect={norm(C-pred):.3e}")
        assert norm(C-pred)<1e-12
    direction=unit(x[4]-x[3]);length=norm(x[4]-x[3])
    alpha=sum(direction[a]*ALPHA[a] for a in range(3))
    a=1/(2*length);b=r/(2*length)
    # Illustrative symmetric scaling of odd/Wilson terms, NOT fixed by
    # P7 lengths or C15 on arbitrary graphs. Even arbitrary a != 0, b>=0 works.
    dH=np.zeros_like(H);v=-1j*a*alpha-b*BETA
    dH[sl(i),sl(j)]=v;dH[sl(j),sl(i)]=v.conj().T
    dH[sl(i),sl(i)]=b*BETA;dH[sl(j),sl(j)]=b*BETA
    new=H+dH
    delta=np.trace(new@new-H@H).real
    pred=16*(m+3*r)*b+8*a*a+16*b*b
    ee=np.linalg.eigvalsh(new)
    print(f"conditional new physical link: original vs added C6-form link tr(H^2) change={delta:.9f}, prediction={pred:.9f}, max eigenvalue change={max(abs(ee-ev)):.9f}")
    assert abs(delta-pred)<1e-11 and delta>1e-2
    # Same link length derivative of the specified additional term (1/length)
    # holding physical background/other coefficients fixed. HF consistency only.
    de=1e-5;der=-dH/length
    ep=np.linalg.eigvalsh(H+dH*length/(length+de))[-1];em=np.linalg.eigvalsh(H+dH*length/(length-de))[-1]
    en,V=eigh(new);top=V[:,en>en[-1]-1e-10];hf=np.linalg.eigvalsh(top.conj().T@der@top)
    num=(ep-em)/(2*de)
    print(f"conditional added-link response: top energy dE/dlength={num:.9f}, HF block eigenvalues={hf}")
    assert min(abs(hf-num))<1e-6

def main():
    # The two apices straddle the shared triangular face. All five sample
    # sites already existed. x only generates lengths and independent tests.
    x=np.array([[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[0.,0.,0.],[1.,1.,1.]])
    A=orient([[0,1,2,3],[0,1,2,4]],x)
    B=orient([[0,1,3,4],[1,2,3,4],[2,0,3,4]],x)
    la,lb=geometry(x,A,B)
    a,b=edges(A),edges(B)
    print(f"edge ledger: {len(a)} -> {len(b)}, added={sorted(b-a)}, removed={sorted(a-b)}; minimum total feed +{len(b)-len(a)} q IF all edges physical/exact floor; shared endpoint demand +q/2 each at new endpoints")
    assert len(a)==9 and len(b)==10 and b-a=={(3,4)}
    matter_fe(x,A,B,la,lb)
    actual_g4()
    actual_c6_link(x)
    print("All assertions passed. Spatial 3D tests only; no derived graph-changing C6, P1 arbitration, records or background-free dynamics.")
if __name__=="__main__": main()
