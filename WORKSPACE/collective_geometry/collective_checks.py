"""Intrinsic triangle-geometry/transport desk tests, not a CO field simulation.
Requires numpy/scipy; previous analytic kernel used only for a path-composition control.
"""
from pathlib import Path
import sys,itertools
from collections import defaultdict
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/"relation_variation"),str(HERE.parent/"three_d_reciprocal")]
from relation_variation import kernel
from three_d_checks import BETA,SIGMA

def edge(a,b): return tuple(sorted((int(a),int(b))))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def mesh(n,jitter=0.,seed=42):
    h=1/n; rng=np.random.default_rng(seed)
    ij=np.array(list(itertools.product(range(n+1),repeat=2)),int)
    xy=ij*h; interior=np.all((ij>0)&(ij<n),axis=1)
    xy[interior]+=h*jitter*rng.uniform(-1,1,(interior.sum(),2))
    idx=lambda i,j:i*(n+1)+j
    F=[]; axis=set()
    for i in range(n):
        for j in range(n):
            a,b,c,d=idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j+1)
            F.extend([(a,b,c),(a,c,d)])
            axis.update([edge(a,b),edge(b,c),edge(c,d),edge(d,a)])
    F=np.array(F,int)
    assert all(cross(xy[b]-xy[a],xy[c]-xy[a])>0 for a,b,c in F)
    return xy,F,interior,axis
def lengths(F,p):
    return {edge(a,b):float(np.linalg.norm(p[a]-p[b])) for t in F for a,b in itertools.combinations(t,2)}

def triangle(t,L):
    a,b,c=map(int,t); u=L[edge(a,b)]; v=L[edge(a,c)]; w=L[edge(b,c)]
    s=(u*u+v*v-w*w)/(2*u); y2=v*v-s*s
    if y2<=0: raise ValueError("invalid intrinsic triangle")
    z=np.array([[0.,0.],[u,0.],[s,np.sqrt(y2)]])
    area=u*z[2,1]/2
    ang=np.array([np.arctan2(abs(cross(z[(i+1)%3]-z[i],z[(i+2)%3]-z[i])),
                            np.dot(z[(i+1)%3]-z[i],z[(i+2)%3]-z[i])) for i in range(3)])
    return z,area,ang

def assemble(F,L,N,h=1.):
    # Piecewise Euclidean triangle, affine nodal shape functions. Geometry
    # construction reads lengths only, not xy. Row-sum/lumped area mass.
    rr=[];cc=[];vv=[];ww=[]; M=np.zeros(N); angles=np.zeros(N); weights=defaultdict(float)
    for t in F:
        z,A,ang=triangle(t,L)
        mat=np.c_[np.ones(3),z]
        # columns of inverse give coefficients of nodal basis functions
        G=np.linalg.inv(mat)[1:,:]
        K=A*G.T@G
        for i in range(3):
            M[t[i]]+=A/3;angles[t[i]]+=ang[i]
            for j in range(3):
                rr.append(t[i]);cc.append(t[j]);vv.append(K[i,j]);ww.append(K[i,j]*np.sqrt(2*A)/h)
            weights[edge(t[(i+1)%3],t[(i+2)%3])]+=.5/np.tan(ang[i])
    K=sp.csr_matrix((vv,(rr,cc)),shape=(N,N))
    W=sp.csr_matrix((ww,(rr,cc)),shape=(N,N))
    return K,W,M,2*np.pi-angles,weights

def neglength(weights): return sum(v < -1e-11 for v in weights.values())
def edge_lap(axis,L,N,h):
    rr=[];cc=[];vv=[]
    for a,b in axis:
        w=h/L[edge(a,b)]
        rr.extend([a,b,a,b]);cc.extend([a,b,b,a]);vv.extend([w,w,-w,-w])
    return sp.csr_matrix((vv,(rr,cc)),shape=(N,N))
def affine_res(K,xy,inside,h):
    r=(K@xy)[inside]/h
    return np.sqrt(np.mean(np.sum(r*r,axis=1)))
def spectrum(K,M,inside):
    idx=np.flatnonzero(inside)
    S=sp.diags(1/np.sqrt(M[idx]))
    A=S@K[idx][:,idx]@S
    return np.sort(eigsh(A,k=8,sigma=0.,which="LM",tol=1e-11,ncv=min(A.shape[0],32),v0=np.random.default_rng(73).normal(size=A.shape[0]),return_eigenvectors=False))[:4]

