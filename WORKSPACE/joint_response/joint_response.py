"""Elementary edge / square composed currents, joint stress, curved checks.
Run OPENBLAS_NUM_THREADS=1 python WORKSPACE/joint_response/joint_response.py.
All curved transports are trials on supplied fixed connection, no new CO rule.
"""
from pathlib import Path
import sys,itertools as it
from collections import defaultdict
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/n) for n in ("three_d_reciprocal","relation_variation","tetrahedral_geometry","composed_relations")]
from three_d_checks import B,SIGMA
from relation_variation import kernel
from composition_checks import Connection,generator,hinge,idx,sl,V,N
I4=np.eye(4,dtype=complex); dim=4*N**3
unit=np.eye(3,dtype=int)
def add(x,d):return tuple((np.array(x)+d)%N)
def rawadd(x,d):return tuple(np.array(x)+d)
def norm(a):return sp.linalg.norm(a) if sp.issparse(a) else np.linalg.norm(a)
def zmat():return sp.csr_matrix((dim,dim),dtype=complex)
def hconj(A):return A.conj().T
def anti(A,B):return (A@B+B@A)/2
def comm(A,B):return A@B-B@A
def herm(A):return (A+hconj(A))/2
def blockmat(blocks):
    rows=[];cols=[];vals=[]
    for (a,b),C in blocks.items():
        ia=4*idx(a);ib=4*idx(b)
        for p,q in it.product(range(4),repeat=2):
            v=C[p,q]
            if abs(v)>1e-15:rows.append(ia+p);cols.append(ib+q);vals.append(v)
    return sp.csr_matrix((vals,(rows,cols)),shape=(dim,dim))
def project(x):
    return blockmat({(x,x):I4})
def hs(H,a,b):return H[sl(a),sl(b)]
def ab(H,a,j,s):
    b=add(a,s*unit[j])
    return 1j*s*hs(H,a,b)
def jlink(H,x,i):
    y=add(x,unit[i]);T=hs(H,x,y)
    return blockmat({(x,y):1j*T,(y,x):-1j*T.conj().T})
def route(H,a,ops):
    # ('A', axis, sign) uses the oriented elementary current block,
    # ('H', displacement) uses actual onsite or oriented hop block.
    p=a;M=I4.copy()
    for op in ops:
        if op[0]=="A":
            _,i,s=op;M=M@ab(H,p,i,s);p=add(p,s*unit[i])
        else:
            _,d=op;y=add(p,d);M=M@hs(H,p,y);p=y
    return p,M
