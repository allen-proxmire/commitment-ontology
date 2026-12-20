"""Post-hoc G4 curvature-selection tests (2D free Wilson stand-in).
Run from repo: python WORKSPACE/curvature_selection/curvature_checks.py [G4 source]
"""
from pathlib import Path
import sys,itertools
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsqr
from scipy.linalg import eigh

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"reciprocal_metric"))
sys.path.insert(0,str(HERE.parent/"g4_stock_response"))
from reciprocal_checks import (solve,DEFAULT,maxabs,plus,minus,coeffs,dense_H,dense_form,
                               comm,H1d,form1d,hsymbol)


def center(o):
    c=np.zeros(2)
    if o[0]=="J": c[o[1]]=.5
    if o[0]=="P" and o[1]!=o[2]:
        c[o[1]]=c[o[2]]=.5
    return c


def stencil_fit(ns):
    """Define operational spatial derivative tests, NOT unique lattice calculus.
    For fixed matter separation and spin indices, expand carrier weights centered
    at the bilinear midpoint into centered interpolation plus one difference.
    """
    A,b,var=ns["A"],ns["b"],ns["var"]
    # compare allowed carrier sampling relative to matter-bilinear midpoint.
    offsets=np.array([(np.array(a)+b_)/2-center(o) for o,a,b_,i,j in var])
    # nearest anchors on the carrier sublattice. A half-integer midpoint needs
    # interpolation across two nearest carrier anchors, integer midpoint one.
    half=np.abs(offsets-np.round(offsets))
    nearest=np.max(np.abs(offsets)-half,axis=1)<1e-12
    shell=np.sum(np.abs(offsets)-half,axis=1)<=1+1e-12
    for label,mask in [("centered nearest anchors",nearest),("one extra axial shell",shell)]:
        B=A[:,mask]
        sol=lsqr(B,b,atol=1e-14,btol=1e-14,iter_lim=20000)
        err=np.linalg.norm(B@sol[0]-b)/np.linalg.norm(b)
        print(f"sampling {label}: variables={mask.sum()}, residual={err:.8e}, stop={sol[1]} iterations={sol[2]} normal_res={sol[7]:.3e}")
    # An exact ansatz for centered interpolation or one centered first difference
    # and no separately weighted mixed/second differences for each bilinear.
    groups={}
    for (o,a,b_,i,j),col in var.items():
        d=tuple(np.array(b_)-a)
        s=tuple(np.array(np.array(a)+b_-2*center(o),dtype=int)) # twice offset
        groups.setdefault((o,d,i,j),{})[s]=col
    ri=[]; ci=[]; vs=[]; ncols=0
    nn=0
    for group in groups.values():
        sample=next(iter(group))
        interp=[[(0,1.)] if u%2==0 else [(-1,.5),(1,.5)] for u in sample]
        deriv=[[(-2,-.5),(2,.5)] if u%2==0 else [(-1,-1.),(1,1.)] for u in sample]
        for direction in [-1,0,1]: # value, x derivative, y derivative
            xy=[deriv[k] if k==direction else interp[k] for k in range(2)]
            elems=[((a,b),va*vb) for ((a,va),(b,vb)) in itertools.product(*xy)]
            if not all(s in group for s,v in elems): continue
            for s,v in elems:
                ri.append(group[s]); ci.append(ncols); vs.append(v)
            ncols+=1
    C=sparse.csr_matrix((vs,(ri,ci)),shape=(A.shape[1],ncols))
    B=A@C
    sol=lsqr(B,b,atol=1e-14,btol=1e-14,iter_lim=20000)
    err=np.linalg.norm(B@sol[0]-b)/np.linalg.norm(b)
    print(f"centered value + at most one difference: variables={ncols}, residual={err:.8e}, stop={sol[1]} iterations={sol[2]} normal_res={sol[7]:.3e}")
    # Do not assert a no-go from this particular operational definition.
    return C,B,sol[0]