def flat():
    for n in (8,16,32):
        for jitter in (0.,.24):
            p,F,ins,axis=mesh(n,jitter)
            L=lengths(F,p);K,W,M,deficit,w=assemble(F,L,len(p),1/n)
            Q=edge_lap(axis,L,len(p),1/n)
            z=[affine_res(T,p,ins,1/n) for T in (K,W,Q)]
            eig=spectrum(K,M,ins)
            print(f"flat n={n}, jitter={jitter}: area={M.sum():.12f}, max deficit={max(abs(deficit[ins])):.3e}, negative cotan edges={neglength(w)}, affine RMS cotan,local-length,edge-only={','.join(f'{v:.6e}' for v in z)}, first eigenvalues={np.round(eig,6)}",flush=True)
            assert max(abs(deficit[ins]))<1e-10 and z[0]<1e-10 and abs(M.sum()-1)<1e-12
            assert np.linalg.norm(K@np.ones(len(p)))<1e-10
            for e,v in w.items(): assert abs(K[e[0],e[1]]+v)<1e-10
            if jitter:
                assert z[1]>.001 and z[2]>.001
    # Fixed flat square boundary, same continuum Dirichlet ground eigenvalue
    # 2 pi^2; finite mesh spectra differ. This is a scalar lifting comparator.

