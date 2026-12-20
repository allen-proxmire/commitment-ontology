"""3D, four-component, symmetry-reduced linear G4 reciprocal test.
No preregistration, no nonlinear field simulation. Run Python with NumPy/SciPy.
"""
import itertools as it
from collections import defaultdict
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import lsqr

D=3
Z=(0,)*D
EYE=np.eye(D,dtype=int)
UNIT=[tuple(row) for row in EYE]
O=[("E",)]+[("J",i) for i in range(D)]+[("P",i,i) for i in range(D)]+[("P",i,j) for i in range(D) for j in range(i+1,D)]
P=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.]).astype(complex)]
B=[np.kron(t,s) for t in P for s in P]
BETA=B[12]
ALPHA=[B[4+i+1] for i in range(D)]
SIGMA=[B[i+1] for i in range(D)]
TU=np.kron(P[0],1j*P[2])
MUL={}
for i in range(16):
    for j in range(16):
        vals=[np.trace(k.conj().T@B[i]@B[j])/4 for k in B]
        k=int(np.argmax(np.abs(vals)))
        MUL[i,j]=(k,complex(vals[k]))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def ctr(o):
    c=np.zeros(D)
    if o[0]=="J": c[o[1]]=.5
    elif o[0]=="P" and o[1]!=o[2]: c[o[1]]=c[o[2]]=.5
    return c

# Full signed permutation (cubic) transformations. Spin is axial under
# improper spatial rotations, with beta acting on the upper/lower index.
GROUP=[]
for perm in it.permutations(range(D)):
    for signs in it.product((-1,1),repeat=D):
        R=np.zeros((D,D),int)
        for i in range(D): R[perm[i],i]=signs[i]
        det=int(round(np.linalg.det(R)))
        GROUP.append((perm,signs,det,R))

def transform_o(o,perm,signs):
    if o[0]=="E": return o,1
    if o[0]=="J": return ("J",perm[o[1]]),signs[o[1]]
    i,j=o[1:]; u,v=sorted((perm[i],perm[j]))
    return ("P",u,v),signs[i]*signs[j]

def transform(label,g):
    o,d,der,k=label; perm,signs,det,R=g
    no,s=transform_o(o,perm,signs)
    nd=tuple(R@d)
    if der>=0: s*=signs[der]; der=perm[der]
    ta,sb=divmod(k,4)
    if det<0 and ta in (1,2): s*=-1
    if sb: s*=det*signs[sb-1]; sb=perm[sb-1]+1
    return (no,nd,der,4*ta+sb),s

def phase(label):
    # Hermitian partner d -> -d is the inversion partner; P fixes real vs
    # imaginary coefficients. T is antiunitary and sends each spin Pauli to
    # its negative (tau_y changes sign under conjugation).
    o,d,der,k=label; ta,sb=divmod(k,4)
    inv=(-1 if o[0]=="J" else 1)*(-1 if der>=0 else 1)*(-1 if ta in (1,2) else 1)
    tim=(-1 if o[0]=="J" else 1)*(-1 if ta==2 else 1)*(-1 if sb else 1)
    if inv!=tim or (not any(d) and inv<0): return None
    return 1. if inv>0 else 1j