def rotations(ns):
    # Rotation by 90 degrees of carrier kernels. Link and face anchor shifts
    # compensate negative axis directions. Proper rotation of Pauli spinor.
    var=ns["var"]
    R=np.array([[0,-1],[1,0]])
    axes=R@np.eye(2,dtype=int)
    phase=np.exp(-1j*np.pi*np.array([1.,-1.])/4)
    dest=np.empty(len(var),int); fac=np.empty(len(var),complex)
    hdest=np.empty(len(var),int)
    def ax(i):
        v=axes[:,i]; j=int(np.nonzero(v)[0][0]); return j,int(v[j])
    for (o,a,b,i,j),p in var.items():
        shift=np.zeros(2,dtype=int); sign=1
        if o[0]=="E": no=o
        elif o[0]=="J":
            k,t=ax(o[1]); no=("J",k); sign=t
            if t<0: shift+=axes[:,o[1]]
        elif o[1]==o[2]:
            k,t=ax(o[1]); no=("P",k,k)
        else:
            k,t=ax(o[1]); l,u=ax(o[2]); no=("P",min(k,l),max(k,l)); sign=t*u
            if t<0: shift+=axes[:,o[1]]
            if u<0: shift+=axes[:,o[2]]
        key=(no,tuple(R@a-shift),tuple(R@b-shift),i,j)
        dest[p]=var[key]; fac[p]=sign*phase[i]*phase[j].conjugate()
        hdest[p]=var[o,b,a,j,i]
    def rot(u):
        out=np.empty_like(u); out[dest]=u*fac; return out
    def sym(u):
        u=(u+u[hdest].conj())/2
        u1=rot(u); u2=rot(u1); u3=rot(u2)
        return (u+u1+u2+u3)/4
    return sym,rot


def band_target(ns,kind,q,ky):
    k1=np.array([-q/2,ky]); k2=np.array([q/2,ky])
    u1=eigh(hsymbol(ns,k1))[1][:,-1]; u2=eigh(hsymbol(ns,k2))[1][:,-1]
    t=np.zeros(len(ns["var"]),complex)
    for (o,a,b,i,j),idx in ns["var"].items():
        if (kind=="shift" and o==("J",1)) or (kind=="conformal" and o[0]=="P" and o[1]==o[2]):
            t[idx]=(.5*u2[i].conj()*u1[j]*np.exp(-1j*np.dot(k2,a)+1j*np.dot(k1,b))).conj()
    return t


def moments(ns,degree):
    # Zero momentum jets of the FULL local vertex in incoming and outgoing
    # momenta (not merely on-shell charges), separately for each carrier and
    # spin matrix entry. This does not demand vanishing response at finite k.
    exps=[p for p in itertools.product(range(degree+1),repeat=4) if sum(p)<=degree]
    rows={}; ri=[]; ci=[]; vals=[]
    for (o,a,b,i,j),col in ns["var"].items():
        for p in exps:
            key=(o,i,j,p)
            row=rows.setdefault(key,len(rows))
            v=np.prod(np.power(np.array([*a,*b],float),p))
            if v:
                ri.append(row);ci.append(col);vals.append(v)
    M=sparse.csr_matrix((vals,(ri,ci)),shape=(len(rows),len(ns["var"])),dtype=complex)
    norm=np.sqrt(np.asarray(M.multiply(M.conj()).sum(axis=1)).real.ravel())
    norm[norm==0]=1
    return sparse.diags(1/norm)@M


def strict_nonuniqueness(ns,C,B,z):
    A,b=ns["A"],ns["b"]
    sym,rot=rotations(ns)
    base=sym(C@z)
    err=np.linalg.norm(A@base-b)/np.linalg.norm(b)
    assert err<1e-9 and np.linalg.norm(rot(base)-base)<1e-10
    print(f"strict solution after Hermitian + C4 projection: residual={err:.3e}, rotation defect={np.linalg.norm(rot(base)-base):.3e}")
    for degree in (-1,1,2):
        M=moments(ns,degree) if degree>=0 else None
        Bfit=sparse.vstack([B,M@C],format="csr") if M is not None else B
        # Null projection: remove row-space component of a physical off-diagonal
        # band-response functional. This is an existence test, not exhaustive rank.
        for kind in ("conformal","shift"):
            q=4*np.pi*4/128; ky=.35
            t=band_target(ns,kind,q,ky)
            ts=sym(t)
            tz=C.conj().T@ts
            sol=lsqr(Bfit.conj().T,tz,atol=2e-14,btol=2e-14,iter_lim=20000)
            rem=tz-Bfit.conj().T@sol[0]
            frac=np.linalg.norm(rem)/np.linalg.norm(tz)
            relnull=np.linalg.norm(Bfit@rem)/np.linalg.norm(tz)
            print(f"strict null target degree={degree} {kind}: projected fraction={frac:.8e} null defect={relnull:.3e} stop={sol[1]} iterations={sol[2]}")
            if frac<1e-7: continue
            nu=sym(C@rem)
            nu/=np.linalg.norm(nu)
            nerr=np.linalg.norm(A@nu)/np.linalg.norm(b)
            serr=np.linalg.norm(C@lsqr(C,nu,atol=1e-14,btol=1e-14)[0]-nu)
            jet=np.linalg.norm(M@nu) if M is not None else 0.
            shift=np.vdot(t,nu)
            print(f"  unit-norm Hermitian C4 null: defect={nerr:.3e}, rotation={np.linalg.norm(rot(nu)-nu):.3e}, strict-basis={serr:.3e}, jet={jet:.3e}, degenerate-band element change={shift.real:.8e}{shift.imag:+.8e}i")
            assert max(nerr,serr,jet)<1e-8
            # Candidate with same total E and all Ward identities.
            combined=base+nu
            assert np.linalg.norm(A@combined-b)/np.linalg.norm(b)<1e-8
            if abs(shift)>1e-6:
                print(f"  strict non-uniqueness witness: {kind} split base={2*abs(np.vdot(t,base)):.8f}, shifted={2*abs(np.vdot(t,combined)):.8f}")