def curved():
    for n in (8,16,32):
        xy,F,ins,axis=mesh(n,0.)
        x,y=xy.T-.5; k=.8
        p=np.c_[x,y,k*(x*x+y*y)/2]
        L=lengths(F,p); _,_,M,df,_=assemble(F,L,len(p),1/n)
        mid=(n+1)*(n//2)+n//2
        # Gaussian curvature of graph z=k(x^2+y^2)/2 is k^2/(1+k^2 r^2)^2.
        exact=k*k
        print(f"curved paraboloid n={n}: center angle deficit={df[mid]:.9e}, barycentric-area density={df[mid]/M[mid]:.9f}, continuum center={exact:.9f}",flush=True)
        assert df[mid]>0 and abs(df[mid]/M[mid]-exact)<.03
    # Same axis lengths, one changed diagonal: define intrinsic metric with
    # no ambient embedding. All other lengths kept.
    n=8;p,F,ins,axis=mesh(n,0.)
    L=lengths(F,p);a=4*(n+1)+4;b=5*(n+1)+5
    L0=L.copy();L[edge(a,b)]=1.7/n
    assert all(L[e]==L0[e] for e in axis)
    _,_,_,df,_=assemble(F,L,len(p),1/n)
    changed=np.flatnonzero(ins&(np.abs(df)>1e-9))
    print(f"one diagonal changed (all axis lengths identical): interior deficits={np.round(df[changed],9)}, sum={df[ins].sum():.3e}",flush=True)
    assert len(changed)==4 and abs(df[ins].sum())<1e-10
    return p,F,L,a,L0

def incident(F):
    EF=defaultdict(list)
    for i,t in enumerate(F):
        for a,b in itertools.combinations(t,2): EF[edge(a,b)].append(i)
    return EF

def flip_intrinsic(F,L):
    # A local intrinsic Delaunay flip, using only the two triangles' lengths;
    # it changes the triangulation, not their glued piecewise Euclidean metric.
    F=F.copy(); L=L.copy(); flips=0
    while flips<10000:
        EF=incident(F); candidate=None
        for (a,b),faces in EF.items():
            if len(faces)!=2: continue
            f,g=faces
            c=next(v for v in F[f] if v not in (a,b)); d=next(v for v in F[g] if v not in (a,b))
            if edge(c,d) in EF: continue
            _,_,ang1=triangle(F[f],L);_,_,ang2=triangle(F[g],L)
            ai=np.nonzero(F[f]==c)[0][0];aj=np.nonzero(F[g]==d)[0][0]
            if ang1[ai]+ang2[aj]<=np.pi+1e-11: continue
            # Choose a,b so (a,b,c) has same orientation as first face.
            if F[f][(np.nonzero(F[f]==a)[0][0]+1)%3]!=b:a,b=b,a
            u=L[edge(a,b)]
            def local(z,sign):
                va=L[edge(a,z)];vb=L[edge(b,z)]
                x=(va*va+u*u-vb*vb)/(2*u)
                return np.array([x,sign*np.sqrt(max(0,va*va-x*x))])
            C,D=local(c,1),local(d,-1)
            t=C[1]/(C[1]-D[1]);x=(1-t)*C[0]+t*D[0]
            if not (1e-12<x<u-1e-12): continue
            candidate=(a,b,c,d,f,g,np.linalg.norm(C-D));break
        if candidate is None:break
        a,b,c,d,f,g,dist=candidate
        F[f]=[c,a,d];F[g]=[c,d,b]
        del L[edge(a,b)];L[edge(c,d)]=float(dist);flips+=1
    return F,L,flips

def triangulation():
    n=10;p,F,ins,axis=mesh(n,.24,seed=72);L=lengths(F,p)
    K,W,M,df,w=assemble(F,L,len(p),1/n)
    F2,L2,flips=flip_intrinsic(F,L)
    K2,W2,M2,df2,w2=assemble(F2,L2,len(p),1/n)
    err=max(abs(v-np.linalg.norm(p[a]-p[b])) for (a,b),v in L2.items())
    degree=np.zeros(len(p),int)
    for a,b in L2:degree[a]+=1;degree[b]+=1
    print(f"intrinsic Delaunay flip: flips={flips}, negative edges {neglength(w)} -> {neglength(w2)}, length comparator={err:.3e}, area change={M2.sum()-M.sum():.3e}, max flat deficit={max(abs(df2[ins])):.3e}, affine={affine_res(K2,p,ins,1/n):.3e}, max degree={degree.max()}",flush=True)
    assert flips>0 and neglength(w2)==0 and err<1e-10 and max(abs(df2[ins]))<1e-10
    # Same vertex set and piecewise-flat metric, different triangle choices.
    e1=spectrum(K,M,ins); e2=spectrum(K2,M2,ins)
    print(f"  same geometry after flips: eigenvalues before={np.round(e1,6)}, after={np.round(e2,6)}, max difference={max(abs(e1-e2)):.6f}, vertex-degree ledger sum before/after={2*len(L)}/{2*len(L2)}")
    assert len(L)==len(L2) and max(abs(e1-e2))>1e-5
    # Conditional P1 interpretation only: set conductance proportional to
    # this geometric weight, rather than identifying it with actual feed.
    stocks=np.random.default_rng(901).uniform(4,6,len(p)); logs=np.log(stocks)
    for label,weights in [("before",w),("after",w2)]:
        net=np.zeros(len(p)); downhill=0.; uphill=0.
        for (i,j),ww in weights.items():
            J=ww*(logs[i]-logs[j])
            net[i]-=J;net[j]+=J
            if J*(logs[i]-logs[j]) < -1e-14: uphill+=1
            downhill-=ww*(logs[i]-logs[j])**2
        print(f"  conditional log-flow {label}: uphill edges={int(uphill)}, total stock derivative={net.sum():.3e}, entropy-like derivative={logs@net:.9f}, identity residual={abs(logs@net-downhill):.3e}")
        assert abs(net.sum())<1e-12 and abs(logs@net-downhill)<1e-12
        if label=="after":assert uphill==0 and logs@net<=0
    olddegree=np.zeros(len(p),int)
    for a,b in L:olddegree[a]+=1;olddegree[b]+=1
    print(f"  if all mesh edges are fed physical relations: axis edges lost={len(axis-set(L2))}, nodes needing more half-quantum edge shares={np.count_nonzero(degree>olddegree)}, max shared feed={degree.max()/2:.1f} q, global feed={degree.sum()/2:.1f} q unchanged")
    # Intrinsically curved, nonembedded example: changing one diagonal made
    # curvature; a Delaunay flip with length computed by unfolding must NOT
    # change that curvature. Use the same diagonal perturbation as curved().
    n=8;p,F,ins,axis=mesh(n,0.);L=lengths(F,p)
    a=4*(n+1)+4;b=5*(n+1)+5;L[edge(a,b)]=1.7/n
    K,W,M,df,w=assemble(F,L,len(p),1/n)
    F2,L2,flips=flip_intrinsic(F,L)
    K2,W2,M2,df2,w2=assemble(F2,L2,len(p),1/n)
    print(f"  curved geometry flips={flips}, negative edges {neglength(w)} -> {neglength(w2)}, max change in interior deficit={max(abs(df2[ins]-df[ins])):.3e}, area change={M2.sum()-M.sum():.3e}")
    assert flips>0 and neglength(w2)==0 and max(abs(df2[ins]-df[ins]))<1e-10 and abs(M2.sum()-M.sum())<1e-11

def cycle(F,v):
    sectors={}
    for i,t in enumerate(F):
        if v in t:
            loc=np.nonzero(t==v)[0][0]
            sectors[t[(loc+1)%3]]=(i,t[(loc+2)%3])
    s=next(iter(sectors));order=[];shared=[]; start=s
    for _ in range(len(sectors)):
        f,end=sectors[s];order.append(f);shared.append(end);s=end
    assert s==start and len(set(order))==len(sectors)
    return order,shared

def connection(F,L,v):
    order,shared=cycle(F,v)
    geom=[triangle(F[i],L) for i in order]
    coords=[dict(zip(F[i],g[0])) for i,g in zip(order,geom)]
    angles=[];dist=[]
    for i,w in enumerate(shared):
        j=(i+1)%len(order)
        e0=coords[i][w]-coords[i][v];e1=coords[j][w]-coords[j][v]
        phi=np.angle((e1[0]+1j*e1[1])/(e0[0]+1j*e0[1]))
        angles.append(phi)
        for k in (i,j):
            midpoint=(coords[k][v]+coords[k][w])/2
            centroid=geom[k][0].mean(axis=0)
            if k==i: length=np.linalg.norm(centroid-midpoint)
            else: length+=np.linalg.norm(centroid-midpoint)
        dist.append(length)
    deficit=2*np.pi-sum(g[2][np.nonzero(F[f]==v)[0][0]] for f,g in zip(order,geom))
    angles=np.array(angles);dist=np.array(dist)
    assert abs(np.exp(1j*angles.sum())-np.exp(1j*deficit))<1e-11
    # Lift the contractible loop continuously from zero curvature. SO(2)
    # transport alone fixes only angles modulo 2pi. This is a chosen local
    # sign convention, not derivation of global spin structure from lengths.
    angles[-1]+=deficit-angles.sum()
    return order,angles,dist,deficit

def Rspin(a): return np.cos(a/2)*np.eye(4)-1j*np.sin(a/2)*SIGMA[2]
def path_product(U):
    T=np.eye(4,dtype=complex)
    for u in U: T=u@T
    return T

def routes(F,L,v,label):
    order,theta,dists,deficit=connection(F,L,v);N=len(theta)
    U=[Rspin(a) for a in theta]
    prod=path_product(U)
    assert np.max(abs(prod-Rspin(deficit)))<1e-11
    # Choose distinct destinations with two nontrivial routes (two vs four
    # face hand-ons for this six-triangle loop); both have the same endpoints.
    j=2
    U1=path_product(U[:j]);U2=path_product([a.conj().T for a in U[j:][::-1]])
    # relative spin holonomy is gauge invariant by conjugacy.
    rel=U2.conj().T@U1
    assert np.max(abs(rel-Rspin(deficit)))<1e-11
    l1=sum(dists[:j]);l2=sum(dists[j:])
    weighted=l2/(l1+l2)
    T1=(U1+U2)/2; T2=weighted*U1+(1-weighted)*U2
    s1=np.linalg.svd(T1,compute_uv=False);s2=np.linalg.svd(T2,compute_uv=False)
    # Arbitrary local spin frame redefinitions; endpoints transform covariantly.
    rng=np.random.default_rng(830);G=[Rspin(a) for a in rng.uniform(-np.pi,np.pi,N)]
    UG=[G[(i+1)%N]@U[i]@G[i].conj().T for i in range(N)]
    a=path_product(UG[:j]);b=path_product([u.conj().T for u in UG[j:][::-1]])
    gauge=np.max(abs((a+b)/2-G[j]@T1@G[0].conj().T))
    # Gauge-invariant transfer singular value analytic expression.
    expected=lambda w:np.sqrt(1-4*w*(1-w)*np.sin(deficit/4)**2)
    assert max(np.max(abs(s1-expected(.5))),np.max(abs(s2-expected(weighted))),gauge)<1e-11
    # Use beta term from actual analytic shear kernel (not a complete
    # covariantization): arbitrary transport extension on dual route graph.
    # Hermitian two-end Hamiltonian with β commuting with spin rotations.
    gam=.1125
    split1=2*gam*s1[0];split2=2*gam*s2[0]
    H=lambda T:np.block([[np.zeros((4,4)),gam*BETA@T],[gam*(BETA@T).conj().T,np.zeros((4,4))]])
    ee=[np.linalg.eigvalsh(H(T)) for T in (T1,T2)]
    assert abs(ee[0][-1]-ee[0][0]-split1)<1e-12 and abs(ee[1][-1]-ee[1][0]-split2)<1e-12
    print(f"routes {label}: deficit={deficit:.9f}, spin trace/4={np.trace(rel).real/4:.9f}, route lengths={l1:.7f},{l2:.7f}, equal/inverse-length singulars={s1[0]:.9f},{s2[0]:.9f}, illustrative beta-hop splits={split1:.9f},{split2:.9f}, gauge={gauge:.3e}",flush=True)
    return deficit,s1[0],s2[0]

def main():
    flat()
    p,F,L,v,L0=curved()
    triangulation()
    # Confirm the flat reciprocal tensor really has a face-diagonal
    # extended bilinear coefficient of this size for m=.3,r=.5.
    ker=kernel(.3)
    val=ker[("P",0,1),(0,0,0),(1,1,0),12]
    print(f"analytic shear kernel P_xy, diagonal (0,0,0)->(1,1,0), beta coefficient={val.real:.9f}",flush=True)
    assert abs(val+.1125)<1e-12
    df,s1,s2=routes(F,L0,v,"flat")
    assert abs(df)<1e-10 and max(abs(s1-1),abs(s2-1))<1e-10
    df,s1,s2=routes(F,L,v,"curved diagonal")
    assert abs(df)>1e-2 and abs(s1-s2)>1e-7
    print("All assertions passed. Intrinsic 2D piecewise-flat scalar/parallel-transport comparators; no full CO curved matter dynamics.",flush=True)

if __name__=="__main__":main()
