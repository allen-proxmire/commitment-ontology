"""Analytic reciprocal tensor from the existing Wilson generator and clock coupling.
3D fixed cubic graph; post-hoc operator/pure-relabel tests, no dynamic geometry.
Run from repo root: OPENBLAS_NUM_THREADS=1 python WORKSPACE/relation_variation/relation_variation.py
"""
from pathlib import Path
import sys
from collections import defaultdict
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsqr
from scipy.linalg import eigh

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"three_d_reciprocal"))
from three_d_checks import (B,P,BETA,ALPHA,O,UNIT,ctr,hsymbol,basis,system,fit,combine,
                            verification,moment_matrix,spin_columns,band_columns,block,split,
                            spinors,add,neg)

I=np.eye(4,dtype=complex)
Z=(0,)*3
ZZ=(Z,Z)
def anti(X,Y): return X@Y+Y@X
def comm(X,Y): return X@Y-Y@X

def analytic(kout,kin,m,r=.5,lam=.25):
    """Centered vertices; delta_i = 2 sin[(kout_i-kin_i)/2]."""
    Ho,Hi=hsymbol(kout,m,r),hsymbol(kin,m,r)
    H=(Ho+Hi)/2; D=(Ho-Hi)/2
    mid=(kout+kin)/2
    A=[ALPHA[i]*np.cos(mid[i])+BETA*r*np.sin(mid[i]) for i in range(3)]
    C=[anti(H,a)/2 for a in A]
    J=[C[i]+lam*comm(D,A[i]) for i in range(3)]
    Q={(i,j):(1-2*lam)*C[i]@A[j]+2*lam*C[j]@A[i] for i in range(3) for j in range(3)}
    return H,J,Q,A,C

def ward(m,r=.5):
    rng=np.random.default_rng(522)
    err=np.zeros(6); scalar_def=0.; asym=0.
    for _ in range(30):
        ko,ki=rng.uniform(-np.pi,np.pi,(2,3))
        df=2*np.sin((ko-ki)/2)
        Ho,Hi=hsymbol(ko,m,r),hsymbol(ki,m,r)
        E,J,Q,A,C=analytic(ko,ki,m,r)
        E2,J2,Q2,*_=analytic(ki,ko,m,r)
        err[0]=max(err[0],np.max(abs(Ho-Hi-sum(df[i]*A[i] for i in range(3)))))
        err[1]=max(err[1],np.max(abs(Ho@E-E@Hi-sum(df[i]*J[i] for i in range(3)))))
        for i in range(3):
            err[2]=max(err[2],np.max(abs(Ho@J[i]-J[i]@Hi-sum(df[j]*Q[i,j] for j in range(3)))))
        err[3]=max(err[3],max(np.max(abs(Q[i,j]-Q[j,i])) for i in range(3) for j in range(3)))
        err[4]=max(err[4],np.max(abs(E-E2.conj().T)),max(np.max(abs(J[i]-J2[i].conj().T)) for i in range(3)),
                   max(np.max(abs(Q[i,j]-Q2[i,j].conj().T)) for i in range(3) for j in range(3)))
        V,En=spinors(ki,m,r)
        e,js,ps,*_=analytic(ki,ki,m,r)
        vv=np.array([np.trace(V.conj().T@(ALPHA[i]*np.cos(ki[i])+BETA*r*np.sin(ki[i]))@V).real/2 for i in range(3)])
        err[5]=max(err[5],np.max(abs(e-hsymbol(ki,m,r))),max(np.max(abs(V.conj().T@js[i]@V-I[:2,:2]*En*vv[i])) for i in range(3)),
                   max(np.max(abs(V.conj().T@ps[i,j]@V-I[:2,:2]*En*vv[i]*vv[j])) for i in range(3) for j in range(3)))
        # Scalar-only J satisfies energy, but its direct momentum tensor is not symmetric.
        e0,j0,p0,*_=analytic(ko,ki,m,r,lam=0.)
        scalar_def=max(scalar_def,np.max(abs(Ho@e0-e0@Hi-sum(df[i]*j0[i] for i in range(3)))))
        asym=max(asym,max(np.max(abs(p0[i,j]-p0[j,i])) for i in range(3) for j in range(3)))
    print(f"analytic m={m} r={r}: diff,energy,momentum,symmetry,Hermitian,band={','.join(f'{x:.3e}' for x in err)}",flush=True)
    print(f"  scalar-only current energy defect={scalar_def:.3e}, stress asymmetry={asym:.6f}",flush=True)
    assert max(err)<1e-11 and scalar_def<1e-11 and asym>1e-3

