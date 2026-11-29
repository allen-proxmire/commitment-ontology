"""How much kinship of the filled sea does a flat cut sever, per hop-sized patch?  (desk)
Matter's step in three dimensions, H = sum_i alpha_i sin k_i + beta r sum_i (1 - cos k_i), four components, massless, r = 0.5,
negative-energy states filled (C6). Cut: the plane x = 0. For each (ky, kz) the problem is a chain along x; the entropy of
the half x > 0 is S = -Tr[C ln C + (1-C) ln(1-C)], C the filled states' correlation matrix kept to that half.
Per patch: s = mean over (ky, kz) of S(ky, kz)."""
import numpy as np, sys
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
al=[np.kron(sx,s) for s in (sx,sy,sz)]; be=np.kron(sz,s0)
def S_chain(ky,kz,L,r,m=0.0):
    kx=2*np.pi*np.arange(L)/L; nb=L//2
    P=np.zeros((L,4,4),complex)
    for i,k in enumerate(kx):
        H=al[0]*np.sin(k)+al[1]*np.sin(ky)+al[2]*np.sin(kz)+be*(m+r*(3-np.cos(k)-np.cos(ky)-np.cos(kz)))
        w,v=np.linalg.eigh(H); vn=v[:,w<0]; P[i]=vn@vn.conj().T
    Cx=np.fft.ifft(P,axis=0)                                  # C(d), d = x - x'
    idx=(np.arange(nb)[:,None]-np.arange(nb)[None,:])%L
    C=Cx[idx].transpose(0,2,1,3).reshape(4*nb,4*nb)
    e=np.clip(np.linalg.eigvalsh((C+C.conj().T)/2),1e-14,1-1e-14)
    return -np.sum(e*np.log(e)+(1-e)*np.log(1-e))/2           # two cuts on the ring
def per_patch(n,L,r,m=0.0):
    ks=(np.arange(n)+0.5)*np.pi/n; tot=0.0                    # midpoints on (0, pi); the rest by symmetry
    for i in range(n):
        for j in range(i,n):
            tot+=(1 if i==j else 2)*S_chain(ks[i],ks[j],L,r,m)
    return tot/n**2
if __name__=='__main__':
    for n,L in ((8,64),(12,64),(12,128),(16,128)):
        print("r = 0.5, grid %2d x %2d over a quarter of the zone, ring %3d: s = %.4f per patch"%(n,n,L,per_patch(n,L,0.5)),flush=True)
    for r in (0.25,1.0): print("r = %.2f, grid 12, ring 64: s = %.4f"%(r,per_patch(12,64,r)),flush=True)
    print("r = 0.5 with mass 0.1 per hop, grid 12, ring 64: s = %.4f"%per_patch(12,64,0.5,0.1))

# ---- cuts tilted against the lattice ----
def S_tilt(kmap,q1,q2,L,r):
    q3=2*np.pi*np.arange(L)/L; nb=L//2; P=np.zeros((L,4,4),complex)
    for i,q in enumerate(q3):
        kx,ky,kz=kmap(q1,q2,q)
        H=al[0]*np.sin(kx)+al[1]*np.sin(ky)+al[2]*np.sin(kz)+be*r*(3-np.cos(kx)-np.cos(ky)-np.cos(kz))
        w,v=np.linalg.eigh(H); vn=v[:,w<0]; P[i]=vn@vn.conj().T
    Cx=np.fft.ifft(P,axis=0); idx=(np.arange(nb)[:,None]-np.arange(nb)[None,:])%L
    C=Cx[idx].transpose(0,2,1,3).reshape(4*nb,4*nb)
    e=np.clip(np.linalg.eigvalsh((C+C.conj().T)/2),1e-14,1-1e-14)
    return -np.sum(e*np.log(e)+(1-e)*np.log(1-e))/2
# lattice bases (a1, a2 in the plane, a3 across; unit cell volume 1); q_i = k . a_i
cuts={'(100)':(lambda q1,q2,q:(q,q1,q2),1.0),                    # plane x = const
      '(110)':(lambda q1,q2,q:(q,q-q1,q2),np.sqrt(2)),            # plane x + y = const; a1=(1,-1,0), a2=(0,0,1), a3=(1,0,0)
      '(111)':(lambda q1,q2,q:(q,q-q1,q-q1-q2),np.sqrt(3))}       # plane x + y + z = const; a1=(1,-1,0), a2=(0,1,-1), a3=(1,0,0)
def per_area(name,n,L,r=0.5):
    kmap,area=cuts[name]; qs=-np.pi+(np.arange(n)+0.37)*2*np.pi/n  # offset grid over the whole zone
    return np.mean([[S_tilt(kmap,a,b,L,r) for b in qs] for a in qs])/area
if __name__=='__main__':
    print("\ncuts tilted against the lattice, r = 0.5, per unit area (hop^2), per four-component kind")
    for name in cuts:
        print("  %s: %.4f (grid 16, ring 64)   %.4f (grid 24, ring 96)"%(name,per_area(name,16,64),per_area(name,24,96)),flush=True)