def samples(o,d,der):
    c2=(2*ctr(o)).astype(int); parity=(np.array(d)-c2)%2
    opts=[]
    for i in range(D):
        if i==der:
            opts.append([(-1,-1.),(1,1.)] if parity[i] else [(-2,-.5),(2,.5)])
        else:
            opts.append([(-1,.5),(1,.5)] if parity[i] else [(0,1.)])
    for choices in it.product(*opts):
        t=np.array([v[0] for v in choices]); weight=np.prod([v[1] for v in choices])
        a2=c2-np.array(d)+t
        assert not np.any(a2%2)
        a=tuple(a2//2); b=add(a,d)
        yield a,b,weight

def basis(maxsep):
    # Exact first-difference interpolation per matter displacement and carrier.
    # L1 restriction is a local matter-bilinear support choice, not a continuum theorem.
    ds=[d for d in it.product(range(-maxsep,maxsep+1),repeat=D) if sum(map(abs,d))<=maxsep]
    seen=set(); columns=[]
    for label in it.product(O,ds,range(-1,D),range(16)):
        if label in seen: continue
        ph=phase(label)
        if ph is None: continue
        orbit={}; allowed=True
        for g in GROUP:
            q,s=transform(label,g)
            if q in orbit and orbit[q]!=s: allowed=False
            orbit[q]=s
        seen.update(orbit)
        if not allowed: continue
        terms=defaultdict(complex)
        for (o,d,der,k),s in orbit.items():
            assert phase((o,d,der,k))==ph
            for a,b,w in samples(o,d,der):
                terms[o,a,b,k]+=ph*s*w
        terms={k:v for k,v in terms.items() if abs(v)>1e-15}
        # Unit coefficient Euclidean norm; numerical normalization, not physics.
        norm=np.sqrt(sum(abs(v)**2 for v in terms.values()))
        if norm: columns.append({k:v/norm for k,v in terms.items()})
    return columns

def hterms(m,r=.5):
    h={Z:[(12,m+3*r)]}
    for i,ei in enumerate(UNIT):
        h[ei]=[(5+i,1/(2j)),(12,-r/2)]
        h[neg(ei)]=[(5+i,-1/(2j)),(12,-r/2)]
    return h

def system(columns,m,r=.5):
    h=hterms(m,r); rows={}; rr=[]; cc=[]; vv=[]
    def row(key):
        if key not in rows: rows[key]=len(rows)
        return rows[key]
    def addcol(eqs,eq,a,b,k,val):
        if abs(val)>1e-14: eqs[eq,a,b,k]+=val
    for col,terms in enumerate(columns):
        eqs=defaultdict(complex)
        for (o,a,b,k),v in terms.items():
            if o[0] in ("E","J"):
                eq=0 if o[0]=="E" else o[1]+1
                for d,hs in h.items():
                    for l,w in hs:
                        p,f=MUL[l,k]; addcol(eqs,eq,sub(a,d),b,p,1j*v*w*f)
                        p,f=MUL[k,l]; addcol(eqs,eq,a,add(b,d),p,-1j*v*w*f)
                if o[0]=="E":
                    addcol(eqs,4,Z,sub(b,a),k,v)
                else:
                    j=o[1]; ej=UNIT[j]
                    addcol(eqs,0,a,b,k,v)
                    addcol(eqs,0,sub(a,ej),sub(b,ej),k,-v)
            elif o[1]==o[2]:
                i=o[1]; ei=UNIT[i]
                addcol(eqs,i+1,add(a,ei),add(b,ei),k,v)
                addcol(eqs,i+1,a,b,k,-v)
            else:
                i,j=o[1:]
                for u,t in [(i,j),(j,i)]:
                    et=UNIT[t]
                    addcol(eqs,u+1,a,b,k,v)
                    addcol(eqs,u+1,sub(a,et),sub(b,et),k,-v)
        for key,v in eqs.items():
            if abs(v)>1e-13: rr.append(row(key)); cc.append(col); vv.append(v)
    targets={}
    for d,hs in h.items():
        for k,w in hs: targets[row((4,Z,d,k))]=w
    A=sp.csr_matrix((vv,(rr,cc)),shape=(len(rows),len(columns)))
    b=np.zeros(len(rows),complex)
    for i,w in targets.items(): b[i]=w
    Ar=sp.vstack((A.real,A.imag),format="csr")
    br=np.r_[b.real,b.imag]
    # Drop exactly zero equations (generated by real/imag split).
    mask=(np.diff(Ar.indptr)>0)|(br!=0)
    return Ar[mask],br[mask]

def fit(A,b):
    s=lsqr(A,b,atol=1e-13,btol=1e-13,iter_lim=20000)
    return s[0],np.linalg.norm(A@s[0]-b)/np.linalg.norm(b),s

def hsymbol(k,m,r=.5):
    return sum(a*np.sin(t) for a,t in zip(ALPHA,k))+BETA*(m+r*np.sum(1-np.cos(k)))

def combine(columns,x):
    ker=defaultdict(complex)
    for terms,z in zip(columns,x):
        for key,v in terms.items(): ker[key]+=v*z
    return {k:v for k,v in ker.items() if abs(v)>1e-14}

def vertices(ker,kout,kin):
    V={o:np.zeros((4,4),complex) for o in O}
    for (o,a,b,k),v in ker.items():
        V[o]+=v*np.exp(-1j*np.dot(kout,a)+1j*np.dot(kin,b))*B[k]
    return V

def verification(ker,m):
    rng=np.random.default_rng(14)
    err=[0.]*7
    R=np.array([[0,-1,0],[1,0,0],[0,0,1]])
    S=np.kron(P[0],np.diag(np.exp(-1j*np.pi*np.array([1,-1])/4)))
    perm=(1,0,2); signs=(1,-1,1)
    for _ in range(5):
        a,b=rng.uniform(-2,2,(2,3)); q=b-a
        V=vertices(ker,a,b); Vr=vertices(ker,R@a,R@b); Vi=vertices(ker,-a,-b)
        err[6]=max(err[6],np.max(abs(vertices(ker,a,a)["E",]-hsymbol(a,m))))
        Vh=vertices(ker,b,a)
        Ho,Hi=hsymbol(a,m),hsymbol(b,m)
        cm=lambda X:1j*(Ho@X-X@Hi)
        dm=1-np.exp(-1j*q); dp=np.exp(1j*q)-1
        err[0]=max(err[0],np.max(abs(cm(V["E",])+sum(dm[i]*V["J",i] for i in range(D)))))
        for i in range(D):
            v=cm(V["J",i])+dp[i]*V["P",i,i]+sum(dm[j]*V["P",min(i,j),max(i,j)] for j in range(D) if i!=j)
            err[1]=max(err[1],np.max(abs(v)))
        for o in O:
            no,sign=transform_o(o,perm,signs)
            X=V[o]*np.exp(-1j*np.dot(q,ctr(o)))
            Y=Vi[o]*np.exp(1j*np.dot(q,ctr(o)))
            W=Vr[no]*np.exp(-1j*np.dot(R@q,ctr(no)))
            parity=-1 if o[0]=="J" else 1
            err[2]=max(err[2],np.max(abs(Y-parity*BETA@X@BETA)))
            err[3]=max(err[3],np.max(abs(Y-parity*TU@X.conj()@TU.conj().T)))
            err[4]=max(err[4],np.max(abs(W-sign*S@X@S.conj().T)))
            err[5]=max(err[5],np.max(abs(Vh[o]-V[o].conj().T)))
    print("independent vertex checks E,J,parity,T,C4,Hermitian,total E:",",".join(f"{x:.3e}" for x in err),flush=True)
    assert max(err)<1e-8

def spin_columns(columns,m):
    # Rest positive-energy spin doublet. q along x; transverse b_y cosine.
    # Exact derivative at q=0 includes the positive-band spinor derivative.
    U=np.vstack((np.eye(2),np.zeros((2,2))))
    W=np.vstack((np.zeros((2,2)),P[1]/(4*m))) # derivative of U(+q/2)
    mats=[]
    for terms in columns:
        val=np.zeros((2,2),complex)
        for (o,a,b,k),v in terms.items():
            if o!=("J",1): continue
            M=B[k]
            val+=.5*v*(W.conj().T@M@U-U.conj().T@M@W-.5j*(a[0]+b[0])*(U.conj().T@M@U))
        mats.append(val)
    # P7f centered spin curl: b_y=cos(q x) gives Fourier element i q sigma_z/8.
    target=1j*P[3]/8
    mat=np.array(mats).reshape(len(columns),4).T
    spin=np.vstack((mat.real,mat.imag))
    rhs=np.r_[target.ravel().real,target.ravel().imag]
    return spin,rhs,mats

def moment_matrix(columns,degree=2):
    exps=[p for p in it.product(range(degree+1),repeat=6) if sum(p)<=degree]
    rows={}; rr=[]; cc=[]; vv=[]
    for col,terms in enumerate(columns):
        vals=defaultdict(complex)
        for (o,a,b,k),v in terms.items():
            powers=np.array([*a,*b],float)
            for p in exps:
                w=np.prod(np.power(powers,p))
                if w: vals[o,k,p]+=v*w
        for key,v in vals.items():
            if abs(v)>1e-13:
                if key not in rows: rows[key]=len(rows)
                rr.append(rows[key]);cc.append(col);vv.append(v)
    M=sp.csr_matrix((vv,(rr,cc)),shape=(len(rows),len(columns)))
    M=sp.vstack((M.real,M.imag),format="csr")
    norms=np.sqrt(np.asarray(M.multiply(M).sum(axis=1)).ravel())
    mask=norms>1e-14
    return sp.diags(1/norms[mask])@M[mask]

def spinors(k,m,r=.5):
    s=np.sin(k); M=m+r*np.sum(1-np.cos(k)); E=np.sqrt(np.dot(s,s)+M*M)
    U=np.sqrt((E+M)/(2*E))*np.vstack((np.eye(2),sum(s[i]*P[i+1] for i in range(3))/(E+M)))
    return U,E

def band_columns(columns,m,kind,q=np.pi/8,ky=.35,kz=.15):
    kin=np.array([-q/2,ky,kz]); kout=np.array([q/2,ky,kz])
    U,e=spinors(kin,m); V,f=spinors(kout,m)
    assert abs(e-f)<1e-14
    idx={o for o in O if (kind=="shift" and o==("J",1)) or (kind=="conformal" and o[0]=="P" and o[1]==o[2])}
    spin=[V.conj().T@M@U for M in B]
    mats=[]
    for terms in columns:
        S=np.zeros((2,2),complex)
        for (o,a,b,k),v in terms.items():
            if o in idx: S+=.5*v*np.exp(-1j*np.dot(kout,a)+1j*np.dot(kin,b))*spin[k]
        mats.append(S)
    return np.array(mats)

def block(mats,x): return np.einsum("n,nij->ij",x,mats)
def split(V): return 2*np.linalg.svd(V,compute_uv=False)
def main():
    np.set_printoptions(precision=6)
    # Increase matter-bilinear range only if smaller finite-local ansatz fails.
    for maxsep in (1,2,3,4,5,6):
        cols=basis(maxsep); A,b=system(cols,.3)
        x,err,s=fit(A,b)
        print(f"3D m=.3 r=.5 separation L1<={maxsep}: parameters={len(cols)} equations={A.shape[0]} residual={err:.5e} stop={s[1]} iterations={s[2]}",flush=True)
        if err<1e-9: break
    else:
        print("No exact solution in searched ansatz; do not infer impossibility.");return
    m=.3
    verification(combine(cols,x),m)
    spin,rhs,mats=spin_columns(cols,m)
    S=block(np.array(mats),x)
    print("unconstrained rest spin/curl coefficient vs P7f:",8*np.trace((-1j*P[3])@S).real/2,"matrix",S,flush=True)
    # Is the leading spin response forced for every admissible solution of
    # the Ward equations in this basis? Project all nonzero functionals onto
    # the row space; nonzero null projection would signal an independent choice.
    row_defects=[]
    for row in spin:
        n=np.linalg.norm(row)
        if n<1e-12: continue
        proj=lsqr(A.T,row,atol=1e-13,btol=1e-13,iter_lim=20000)
        row_defects.append(np.linalg.norm(row-A.T@proj[0])/n)
    print(f"spin row-space relative defect max={max(row_defects,default=0):.3e} (nonzero functionals={len(row_defects)})",flush=True)
    # Impose the full two-by-two derivative, not only a chosen spin projection.
    SA=sp.vstack((A,sp.csr_matrix(spin)),format="csr")
    sb=np.r_[b,rhs]
    xs,err,s=fit(SA,sb)
    serr=np.linalg.norm(spin@xs-rhs)
    werr=np.linalg.norm(A@xs-b)/np.linalg.norm(b)
    print(f"spin-matched fit: total={err:.3e} Ward={werr:.3e} spin={serr:.3e} stop={s[1]} iterations={s[2]}",flush=True)
    if max(serr,werr)>1e-8:
        print("Exact spin coefficient not jointly found in this ansatz at m=.3; use Ward-only solution as comparator.")
        SA=A; xs=x
    else:
        verification(combine(cols,xs),m)
    # Same local/symmetry ansatz at a smaller lattice mass, as an independent
    # check of the finite-mass nature of the curl coefficient.
    A2,b2=system(cols,.03); x2,e2,s2=fit(A2,b2)
    sp2,rhs2,ma2=spin_columns(cols,.03); S2=block(np.array(ma2),x2)
    print(f"m=.03 same support: residual={e2:.3e}; unconstrained spin ratio={8*np.trace((-1j*P[3])@S2).real/2:.9f}",flush=True)
    # Null search with zero Fourier jets through degree 2 and (where feasible)
    # the exact full P7f rest-spin matching constraint held fixed.
    M=moment_matrix(cols,2)
    N=sp.vstack((SA,M),format="csr")
    for kind in ("conformal","shift"):
        mats=band_columns(cols,m,kind)
        # Both channels of trace target used; choose one with larger null projection.
        best=None
        for target in [np.trace(mats,axis1=1,axis2=2).real/2,np.trace(mats,axis1=1,axis2=2).imag/2]:
            if np.linalg.norm(target)<1e-12: continue
            pr=lsqr(N.T,target,atol=1e-13,btol=1e-13,iter_lim=20000)
            rem=target-N.T@pr[0]
            frac=np.linalg.norm(rem)/np.linalg.norm(target)
            if best is None or frac>best[0]: best=(frac,rem,pr)
        if best is None: continue
        frac,rem,pr=best
        print(f"null target {kind}: fraction={frac:.8e} stop={pr[1]} iterations={pr[2]}",flush=True)
        if frac<1e-7:
            print("No witness for this target (not uniqueness proof).",flush=True);continue
        nu=rem/np.linalg.norm(rem)
        defects=(np.linalg.norm(A@nu)/np.linalg.norm(b),np.linalg.norm(spin@nu),np.linalg.norm(M@nu))
        print(f"  defects Ward,spin,jet={','.join(f'{v:.3e}' for v in defects)}",flush=True)
        if np.linalg.norm(N@nu)>1e-7: print("  not an accepted witness");continue
        base=block(mats,xs); delta=block(mats,nu)
        print(f"  delta degenerate-block Frobenius={np.linalg.norm(delta):.9f}; split baseline={split(base)}, plus null={split(base+delta)}",flush=True)
        verification(combine(cols,xs+nu),m)
    print("Tests complete. Fixed lattice, linear free matter, not a physical record law.",flush=True)

if __name__=="__main__":main()