# Exact Laurent-polynomial expansion; exponent tuples are in half units of
# the outgoing and incoming momenta. Do not infer finite locality from samples.
def padd(*polys):
    out=defaultdict(lambda:np.zeros((4,4),complex))
    for poly in polys:
        for k,v in poly.items(): out[k]+=v
    return {k:v for k,v in out.items() if np.max(abs(v))>1e-14}
def pscale(a,s): return {k:s*v for k,v in a.items()}
def pmul(a,b):
    out=defaultdict(lambda:np.zeros((4,4),complex))
    for (u,v),M in a.items():
        for (x,y),N in b.items(): out[add(u,x),add(v,y)]+=M@N
    return {k:v for k,v in out.items() if np.max(abs(v))>1e-14}
def panti(a,b): return padd(pmul(a,b),pmul(b,a))
def pcomm(a,b): return padd(pmul(a,b),pscale(pmul(b,a),-1))

def poly(m,r=.5):
    ko={ZZ:BETA*(m+3*r)}; ki=ko.copy()
    aa=[]
    for i,e in enumerate(UNIT):
        t=add(e,e); nt=neg(t)
        hplus=ALPHA[i]/(2j)-r*BETA/2
        hminus=-ALPHA[i]/(2j)-r*BETA/2
        ko[t,Z]=hplus; ko[nt,Z]=hminus
        ki[Z,t]=hplus; ki[Z,nt]=hminus
        aa.append({(e,e):ALPHA[i]/2+r*BETA/(2j),(neg(e),neg(e)):ALPHA[i]/2-r*BETA/(2j)})
    H=pscale(padd(ko,ki),.5); D=pscale(padd(ko,pscale(ki,-1)),.5)
    cc=[pscale(panti(H,a),.5) for a in aa]
    out={("E",):H}
    for i in range(3): out["J",i]=padd(cc[i],pscale(pcomm(D,aa[i]),.25))
    for i in range(3):
        for j in range(i,3):
            out["P",i,j]=pscale(padd(pmul(cc[i],aa[j]),pmul(cc[j],aa[i])),.5)
    return out

