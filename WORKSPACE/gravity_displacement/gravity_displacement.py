"""Matched weak gravity tests and G4 improvement controls.

Run from the repository root with NumPy and SciPy:
OPENBLAS_NUM_THREADS=1 python WORKSPACE/gravity_displacement/gravity_displacement.py
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"relation_variation"))
from relation_variation import analytic, spinors, hsymbol, P, BETA, ALPHA
from three_d_checks import SIGMA

R=.5
norm=np.linalg.norm
eye=np.eye(4)
axes=np.eye(3)
lam0=-1/32


def symbol(k,m):
    mass=m+R*np.sum(1-np.cos(k),axis=-1)
    e=np.sqrt(np.sum(np.sin(k)**2,axis=-1)+mass**2)
    C=np.sin(k)*(np.cos(k)+R*mass[...,None])
    return mass,e,C/e[...,None]


def scalar_vertices(ko,ki,m):
    """Positive-band spin average in the repository spinor basis."""
    mo,eo,_=symbol(ko,m)
    mi,ei,_=symbol(ki,m)
    vo=np.sin(ko)/(eo+mo)[...,None]
    vi=np.sin(ki)/(ei+mi)[...,None]
    w=.5*np.sqrt((1+mo/eo)*(1+mi/ei))
    overlap=np.sum(vo*vi,axis=-1)
    lapse=w*(eo+ei)/2*(1+overlap)
    beta=w*(1-overlap)
    mid=(ko+ki)/2
    sn,cs=np.sin(mid),np.cos(mid)
    c=(np.sin(ko)+np.sin(ki))/2*cs+R*((mo+mi)/2)[...,None]*sn
    stress=np.sum(c*(w[...,None]*(vo+vi)*cs+R*beta[...,None]*sn),axis=-1)
    return np.stack([lapse,2*lapse-m*beta,lapse+stress],axis=-1)


def improved(ko,ki,m,lam):
    """Short-range transverse spin addition and the matching symmetric stress."""
    E,J,S,*_=analytic(ko,ki,m,R)
    q=ko-ki
    d=2*np.sin(q/2)
    cross=np.array([sum(np.cross(np.sin(q),axis)[j]*SIGMA[j] for j in range(3))
                    for axis in axes])
    F=1j*np.cos(q/2)[:,None,None]*cross
    D=hsymbol(ko,m,R)@F-F@hsymbol(ki,m,R)
    J=np.array(J)+lam*np.dot(d,d)*F
    stress=np.array([[S[i,j]+lam*(d[j]*D[i]+d[i]*D[j]) for j in range(3)]
                     for i in range(3)])
    return E,J,stress


def operator_checks():
    rng=np.random.default_rng(4421)
    err=np.zeros(6)
    change=0.
    for m in [.3,.03,0.]:
        for _ in range(24):
            ko,ki=rng.uniform(-np.pi,np.pi,(2,3))
            u,e=spinors(ko,m,R)
            v,f=spinors(ki,m,R)
            ho,hi=hsymbol(ko,m,R),hsymbol(ki,m,R)
            d=2*np.sin((ko-ki)/2)
            E,J,S=improved(ko,ki,m,lam0)
            _,Jr,Sr=improved(ki,ko,m,lam0)
            _,j0,s0,*_=analytic(ko,ki,m,R)
            change=max(change,norm(J-j0))
            err[0]=max(err[0],norm(ho@E-E@hi-np.einsum('i,ijk->jk',d,J)))
            err[1]=max(err[1],norm(ho@J-J@hi-np.einsum('j,ijab->iab',d,S)))
            err[2]=max(err[2],norm(S-S.swapaxes(0,1)),
                       norm(J-Jr.conj().swapaxes(-1,-2)),
                       norm(S-Sr.conj().swapaxes(-1,-2)))
            err[3]=max(err[3],norm(sum(S[i,i]-s0[i,i] for i in range(3))))
            ref=[np.trace(u.conj().T@op@v)/2 for op in
                 (E,2*E-m*BETA,E+sum(S[i,i] for i in range(3)))]
            err[4]=max(err[4],norm(scalar_vertices(ko,ki,m)-ref))
            # Shift one momentum by a reciprocal vector. Centered signs must
            # reflect the half-site coordinate of each carrier.
            a=rng.integers(3)
            signs=1-2*axes[a]
            _,jw,sw=improved(ko+2*np.pi*axes[a],ki,m,lam0)
            err[5]=max(err[5],norm(jw-signs[:,None,None]*J),
                       norm(sw-np.outer(signs,signs)[:,:,None,None]*S))
    print("72 operator pairs: energy, momentum, symmetry/adjoint, trace change, projected vertex, placement")
    print("  "+", ".join(f"{x:.2e}" for x in err)+f", max current change={change:.6g}")
    assert max(err)<1e-11 and change>.1


def packet(center,width,cut):
    grid=np.arange(-cut,cut+1)
    pts=np.stack(np.meshgrid(grid,grid,grid,indexing="ij"),axis=-1).reshape(-1,3)
    w=np.exp(-np.sum(pts**2,axis=-1)/(4*width**2))
    return pts+center,w/norm(w)


def ramp(m,n,direction,width=1.5,cut=6):
    """Instantaneous derivative of the mean free-band velocity in a sine ramp."""
    h=2*np.pi/n
    K,w=packet(np.zeros(3,int),width,cut)
    stride=2*cut+1
    jump=np.array(direction)
    mask=np.all(abs(K+jump)<=cut,axis=1)
    ii=np.where(mask)[0]
    oo=ii+np.dot(jump,[stride**2,stride,1])
    assert np.all(K[oo]==K[ii]+jump)
    ko,ki=h*K[oo],h*K[ii]
    vo=symbol(ko,m)[2]
    vi=symbol(ki,m)[2]
    q=h*jump
    weight=(w[oo]*w[ii])*((vo-vi)@q/np.dot(q,q))
    # Normalize by the gradient actually sampled by the free packet.
    mean_cos=np.sum(w[oo]*w[ii]*scalar_vertices(ko,ki,m)[:,0]/
                    ((symbol(ko,m)[1]+symbol(ki,m)[1])/2))
    return weight@scalar_vertices(ko,ki,m)/mean_cos


def falling():
    print("Normalized initial free-band acceleration magnitudes: clock, P7f, G4")
    for m in [.3,.03]:
        for n in [1024,4096,16384]:
            x=ramp(m,n,[1,0,0])
            diag=ramp(m,n,[1,1,1])
            print(f"  m={m:g} N={n} axis="+",".join(f"{a:.9f}" for a in x)+
                  " diagonal="+",".join(f"{a:.9f}" for a in diag))
        assert max(abs(np.r_[x,diag]-(1+R*m)))<.003
    for m in [.3,.03]:
        s=1e-4*m
        for axis in (axes[0], np.ones(3)/np.sqrt(3)):
            v=symbol(s*axis,m)[2]
            assert abs(m*v@axis/s-(1+R*m))<1e-7


def lens(n,number,width,cut,bfrac):
    """Exact linear derivative of mean transverse crystal momentum at +T.

    Fourier torus with Gaussian-smoothed potential and finite superposition
    of freely focused positive-band waves. No ray or thin-screen shortcut.
    """
    h=2*np.pi/n
    center=np.array([0,number,0])
    modes,w=packet(center,width,cut)
    k=h*modes
    assert np.max(abs(k))<np.pi/2 and np.min(k[:,1])>0
    e=symbol(k,0.)[1]
    b=bfrac*n
    T=n*.30
    core=.025*n
    total=np.zeros(3)
    # +x impact. Fourier packet amplitude w(k) exp(-i k_x b) at t=0.
    # Integrate the free interaction picture exactly over [-T,T].
    for lo in range(0,len(k),32):
        s=slice(lo,lo+32)
        ko=k[s,None,:]
        ki=k[None,:,:]
        q=ko-ki
        q2=np.sum(q*q,axis=-1)
        potential=-4*np.pi/n**3*np.exp(-core**2*q2/2)/np.where(q2>0,q2,1.)
        de=e[s,None]-e[None,:]
        time=2*T*np.sinc(de*T/np.pi)
        weight=w[s,None]*w[None,:]*q[:,:,0]*np.sin(q[:,:,0]*b)*potential*time
        total+=np.einsum('ab,abj->j',weight,scalar_vertices(ko,ki,0.))
    return total


def bending():
    print("Massless wave packet past a smoothed periodic source, transverse impulse per unit strength")
    for n in [128,256,512,1024]:
        a=lens(n,16,1.,4,.16)
        p=2*np.pi*16/n
        ray=1+norm(symbol(np.array([0,p,0]),0.)[2])**2
        print(f"  N={n} k={p:.6f} clock={a[0]:.9g} P7f={a[1]:.9g} G4={a[2]:.9g}"
              f" ratios={a[1]/a[0]:.9f},{a[2]/a[0]:.9f} narrow={ray:.9f}",flush=True)
        assert a[0]<0 and abs(a[1]/a[0]-2)<1e-12 and 1<a[2]/a[0]<2
    plus=lens(256,16,1.,3,.16)
    minus=lens(256,16,1.,3,-.16)
    center=lens(256,16,1.,3,0)
    fine=lens(256,16,1.,5,.16)
    print(f"  reverse impact defect={norm(plus+minus):.2e}, centered norm={norm(center):.2e}, "
          f"cut 3 to 5 ratio change={abs(plus[2]/plus[0]-fine[2]/fine[0]):.3g}")
    assert norm(plus+minus)<1e-12 and norm(center)<1e-12
    print("Massless narrow-band full/lapse ratios at fixed |k| for axis, face and body diagonals")
    for mag in [.05,.2,.8]:
        ratios=[1+norm(symbol(mag*d/norm(d),0.)[2])**2
                for d in [axes[0], np.array([1.,1.,0.]), np.ones(3)]]
        print(f"  p={mag}: "+", ".join(f"{r:.9f}" for r in ratios))


def zspin(Z):
    return (np.trace(P[3]@Z)/(2j)).real


def spin_test():
    print("Spin in the canonical positive-energy basis, per unit Fourier amplitude")
    for m in [.3,.03]:
        print(f"  m={m}, rest transverse shift: q, P7f, G4, modified G4, absolute errors raw/modified")
        for q in [.8,.4,.2,.1,.05]:
            ko=np.array([q/2,0.,0.])
            u,e=spinors(ko,m,R)
            v,f=spinors(-ko,m,R)
            values=[zspin(u.conj().T@op@v) for op in (
                1j*np.sin(q)*SIGMA[2]/4,improved(ko,-ko,m,0)[1][1],
                improved(ko,-ko,m,lam0)[1][1])]
            p,g,a=values
            assert abs(g-np.sin(q/2)/2)<1e-13 and abs(p-np.sin(q)/4)<1e-13
            assert abs(a-g-lam0*4*np.sin(q/2)**2*np.sin(q))<1e-13
            print(f"    {q:.2f} {p:.10g} {g:.10g} {a:.10g} {abs(g-p):.6g}/{abs(a-p):.6g}")
        print("  moving spin in scalar field: p/m, P7f and G4 spin rotation coefficient per velocity")
        for ratio in [.5,.1,.01,.001]:
            p=m*ratio
            k=np.array([0.,p,0.])
            q=m*1e-5
            ko=k+q*axes[0]/2
            ki=k-q*axes[0]/2
            u,_=spinors(ko,m,R)
            v,_=spinors(ki,m,R)
            M,e,vel=symbol(k,m)
            E,J,S=improved(ko,ki,m,lam0)
            F=2*E-m*BETA
            G=E+sum(S[i,i] for i in range(3))
            rot=np.array([2*zspin(u.conj().T@op@v)/(q*vel[1]) for op in [F,G]])
            s,c=np.sin(p),np.cos(p)
            pref=s/(e*(e+M)*vel[1])
            expected=pref*np.array([2*e+m,e+(c+R*M)*((e+M)*c-R*s*s)])
            assert norm(rot-expected)<1e-8
            print(f"    {ratio:g} {rot[0]:.9f} {rot[1]:.9f}")
        limit=np.array([1.5,1.5+R*m])/(1+R*m)
        assert norm(rot-limit)<1e-5
        print("  slow limit P7f/G4="+"/".join(f"{x:.9f}" for x in limit))
        # Infinitesimal rigid rotation, packet drift from uniform shift.
        dk=1e-5
        k=axes[1]*dk
        rate=symbol(k,m)
        orbital=rate[1]*rate[2][1]/dk
        assert abs(orbital-1-R*m)<1e-8
        print(f"  uniform shift orbital slope P7f=1, G4={orbital:.9f}, rest spin both=1")


def displacement():
    print("Elastic shear and clock test before and after the spin correction")
    q=np.pi/4
    for t in [np.pi/8,np.pi/4]:
        m=.3
        vals=[]
        for lam in [0,lam0,1.]:
            avg=np.zeros(10,complex)
            for sy in [-1,1]:
                for sz in [-1,1]:
                    ko=np.array([q/2,sy*t,sz*t])
                    ki=ko-q*axes[0]
                    u,e=spinors(ko,m,R)
                    v,f=spinors(ki,m,R)
                    E,J,S=improved(ko,ki,m,lam)
                    ops=[E,*J,*[S[i,j] for i in range(3) for j in range(i,3)]]
                    for j,op in enumerate(ops):
                        avg[j]+=sy*sz*np.trace((u@u.conj().T)@op@(v@v.conj().T))/4
            assert norm(np.delete(avg,8))<1e-12
            vals.append(avg[8].real)
        jump=2*e*symbol(ko,m)[2][0]
        assert np.ptp(vals)<1e-12 and min(abs(np.array(vals)))>.1
        print(f"  t={t:.9f}, required jump={jump:.10f}, yz traces (0,-1/32,1)={vals[0]:.10f},{vals[1]:.10f},{vals[2]:.10f}")
    # For any regular G4 improvement, no reliance on a particular shear:
    # the normalized clock gives nonzero rows near zero transfer.
    for q in [.2,.1,.05,.025]:
        t=np.linspace(q/2,q,12)
        jumps=[]
        for y in t:
            ko=np.array([q/2,y,y])
            ki=ko-q*axes[0]
            M,e,v=symbol(ko,.3)
            jumps.append(2*e*v[0])
        gap=np.ptp(jumps)/(2*np.sin(q/2))
        assert min(np.diff(jumps))>0
        assert abs(gap-2*R**2*(np.cos(q/2)-np.cos(q)))<1e-13
        print(f"  q={q:.3g}, 12 distinct jumps, normalized range={gap:.9g}")


def incidence():
    print("Flat real incidence, massless C6 proxy, ratio and normalized determinant")
    rng=np.random.default_rng(48)
    err=0.
    for k in rng.uniform(-np.pi,np.pi,(200,3)):
        M,e,v=symbol(k,0.)
        X=np.eye(2)+sum(v[i]*P[i+1] for i in range(3))
        err=max(err,abs(np.linalg.det(X)-(1-np.dot(v,v))),
                abs(np.linalg.svd(X,compute_uv=False)[-1]-(1-norm(v))))
        assert np.linalg.det(X).real>0
    assert err<1e-12
    print(f"  200 directions, determinant and incidence singular-value errors={err:.2e}")
    for p in [.8,.4,.2,.1,.05]:
        M,e,v=symbol(np.array([p,0.,0.]),0.)
        ratio=1+np.dot(v,v)
        det=1-np.dot(v,v)
        # An artificial null projection keeps energy and direction, changing speed.
        print(f"  p={p:.2f} ratio={ratio:.9f} det={det:.9f} incidence mismatch={1-norm(v):.9f}")
    # Give every moving mode a null (E,E*v/|v|) label, then repeat the
    # rigid elastic increment test in a small region away from zero speed.
    q=np.pi/4
    jumps=[]
    for t in np.arange(1,13)*np.pi/16:
        k=np.array([q/2,t,t])
        M,e,v=symbol(k,0.)
        ki=k-q*axes[0]
        u,_=spinors(k,0.,R)
        w,_=spinors(ki,0.,R)
        assert np.min(np.linalg.svd(u.conj().T@w,compute_uv=False))>.5
        jumps.append(2*e*v[0]/norm(v))
    print(f"  enforced null labels at q=pi/4: 12 probes, min gap={np.min(np.diff(sorted(jumps))):.9g}, range={np.ptp(jumps):.9g}")
    assert min(np.diff(sorted(jumps)))>1e-7


if __name__=="__main__":
    operator_checks()
    falling()
    bending()
    spin_test()
    displacement()
    incidence()
    print("All checks passed.")