def lap(f):
    return sum(minus(plus(f,i),i) for i in range(2))


def transverse(v):
    div=sum(minus(v[i],i) for i in range(2))
    return [lap(v[i])-plus(div,i) for i in range(2)]


def Aform(L,weights):
    """A_i(x) Hermitian directed nearest-neighbor sine-hop on i link.
    Uniform sum is sin k_i times spin identity, a polar vector odd under T.
    """
    x,y=np.indices((L,L))
    out=np.zeros((2*L*L,2*L*L),complex)
    for j,f in enumerate(weights):
        for i in range(2):
            row=2*(x*L+y)+i
            col=2*((x+(j==0))%L*L+(y+(j==1))%L)+i
            out[row,col]+=f/(2j)
            out[col,row]-=f/(2j)
    return out


def scalar_form(s):
    # spatial stress improvement, scalar F_x=site occupation
    a,b,c=s
    f=minus(plus(a,1),1)+minus(plus(b,0),0)-minus(minus(c,0),1)
    return np.diag(np.repeat(f.ravel(),2))


def vector_stress_coeff(s):
    a,b,c=s
    return [-2*plus(b,0)+minus(c,1),-2*plus(a,1)+minus(c,0)]


def improvement_checks(ns):
    L=7; rng=np.random.default_rng(98)
    H=dense_H(ns,L)
    a=rng.normal(size=(L,L)); d=[rng.normal(size=(L,L)) for _ in range(2)]
    s=[minus(d[0],0),minus(d[1],1),plus(d[0],1)+plus(d[1],0)]
    grad=[plus(a,i) for i in range(2)]
    Qv=Aform(L,transverse(d))
    energy=maxabs(Aform(L,transverse(grad)))
    momentum=maxabs(comm(H,Qv)-comm(H,Aform(L,vector_stress_coeff(s))))
    scalar=maxabs(scalar_form(s))
    uniform=[np.ones((L,L)),np.ones((L,L))]
    uniform_err=max(maxabs(Aform(L,transverse(uniform))),maxabs(scalar_form([*uniform,uniform[0]])))
    # Independent operator test with a generic state, current divergence and momentum
    # identity verified above by arbitrary smeared pure gauge.
    print(f"improvements pure gauge: scalar={scalar:.3e}, vector energy={energy:.3e}, vector momentum={momentum:.3e}, uniform={uniform_err:.3e}")
    assert max(scalar,energy,momentum,uniform_err)<1e-11
    # Direct test on scalar and vector transformation under spatial half-turn uses
    # tensor placement shifts implicitly via the difference identities above.
    # 2D massive single Pauli cone is not assumed reflection/time-reversal invariant.
    L=9; H=dense_H(ns,L)
    # Verify nonuniform physical profiles change spectrum of H, not just a
    # linearized relabeling, by finite band splitting in a larger sector below.