def kernel(m,r=.5):
    pol=poly(m,r); out={}
    reach=0; delta=0.; count=0
    for o,terms in pol.items():
        c=np.array(2*ctr(o),int)
        for (u,v),M in terms.items():
            # V_anchor = exp(-i (kout-kin).ctr) V_center
            a2=-np.array(u)+c; b2=np.array(v)+c
            assert not np.any(a2%2) and not np.any(b2%2)
            a,b=tuple(a2//2),tuple(b2//2)
            reach=max(reach,sum(abs(x-y) for x,y in zip(a,b)))
            delta=max(delta,np.sum(abs((np.array(a)+b)/2-ctr(o))))
            for k,pauli in enumerate(B):
                val=np.trace(pauli.conj().T@M)/4
                if abs(val)>1e-13: out[o,a,b,k]=val;count+=1
    print(f"explicit analytic kernel: Pauli-bilinears={count}, max matter L1 separation={reach}, max midpoint-to-carrier L1={delta:.1f}",flush=True)
    assert reach<=3 and delta<=.5+1e-12
    return out

def membership(cols,ker):
    # Fit exact analytic coefficient array in the previous symmetry-adapted real basis.
    keys={}
    for terms in cols:
        for k in terms:
            if k not in keys: keys[k]=len(keys)
    for k in ker:
        if k not in keys: keys[k]=len(keys)
    rr=[];cc=[];vv=[]
    for i,terms in enumerate(cols):
        for k,v in terms.items(): rr.append(keys[k]);cc.append(i);vv.append(v)
    T=sp.csr_matrix((vv,(rr,cc)),shape=(len(keys),len(cols)))
    target=np.zeros(len(keys),complex)
    for k,v in ker.items(): target[keys[k]]=v
    M=sp.vstack((T.real,T.imag),format="csr")
    b=np.r_[target.real,target.imag]
    ans=lsqr(M,b,atol=1e-14,btol=1e-14,iter_lim=3000)[0]
    err=np.linalg.norm(M@ans-b)/np.linalg.norm(b)
    print(f"membership in strict 3D cubic/parity/T centered basis: {err:.3e}",flush=True)
    assert err<1e-11
    # Exact local clock density constraints (including absent coefficients)
    ekeys=[k for k in keys if k[0]==("E",)]
    mask=np.array([keys[k] for k in ekeys])
    ET=sp.vstack((T[mask].real,T[mask].imag),format="csr")
    return ans,ET

def null_clock(cols,x,ET):
    A,b=system(cols,.3)
    print(f"independent original Ward residual of analytic coefficients={np.linalg.norm(A@x-b)/np.linalg.norm(b):.3e}",flush=True)
    spin,rhs,_=spin_columns(cols,.3)
    print(f"analytic full rest-spin defect={np.linalg.norm(spin@x-rhs):.3e}",flush=True)
    M=moment_matrix(cols,2)
    N=sp.vstack((A,ET,sp.csr_matrix(spin),M),format="csr")
    for kind in ("conformal","shift"):
        mats=band_columns(cols,.3,kind)
        best=None
        for target in [np.trace(mats,axis1=1,axis2=2).real/2,np.trace(mats,axis1=1,axis2=2).imag/2]:
            if np.linalg.norm(target)<1e-12: continue
            pr=lsqr(N.T,target,atol=1e-13,btol=1e-13,iter_lim=20000)
            rem=target-N.T@pr[0]; frac=np.linalg.norm(rem)/np.linalg.norm(target)
            if best is None or frac>best[0]: best=(frac,rem,pr)
        if best is None: continue
        frac,rem,pr=best
        print(f"exact-clock null target {kind}: fraction={frac:.8e}, stop={pr[1]}, iterations={pr[2]}",flush=True)
        if frac<1e-7:
            print("  no accepted witness for this target; not a uniqueness proof",flush=True);continue
        nu=rem/np.linalg.norm(rem)
        errs=[np.linalg.norm(A@nu)/np.linalg.norm(b),np.linalg.norm(ET@nu),np.linalg.norm(spin@nu),np.linalg.norm(M@nu)]
        print(f"  defects Ward,clock,spin,jet={','.join(f'{v:.3e}' for v in errs)}",flush=True)
        if max(errs)>1e-7: print("  rejected numerical witness");continue
        base=block(mats,x);delta=block(mats,nu)
        print(f"  delta block={np.linalg.norm(delta):.9f}; baseline splits={split(base)}, plus null={split(base+delta)}",flush=True)
        verification(combine(cols,x+nu),.3)

def c15_ring(L,a,m,r,old=False):
    # C15x/c15r's relation length scaling, and C15p's earlier web-wide
    # Wilson-Laplacian length as a comparison only. The transverse momenta are zero.
    V=(a+np.roll(a,1))/2; t=1/np.sqrt(V*np.roll(V,-1))
    # Odd hop from C15, even lifting carries either local length (w=1) or old
    # web-wide unit length (w=1/a). Both preserve the massless constant state
    # under the volume normalization of the even part.
    w=1/a if old else np.ones(L)
    H=np.zeros((4*L,4*L),complex)
    for j in range(L):
        k=(j+1)%L
        H[4*j:4*j+4,4*j:4*j+4]=BETA*(m+.5*r*(w[j]+w[j-1])/V[j])
        hop=t[j]*(ALPHA[0]/(2j)-r*w[j]*BETA/2)
        H[4*j:4*j+4,4*k:4*k+4]=hop
        H[4*k:4*k+4,4*j:4*j+4]=hop.conj().T
    return H

def flat_redraw():
    L=64; x=np.arange(L); m=.3; r=.5; eps=2e-6
    for n in (1,2,4,8):
        q=4*np.pi*n/L; k=q/2; C=np.cos(k)
        # Lengths a_{x,x+1} have the same total circumference and produce
        # V_x=1-epsilon cos(qx); from d_x=sin(q(x+1/2))/(2sin(q/2)).
        shape=np.cos(q*(x+.5))/C
        aplus=1-eps*shape; aminus=1+eps*shape
        assert np.max(abs((aplus+np.roll(aplus,1))/2-(1-eps*np.cos(q*x))))<1e-13
        assert abs(np.sum(aplus)-L)<1e-11
        U,E=spinors(np.array([-k,0,0]),m); V,F=spinors(np.array([k,0,0]),m)
        plane=lambda u,kk:(np.exp(1j*kk*x)[:,None,None]*u[None,:,:]).reshape(4*L,2)/np.sqrt(L)
        W=np.c_[plane(U,-k),plane(V,k)]
        G=c15_ring(L,np.ones(L),m,r)
        assert np.max(abs(G@W-E*W))<1e-11
        # Analytic longitudinal pure relabeling projection.
        _,_,Q,*_=analytic(np.array([k,0,0]),np.array([-k,0,0]),m)
        cov=V.conj().T@Q[0,0]@U/2
        print(f"flat redraw q={q:.6f}: analytic degenerate block norm={np.linalg.norm(cov):.3e}",flush=True)
        assert np.linalg.norm(cov)<1e-12
        base_e=eigh(G,eigvals_only=True); idx=np.argsort(abs(base_e-E))[:4];idx.sort()
        for old in (False,True):
            Gp=c15_ring(L,aplus,m,r,old)
            Gm=c15_ring(L,aminus,m,r,old)
            deriv=(Gp-Gm)/(2*eps)
            p=W.conj().T@deriv@W
            ee=eigh(p,eigvals_only=True)
            gap=ee[-1]-ee[0]
            expected=r*(1-C) if not old else r*(1-C)**2/C
            ev=eigh(Gp,eigvals_only=True)
            direct=(ev[idx[-1]]-ev[idx[0]])/eps
            print(f"  {'old web-wide' if old else 'current local'}: split/strain={gap:.9f}, formula={expected:.9f}, direct={direct:.9f}",flush=True)
            assert abs(gap-expected)<1e-8 and abs(direct-expected)<2e-4
        H1=c15_ring(L,aplus,m,0.)
        H2=c15_ring(L,aminus,m,0.)
        U0,e0=spinors(np.array([-k,0,0]),m,0.);V0,f0=spinors(np.array([k,0,0]),m,0.)
        W0=np.c_[plane(U0,-k),plane(V0,k)]
        no=np.linalg.norm(W0.conj().T@(H1-H2)@W0/(2*eps))
        print(f"  no Wilson lifting control projected defect={no:.3e}",flush=True)
        assert no<1e-8

def main():
    for m in (.3,.03,0.): ward(m)
    ker=kernel(.3)
    verification(ker,.3)
    cols=basis(3)
    x,ET=membership(cols,ker)
    null_clock(cols,x,ET)
    flat_redraw()
    print("All accepted assertions passed. Analytic linear closure and fixed-geometry probes; not a full gravitating stock/record law.",flush=True)

if __name__=="__main__":main()