def face(H,x,i,j):
    # Flat centered symbol is i[A_j,A_i]. Actual two-edge products
    # follow both orders on each of the four oriented face diagonals.
    blocks=defaultdict(lambda:np.zeros((4,4),complex))
    for si,sj in it.product((-1,1),repeat=2):
        a=add(x,((1-si)//2)*unit[i]+((1-sj)//2)*unit[j])
        b,M=route(H,a,[("A",j,sj),("A",i,si)])
        b2,Q=route(H,a,[("A",i,si),("A",j,sj)])
        assert b==b2
        blocks[a,b]+=1j*(M-Q)
    F=blockmat(blocks)
    assert norm(F-hconj(F))<1e-12
    return F

def efcurr(H):
    """Exact local energy balance for a static Hermitian provided H.
    J_* is canonical energy current minus 1/8 discrete face curl."""
    S=sp.csr_matrix(H)
    E={x:anti(S,project(x)) for x in V}
    j={(x,i):jlink(H,x,i) for x in V for i in range(3)}
    F={(x,i,k):face(H,x,i,k) for x in V for i,k in it.combinations(range(3),2)}
    def f(x,i,k):
        return F[x,i,k] if i<k else -F[x,k,i]
    K={(x,i):sum((f(x,i,k)-f(add(x,-unit[k]),i,k)
                  for k in range(3) if k!=i),zmat())
       for x in V for i in range(3)}
    canonical={(x,i):anti(S,j[x,i]) for x in V for i in range(3)}
    J={p:canonical[p]-K[p]/8 for p in canonical}
    return E,j,F,K,canonical,J

def div(J,x):
    return sum((J[x,i]-J[add(x,-unit[i]),i] for i in range(3)),zmat())

def general_graph():
    # Exact algebra holds without any regular spatial cell graph. Random
    # irregular supplied graph; no geometric or physical transfer law inferred.
    rng=np.random.default_rng(777);n=5
    ed=[(0,1),(0,2),(0,3),(2,3),(3,4)]
    H=np.zeros((4*n,4*n),complex)
    def s(i):return slice(4*i,4*i+4)
    for a in range(n):
        v=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        H[s(a),s(a)]=(v+v.conj().T)/2
    for a,b in ed:
        v=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        H[s(a),s(b)]=v;H[s(b),s(a)]=v.conj().T
    E=[];curr={}
    for a in range(n):
        p=np.zeros_like(H);p[s(a),s(a)]=I4
        E.append(anti(H,p))
    for a,b in ed:
        j=np.zeros_like(H);j[s(a),s(b)]=1j*H[s(a),s(b)];j[s(b),s(a)]=j[s(a),s(b)].conj().T
        curr[a,b]=anti(H,j);curr[b,a]=-curr[a,b]
    err=max(norm(1j*comm(H,E[a])+sum((v for (i,j),v in curr.items() if i==a),np.zeros_like(H))) for a in range(n))
    print(f"irregular graph (5 vertices, 5 bonds): exact elementary-edge energy continuity defect={err:.3e}; sum energy defect={norm(sum(E)-H):.3e}")
    assert err<1e-11 and norm(sum(E)-H)<1e-12

HOPS=[(0,0,0)]+[tuple(s*unit[j]) for j in range(3) for s in (-1,1)]
def trans(g,a,d):
    if not any(d):return I4
    j=int(np.argmax(np.abs(d)));return g.transport(a,j,int(d[j]))
def joint_stress(H,g,x,i,j,method):
    """Lift every actual flat P_ij polynomial term through local products.
    A: retain all Hbar Ai Aj + Ai Hbar Aj and i/j-swapped products.
    B: contract Hbar and Ai in transported frame to scalar before Aj.
    Both symmetrize the final operator. Same flat tensor by Clifford algebra.
    Neither is a proposed nonlinear geometric generator."""
    blocks=defaultdict(lambda:np.zeros((4,4),complex))
    c2=unit[i]+unit[j] if i!=j else np.zeros(3,int)
    for si,sj in it.product((-1,1),repeat=2):
        offs=(c2-si*unit[i]-sj*unit[j])//2
        a0=add(x,offs)
        for d in HOPS:
            d=np.array(d)
            for side in (0,1): # H_o coefficient shifts row backwards; H_i shifts column forwards
                a=add(a0,-d) if side==0 else a0
                for u,su,v,sv in [(i,si,j,sj),(j,sj,i,si)]:
                    if method=="A":
                        for op in [
                            [("H",d),("A",u,su),("A",v,sv)],
                            [("A",u,su),("H",d),("A",v,sv)]
                        ]:
                            b,M=route(H,a,op);blocks[a,b]+=M/8
                    else:
                        # First H then A, trace of product times reverse
                        # path transport; scalar times forward transport.
                        p=add(a,d);q=add(p,su*unit[u]);b=add(q,sv*unit[v])
                        U=trans(g,a,d)@trans(g,p,su*unit[u])
                        M=hs(H,a,p)@ab(H,p,u,su)
                        c=np.trace(M@U.conj().T)/4
                        blocks[a,b]+=c*U@ab(H,q,v,sv)/4
    return herm(blockmat(blocks))

def reference(kern,o,x):
    blocks=defaultdict(lambda:np.zeros((4,4),complex))
    for (oo,a,b,k),c in kern.items():
        if oo==o:blocks[add(x,a),add(x,b)]+=c*B[k]
    return blockmat(blocks)

def stress_all(H,g,method):
    return {(x,i,j):joint_stress(H,g,x,i,j,method) for x in V for i in range(3) for j in range(i,3)}

def stressdiv(P,x,i):
    # P_ii anchored at vertex; off-diagonal anchored on square.
    D=P[add(x,unit[i]),i,i]-P[x,i,i]
    for j in range(3):
        if j==i:continue
        u,v=sorted([i,j])
        D+=P[x,u,v]-P[add(x,-unit[j]),u,v]
    return D

def all_checks(H,E,j,F,K,can,J,PA,PB):
    S=sp.csr_matrix(H)
    nerr=max(norm(1j*comm(S,project(x))+div(j,x)) for x in V)
    curlerr=max(norm(div(K,x)) for x in V)
    canerr=max(norm(1j*comm(S,E[x])+div(can,x)) for x in V)
    energyerr=max(norm(1j*comm(S,E[x])+div(J,x)) for x in V)
    momentum=[];totals=[];forceerr=0.
    for P in (PA,PB):
        errs=[]
        for i in range(3):
            R=[1j*comm(S,J[x,i])+stressdiv(P,x,i) for x in V]
            errs.append(max(norm(a) for a in R))
            tot=sum(R,zmat())
            Atot=sum((j[x,i] for x in V),zmat())
            Jtot=sum((J[x,i] for x in V),zmat())
            force=1j*comm(S@S,Atot)/2
            forceerr=max(forceerr,norm(tot-force),norm(Jtot-anti(S,Atot)))
            if P is PA:totals.append(norm(tot))
            else:assert abs(totals[i]-norm(tot))<1e-10
        momentum.append(max(errs))
    assert max(nerr,curlerr,canerr,energyerr,forceerr)<1e-10
    return nerr,curlerr,canerr,energyerr,momentum,totals,forceerr

def routed_energy(H,D,order):
    """Operator accounting only: route a joint H_ab current along existing
    elementary graph edges. Any routing works for continuity, so this does
    not supply physical weights, receipts, or stock passage."""
    S=sp.csr_matrix(H);Sdot=sp.csr_matrix(D)
    out={(x,i):zmat() for x in V for i in range(3)}
    E={x:anti(S,project(x)) for x in V}
    W={x:anti(Sdot,project(x)) for x in V}
    for a,b in it.combinations(V,2):
        T=hs(H,a,b)
        if norm(T)<1e-14:continue
        j=blockmat({(a,b):1j*T,(b,a):-1j*T.conj().T})
        flux=anti(S,j)
        disp=(np.array(b)-np.array(a)+N//2)%N-N//2
        cur=a
        for i in order:
            sg=int(np.sign(disp[i]))
            for n in range(abs(disp[i])):
                nxt=add(cur,sg*unit[i])
                key=(cur,i) if sg>0 else (nxt,i)
                out[key]=out[key]+sg*flux;cur=nxt
        assert cur==b
    err=max(norm(1j*comm(S,E[x])+div(out,x)) for x in V)
    assert err<1e-10 and norm(sum(W.values(),zmat())-Sdot)<1e-12
    return E,W,out,err

def work_test(H,PA,PB,x):
    pa=PA[x,0,1].toarray();pb=PB[x,0,1].toarray()
    eps=.2;rng=np.random.default_rng(41)
    psi=rng.normal(size=dim)+1j*rng.normal(size=dim);psi/=norm(psi)
    for label,D in [("A",pa),("B",pb)]:
        HH=H+eps*D
        E,W,R,err=routed_energy(HH,D,(0,1,2))
        _,_,R2,err2=routed_energy(HH,D,(2,1,0))
        dr={p:R[p]-R2[p] for p in R}
        curl=max(norm(div(dr,v)) for v in V)
        routeerr=max(norm(a) for a in dr.values())
        # H(t)=HH+t D for a prescribed changing shear, first local
        # energy derivative including explicit work. Midpoint propagation
        # to ±dt independently checks the differential identity.
        dt=1e-5
        pp=expm_multiply(-1j*dt*sp.csr_matrix(HH+dt*D/2),psi)
        pm=expm_multiply(1j*dt*sp.csr_matrix(HH-dt*D/2),psi)
        def val(v,A):return np.vdot(v,A@v).real
        energyerr=0.
        for v in V:
            Ep=E[v]+dt*W[v];Em=E[v]-dt*W[v]
            num=(val(pp,Ep)-val(pm,Em))/(2*dt)
            exact=val(psi,W[v]-div(R,v))
            energyerr=max(energyerr,abs(num-exact))
        print(f"  changing shear {label}: exact routed energy balance={max(err,err2):.3e}, route-choice difference={routeerr:.9e}, divergence of route difference={curl:.3e}, independent local work derivative={energyerr:.3e}")
        assert curl<1e-10 and routeerr>1e-5 and energyerr<1e-8
    obs=max(abs(np.linalg.eigvalsh(pa-pb)))
    print(f"  same shear coordinate, different reciprocal work operators: max unit-state work-rate difference={obs:.9e} per unit shear rate")
    assert obs>1e-4

def random_g(seed):
    rng=np.random.default_rng(seed);G=[]
    for x in V:
        v=rng.normal(size=3);t=norm(v);u=v/t
        G.append(np.cos(t/2)*I4-1j*np.sin(t/2)*sum(u[i]*SIGMA[i] for i in range(3)))
    return G

def main():
    general_graph()
    m=.3;r=.5;kern=kernel(m,r);x=(0,0,0)
    for factor in (1.,.999,.97,1.03):
        om,U=hinge(factor);g=Connection(U,r);H=generator(m,r,g)
        E,j,F,K,can,J=efcurr(H);PA=stress_all(H,g,"A");PB=stress_all(H,g,"B")
        if factor==1.:
            e=norm(E[x]-reference(kern,("E",),x))
            cur=max(norm(J[x,i]-reference(kern,("J",i),x)) for i in range(3))
            pa=max(norm(PA[x,i,j]-reference(kern,("P",i,j),x)) for i in range(3) for j in range(i,3))
            pb=max(norm(PB[x,i,j]-reference(kern,("P",i,j),x)) for i in range(3) for j in range(i,3))
            can_def=max(norm(can[x,i]-J[x,i]) for i in range(3))
            print(f"actual flat G4 all tensor components: E,J*,P_A,P_B defects={e:.3e},{cur:.3e},{pa:.3e},{pb:.3e}; canonical energy-current improvement norm={can_def:.9f}")
            assert max(e,cur,pa,pb)<1e-11 and can_def>1e-3
        nerr,curlerr,ce,energy,pm,totals,forceerr=all_checks(H,E,j,F,K,can,J,PA,PB)
        pdef=norm(PA[x,0,1]-PB[x,0,1]);maxp=max(norm(PA[key]-PB[key]) for key in PA)
        eps=.2;Ha=H+eps*PA[x,0,1].toarray();Hb=H+eps*PB[x,0,1].toarray()
        spec=max(abs(np.linalg.eigvalsh(Ha)-np.linalg.eigvalsh(Hb)))
        print(f"hinge factor={factor:.3f}, deficit={om:+.9f}: local norm, curl div, canonical energy, improved energy defects={nerr:.3e},{curlerr:.3e},{ce:.3e},{energy:.3e}")
        print(f"  stress A/B local ordinary momentum residual maxima={pm[0]:.9e},{pm[1]:.9e}, integrated required exchange norms={np.array(totals)}, exact commutator check={forceerr:.3e}")
        print(f"  joint lifts difference at xy carrier={pdef:.9e}, max all carriers={maxp:.9e}, illustrative shear spectrum difference={spec:.9e}")
        if factor==1.:
            assert max(pm+totals)<1e-10 and maxp<1e-10
        else:
            assert max(totals)>1e-5 and maxp>1e-5 and spec>1e-9
        if factor==.97:
            work_test(H,PA,PB,x)
            # Arbitrary independent changes of site spin frames. Both local
            # composed operators and the required exchange transform by conjugation.
            G=random_g(2026);big=sp.block_diag(G,format="csr")
            gg=Connection(U,r,G);HH=generator(m,r,gg)
            EE,jj,FF,KK,cc,JJ=efcurr(HH)
            pairs=[(EE[x],E[x]),(JJ[x,0],J[x,0]),(FF[x,0,2],F[x,0,2]),
                   (joint_stress(HH,gg,x,0,1,"A"),PA[x,0,1]),
                   (joint_stress(HH,gg,x,0,1,"B"),PB[x,0,1])]
            errs=[norm(a-big@b@hconj(big)) for a,b in pairs]
            print(f"  independent local spin-frame change E,J,F,P_A,P_B covariance defects={[float(e) for e in errs]}")
            assert max(errs)<1e-10
            # Pure gauge rotation of the *flat* background: ordinary global
            # momentum defect must still vanish despite nontrivial link matrices.
            flatrot=Connection(I4,r,G);Hflat=generator(m,r,flatrot)
            S=sp.csr_matrix(Hflat)
            _,j0,_,_,_,_=efcurr(Hflat)
            gauge=max(norm(1j*comm(S@S,sum((j0[x,i] for x in V),zmat()))/2) for i in range(3))
            print(f"  pure flat local-frame rotation global exchange defect={gauge:.3e}")
            assert gauge<1e-10
if __name__=="__main__":
    main()
    print("All assertions passed. Exact graph energy current / face circulation; two conditional joint shear constructions and required curved momentum exchange. No new CO rule.")