def probe(ns,q_idx,ky,kind):
    """Fixed external sinusoidal metric. Compare linear Bragg splitting
    in the degenerate positive band with kx=±q/2.
    """
    L=128; x=np.arange(L)
    q=4*np.pi*q_idx/L; k1=-q/2; k2=q/2
    f=np.cos(q*x)
    H=H1d(ns,L,ky)
    u1=eigh(hsymbol(ns,(k1,ky)))[1][:,-1]
    u2=eigh(hsymbol(ns,(k2,ky)))[1][:,-1]
    V=np.stack([(np.exp(1j*k*x)[:,None]*u[None,:]).ravel()/np.sqrt(L)
                for k,u in [(k1,u1),(k2,u2)]],axis=1)
    E=eigh(hsymbol(ns,(k1,ky)))[0][-1]
    assert maxabs(H@V-E*V)<1e-12
    fac=-4*np.sin(q/2)**2
    if kind=="conformal":
        # pure conformal spatial field only (s_xx=s_yy=f), not lapse.
        base=form1d(ns,L,ky,{("P",0,0):f,("P",1,1):f})
        extra=sparse.diags(np.repeat(fac*f,2))
    elif kind=="shift":
        base=form1d(ns,L,ky,{("J",1):f})
        extra=sparse.diags(np.repeat(fac*f*np.sin(ky),2))
    else: raise ValueError(kind)
    mat=V.conj().T@(base@V); delta=V.conj().T@(extra@V)
    # Degenerate positive-band splitting is linear in small field amplitude.
    # Choose two illustrative fixed coefficients, not fitted to observations.
    def split(mat):
        es=eigh(mat)[0]; return es[-1]-es[0]
    s0=split(mat); s1=split(mat+delta)
    # An operator related by infinitesimal unitary change of basis has zero matrix
    # elements within an exactly degenerate eigenspace: P[H,Q]P=0.
    # The nonzero delta projected there certifies a physical difference for
    # fixed external geometry; spectra not just change of matter basis.
    d=maxabs(delta)
    # Verify by actual eigenvalues at one field amplitude, avoiding gap crossing.
    # Both band states isolated in finite sector except their twofold degeneracy.
    amp=1e-5
    ev0=eigh(H.toarray(),eigvals_only=True)
    idx=np.argsort(abs(ev0-E))[:2]; idx.sort()
    ev1=eigh((H+amp*base).toarray(),eigvals_only=True)
    ev2=eigh((H+amp*(base+extra)).toarray(),eigvals_only=True)
    num0=(ev1[idx[1]]-ev1[idx[0]])/amp
    num1=(ev2[idx[1]]-ev2[idx[0]])/amp
    assert max(abs(num0-s0),abs(num1-s1))<2e-3
    overlap=abs(np.vdot(u2,u1))
    want=abs(fac)*overlap*(1 if kind=="conformal" else abs(np.sin(ky)))/2
    assert abs(d-want)<1e-11 and d>1e-7
    print(f"{kind} q={q:.6f}: projected |delta|={d:.8f}, split base={s0:.8f}, +improvement={s1:.8f}, direct={num0:.8f},{num1:.8f}, |delta|/(4sin²(q/2))={d/abs(fac):.8f}")


def spin_probe(ns,q_idx):
    L=128; x=np.arange(L); q=4*np.pi*q_idx/L
    kx=q/2; ky=0.
    u1=eigh(hsymbol(ns,(-kx,ky)))[1][:,-1]
    u2=eigh(hsymbol(ns,(kx,ky)))[1][:,-1]
    p1=(np.exp(-1j*kx*x)[:,None]*u1).ravel()/np.sqrt(L)
    p2=(np.exp(1j*kx*x)[:,None]*u2).ravel()/np.sqrt(L)
    # b_y=cos(qx); y link shares same x as anchor. Curl centered at place
    # in P7f spin comparator, using central derivative of b_y.
    f=np.cos(q*x)
    J=form1d(ns,L,ky,{("J",1):f})
    # Orbital shift sin ky=0. Spin term +(D_center b_y)*sigma_z/4.
    curl=-np.sin(q*x)*np.sin(q)
    spin=sparse.diags((curl[:,None]*np.array([1.,-1.])[None,:]/4).ravel())
    j=np.vdot(p2,J@p1)
    p=np.vdot(p2,spin@p1)
    ratio=j/p if abs(p)>1e-14 else np.nan
    print(f"spin-only ky=0 q={q:.6f}: |G4|={abs(j):.8f}, |P7f|={abs(p):.8f}, complex ratio={ratio.real:.6f}{ratio.imag:+.6f}i")


def main():
    path=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else DEFAULT
    ns=solve(path,.3,.5,2,"sym")
    print(f"unrestricted R=2 r=.5 m=.3 residual={ns['resid']:.3e}")
    C,B,z=stencil_fit(ns)
    strict_nonuniqueness(ns,C,B,z)
    improvement_checks(ns)
    for kind in ("conformal","shift"):
        for qi in (1,2,4,8): probe(ns,qi,.35,kind)
    for qi in (1,2,4,8): spin_probe(ns,qi)
    print("All numerical identity and spectrum assertions passed. Stencil fit diagnostics are not universal impossibility theorems; 2D fixed external fields only.")


if __name__=="__main__":
    main()
