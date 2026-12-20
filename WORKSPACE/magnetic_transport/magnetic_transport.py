"""CO magnetic readout and lattice scattering. Python 3, NumPy, SciPy.
Use OPENBLAS_NUM_THREADS=1. Input models are specified in MAGNETIC_TRANSPORT.md.
"""
from pathlib import Path
import sys
import numpy as np
from numpy.linalg import norm, solve
from scipy.linalg import block_diag
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'ratio_transport'))
from ratio_transport import (A,B,I,X,Y,Z,r,TH,HEIGHT,transport,incident,profile,
                             field,scatter,lead,equal,symbol)
from passage_modes import link
sig = np.array([X,Y,Z])
pi = np.pi
R90 = np.array([[0.,-1.],[1.,0.]])
deg = np.degrees


def positive(p,m,h,u):
    # Orthonormal positive-energy columns in the previous upper-spin basis.
    d = np.sin(h*p)/h
    D = m*np.exp(u)+r*np.sum(1-np.cos(h*p))/h
    e = np.sqrt(D**2+d@d)
    Q = np.vstack((I,np.einsum('i,ijk->jk',d,sig)/(e+D)))*np.sqrt((e+D)/(2*e))
    H = np.einsum('i,ijk->jk',d,A)+D*B
    equal(H@Q,e*Q)
    equal(Q.conj().T@Q,I)
    return Q,e,D


def probe(p,m,h,u,q=.002):
    # Pair of equal-energy plane waves differing by q along z. Current
    # vertex computed twice, by link differentiation and by its symbol.
    v = np.exp(-2*u)
    a,e,D = positive(np.r_[p,q/2],m,h,u)
    b,_,_ = positive(np.r_[p,-q/2],m,h,u)
    dz = np.sin(h*q/2)/h
    response = []
    for j,sign in [(1,-1),(0,1)]:
        T = link(A[j])*np.exp(1j*h*p[j])
        J = 1j*v*(T-T.conj().T)
        equal(J,v*(np.cos(h*p[j])*A[j]+r*np.sin(h*p[j])*B))
        V = sign*a.conj().T@J@b
        magnetic = (V-V.conj().T)/(2j)
        vec = np.einsum('ijk,kj->i',sig,magnetic)/2
        equal(magnetic,np.einsum('i,ijk->jk',vec.real,sig))
        equal(vec[2],0.)
        response.append(vec[:2].real*e/(v*dz))
    # Common factor e/(v*dz) only. No fitted spin direction.
    M = np.array(response).T
    d = np.sin(h*p)/h
    G = np.diag(np.cos(h*p))-r*h*np.outer(d,d)/(e+D)
    equal(M,R90@G@R90.T)
    return M


def angle(C):
    return np.arctan2(C[1,0]-C[0,1],C[0,0]+C[1,1])


def analyze(t,Min,Mout,strength=.23):
    # Two balanced reference ports. Finite readout strength; assume a
    # calibrated unitary completion of the specified ideal filters.
    def ports(v):
        lam = strength*norm(v)
        H = strength*(v[0]*X+v[1]*Y)
        out = [(I+s*H)/np.sqrt(2*(1+lam*lam)) for s in (1,-1)]
        equal(sum(k.conj().T@k for k in out),I)
        return out,2*lam/(1+lam*lam)
    T = np.diag(t)
    C = np.empty((2,2))
    raw = np.empty_like(C)
    for i,b in enumerate(Min.T):
        src,eta = ports(b)
        for j,d in enumerate(Mout.T):
            rec,mu = ports(d)
            # Joint probabilities from an unpolarized source. Normalize
            # on transmission into the selected outgoing channel.
            p = np.array([[norm(f@T@k)**2/2 for k in src] for f in rec])
            equal(p.sum(),np.vdot(t,t).real/2)
            raw[j,i] = (p[0,0]+p[1,1]-p[0,1]-p[1,0])/p.sum()
            C[j,i] = raw[j,i]/(eta*mu)
    phase = np.angle(t[1]*t[0].conjugate())
    return np.array([phase,angle(raw),angle(C),np.arctan2(C[1,0],C[0,0])])


def planar(m,h,height=HEIGHT,theta=TH):
    E,q = incident(m,h,theta)
    k = []
    for u in (0.,height):
        N,_,v = field(u)
        x = lead(m,h,r,E,q,1,N,v,True)[3]
        k.append(np.array([x,q])/h)
    s,_,_,_,_,prob = scatter(m,h,height=height,angle=theta)
    t = np.sqrt(prob)*np.array([1.,np.exp(1j*s)])
    return t,k


def detector_tests():
    reference=transport()[0]
    print("Metric turn (degrees)",round(deg(reference),9))
    print("mass h         band       raw pair   gain corrected    one input  corrected minus band")
    for m in (.4,.8):
        differences=[]
        for h in (.25,.125,.0625,.03125,.015625):
            t,(p0,p1) = planar(m,h)
            a,b = probe(p0,m,h,0.),probe(p1,m,h,HEIGHT)
            got = analyze(t,a,b)
            print(f"{m:.1f} {h:.6f}  "+" ".join(f"{x:+.8f}" for x in deg(got))
                  +f"  {deg(got[2]-got[0]):+.3e}")
            differences.append(abs(got[2]-got[0]))
            # Removing gain alone should not make a single column a rotation.
            assert abs(got[3]-got[0])>abs(got[2]-got[0])
            assert abs(got[2]-reference)>.85*abs(got[0]-reference)
            equal(got[2],analyze(t,a,b,.1)[2],1.e-10)
            equal(got[2],analyze(t,probe(p0,m,h,0.,.001),probe(p1,m,h,HEIGHT,.001))[2],2.e-8)
            equal(analyze(np.ones(2),a,a)[2],0.)
        assert all(3.8<x/y<4.1 for x,y in zip(differences,differences[1:]))
        print("  pair change on halving h",np.round(np.array(differences[:-1])/differences[1:],5))
    # An intentional calibration error: rotate the output field labels
    # relative to the input. Equal port strengths cannot repair this.
    t,(p0,p1)=planar(.4,.125)
    a,b=probe(p0,.4,.125,0.),probe(p1,.4,.125,HEIGHT)
    ang=.01
    mislabeled=b@(np.eye(2)*np.cos(ang)+R90*np.sin(ang))
    delta=analyze(t,a,mislabeled)[2]-analyze(t,a,b)[2]
    print(f"  .01 radian output misalignment shifts inferred turn by {delta:.7f} rad")
    assert abs(delta)>.009


def constant_blocks(q,h,spin,diagonal):
    # Unscaled kinetic blocks. q is a conserved transverse phase.
    tx=(-1j*X-r*Z)/(2*h)
    ty=(-1j*spin*Y-r*Z)/(2*h)
    if diagonal:
        return 2*r*Z/h,tx*np.exp(-1j*q)+ty*np.exp(1j*q)
    return (spin*np.sin(q)*Y+r*(2-np.cos(q))*Z)/h,tx


def boundary(q,h,spin,diagonal,u,m,E,direction):
    # Outgoing / decaying basis for a constant lead. direction=+1 on right.
    N,_,v = field(u)
    d,f=constant_blocks(q,h,spin,diagonal)
    d=v*d+m*N*Z-E*I
    f=v*f
    companion=np.block([[-solve(f,d),-solve(f,f.conj().T)],[I,0*I]])
    roots,modes=np.linalg.eig(companion)
    chosen=[]
    for z,vec in zip(roots,modes[2:].T):
        x=vec/norm(vec)
        x*=np.exp(-1j*np.angle(x[0]))
        flux=-2*(np.vdot(x,f@x)*z).imag
        propagating=abs(abs(z)-1)<1.e-7
        if (propagating and direction*flux>0) or (not propagating and abs(z)**direction<1):
            chosen.append((flux if propagating else 0.,x,z))
    assert len(chosen)==2
    chosen.sort(key=lambda a:-abs(a[0]))
    P=np.column_stack([a[1] for a in chosen])
    zs=np.array([a[2] for a in chosen])
    flux=np.array([a[0] for a in chosen])
    return (P*zs**direction)@np.linalg.inv(P),P,zs,flux


def slab(m,h,diagonal=False,height=HEIGHT,angle=TH,ripple=0.,period=24.,
         cutoff=0,width=80.,offset=0.,validate=False):
    # For the diagonal case layers are i+j=const, normal (1,1)/sqrt(2).
    # For the corrugated layer we keep coupled transverse Fourier modes.
    assert not (diagonal and (ripple or cutoff))
    dx=h/(np.sqrt(2) if diagonal else 1.)
    n=int(np.ceil(width/dx))
    M=round(period/h)
    assert abs(period-M*h)<1.e-10
    if cutoff is None:
        orders=np.arange(M)
    else:
        orders=np.r_[0:cutoff+1,-cutoff:0]
    size=len(orders)
    rot=pi/4 if diagonal else 0.
    E,qy=incident(m,h,angle+rot)
    qx=lead(m,h,r,E,qy,1,1.,1.,True)[3]
    q0=(qy-qx)/2 if diagonal else qy
    qs=q0+2*pi*orders/M
    harmonics=(orders[:,None]-orders[None,:])%M
    corr=np.cos(2*pi*np.arange(M)/M+offset)
    res=[]
    for s in (1,-1):
        K,F = [np.array(x) for x in zip(*(constant_blocks(q,h,s,diagonal) for q in qs))]
        left=[boundary(q,h,s,diagonal,0.,m,E,-1) for q in qs]
        right=[boundary(q,h,s,diagonal,height,m,E,1) for q in qs]
        _,src,zin,fin=boundary(q0,h,s,diagonal,0.,m,E,1)
        assert fin[0]>0
        L=block_diag(*(o[0] for o in left))
        R=block_diag(*(o[0] for o in right))
        inp=np.zeros(2*size,complex)
        inp[:2]=src[:,0]
        def matrix(grid):
            return grid.transpose(0,2,1,3).reshape(2*size,2*size)
        def row(j):
            t=min(j*dx/width,1.)
            u=height*t**3*(10-15*t+6*t*t)+ripple*np.sin(pi*t)**4*corr
            N,_,v=field(u)
            vn=np.fft.fft(v)[harmonics,None,None]/M
            nn=np.fft.fft(N)[harmonics,None,None]/M
            D=matrix(.5*vn*(K[None,:]+K[:,None])+m*nn*Z)-E*np.eye(2*size)
            return D,vn
        d,v0=row(0)
        Fr=block_diag(*F)
        d+=Fr.conj().T@L
        rhs=Fr.conj().T@(L@inp-inp/zin[0])
        # Block Gaussian elimination, keep the first row for reflected flux.
        g0=None
        for j in range(n):
            dn,v1=row(j+1)
            f=matrix(.5*(v0*F[None,:]+v1*F[:,None]))
            solved=solve(d,np.column_stack([f,rhs]))
            g,b=solved[:,:-1],solved[:,-1]
            if j==0:
                g0,b0=g,b
            else:
                b0=b0-g0@b
                g0=-g0@g
            d=dn-f.conj().T@g
            rhs=-f.conj().T@b
            v0=v1
        out=solve(d+np.exp(-2*height)*Fr@R,rhs)
        reflected=b0-g0@out-inp
        def amplitudes(state,lead):
            return np.array([solve(o[1],x)*np.sqrt(abs(o[3])/fin[0])
                             for o,x in zip(lead,state.reshape(-1,2))])
        trans=amplitudes(out,right)
        back=amplitudes(reflected,left)
        flux=norm(trans)**2+norm(back)**2
        assert abs(flux-1)<2.e-8,flux
        assert abs(trans[0,0])>.1
        res.append(trans[:,0])
    zout=right[0][2][0]
    k=np.angle(zout)
    pout=(np.array([k-q0,k+q0]) if diagonal else np.array([k,q0]))/h
    ts=np.array(res).T
    t0=ts[0]
    a=probe(np.array([qx,qy])/h,m,h,0.)
    b=probe(pout,m,h,height)
    power=np.sum(abs(ts)**2,axis=1)/2
    if validate:
        assert len(ts)>1
        print("  fractions by order",np.round(power,7))
    return analyze(t0,a,b),power[0],power[1:].sum(),ts


def slab_tests():
    print("Band, magnetic, central flux and diffracted transmission")
    # Flat and opposite tilt controls for the oblique staircase reduction.
    m,h=.4,.125
    equal(slab(m,h,diagonal=True,height=0.)[0][2],0.)
    mirrored=slab(m,h,diagonal=True,angle=-TH)
    direct=slab(m,h,diagonal=True)
    equal(direct[0][:3],-mirrored[0][:3],2.e-8)
    print("  Flat and mirrored diagonal controls passed")
    for m in (.4,.8):
        # Small slicing steps and additional channels check the continuum
        # reference independently of the lattice discretization.
        flat=continuum(m,ripple=0.)
        ref=continuum(m)
        again=continuum(m,cutoff=8,n=800)
        equal(ref,again,1.e-8)
        print(f"  Continuum plane {deg(flat[0]):.8f}, ripple {deg(ref[0]):.8f}, diffracted {ref[2]:.8f}")
        error=[]
        for h in (.25,.125,.0625,.03125):
            plain=slab(m,h)
            equal(plain[0][0],scatter(m,h,L=80.)[0],2.e-9)
            diag=slab(m,h,diagonal=True)
            corr=slab(m,h,ripple=.008,cutoff=6)
            if h==.25:
                full=slab(m,h,ripple=.008,cutoff=None)
                for j in (0,1,2):
                    equal(full[j],corr[j],1.e-8)
                print("  13-mode central result matches all 96 transverse modes")
            if h==.03125:
                fine=slab(m,h,ripple=.008,cutoff=8)
                for j in (0,1,2):
                    equal(fine[j],corr[j],1.e-8)
            assert corr[2]>.01
            error.append([plain[0][2]-flat[0],diag[0][2]-flat[0],corr[0][2]-ref[0],
                          diag[0][2]-plain[0][2]])
            for name,row in zip(("axis","diag","ripple"),(plain,diag,corr)):
                print(f"{m:.1f} {h:.5f} {name:7s} {deg(row[0][0]):+.7f} {deg(row[0][2]):+.7f} "
                      f"{row[1]:.8f} {row[2]:.8f}")


        errors=np.array(error)
        x=abs(errors[-2]/errors[-1])
        print("  final halving ratios, axis/diag/ripple/orientation gap",np.round(x,5))
        assert np.all((x[:3]>1.8)&(x[:3]<2.2)) and 3.4<x[3]<4.4


def continuum(m,ripple=.008,cutoff=6,n=400,period=24.,width=80.):
    # Independent first-order continuum Dirac solve with chi=sqrt(v)*psi.
    # Remove exponential ill-conditioning via repeated QR from right to left.
    from scipy.linalg import expm
    orders=np.r_[0:cutoff+1,-cutoff:0]
    K=len(orders)
    gamma=1.25
    E=gamma*m
    qs=gamma*m*.36+orders*2*pi/period
    ii=(orders[:,None]-orders[None,:])%96
    cos_y=np.cos(2*pi*np.arange(96)/96)
    def basis(s,u,direction):
        D=m*np.exp(u)
        e=E*np.exp(2*u)
        k=direction*np.sqrt(e*e-D*D-qs*qs+0j)
        L=(k+1j*s*qs)/(e+D)
        v=np.vstack([np.ones(K),L]).T
        flow=2*L.real
        weights=np.where(abs(flow)>1.e-10,abs(flow),1.)
        return block_diag(*[w[:,None] for w in v/np.sqrt(weights[:,None])]),abs(flow)>1.e-10
    def f(t,s):
        u=HEIGHT*t**3*(10-15*t+6*t*t)+ripple*np.sin(pi*t)**4*cos_y
        iw=np.fft.fft(np.exp(u))[ii]/96
        iv=np.fft.fft(np.exp(2*u))[ii]/96
        return (1j*E*np.kron(iv,X)-m*np.kron(iw,Y)+s*np.kron(np.diag(qs),Z))
    res=[]
    step=-width/n
    for s in (1,-1):
        out,openR=basis(s,HEIGHT,1)
        Q,R=np.linalg.qr(out)
        history=[R]
        for j in range(n):
            t=1-(j+.5)/n
            d=1/(2*np.sqrt(3)*n)
            a,b=f(t+d,s),f(t-d,s)
            omega=step*(a+b)/2+np.sqrt(3)*step**2/12*(b@a-a@b)
            Q,R=np.linalg.qr(expm(omega)@Q)
            history.append(R)
        refl,openL=basis(s,0.,-1)
        inc=basis(s,0.,1)[0][:,0]
        coeff=solve(np.column_stack([Q,-refl]),inc)
        b=coeff[:K]
        for R in reversed(history):
            b=solve(R,b)
        equal(norm(b[openR])**2+norm(coeff[K:][openL])**2,1.,1.e-8)
        res.append(b*openR)
    t=np.array(res).T
    power=np.sum(abs(t)**2,axis=1)/2
    return np.angle(t[0,1]/t[0,0]),power[0],power[1:].sum()


def mixed_check():
    # Compare the mixed (profile times spacing) contribution to the
    # gain-corrected magnetic spin angle. No reversal of r required here.
    target=1.125+1.25**2/2.25
    print(f"Weak-field reference coefficient {target:.9f}")
    for m in (.4,.8):
        for h in (.125,.0625,.03125,.015625):
            q=0.
            for sign in (-1,1):
                amp=sign*.001
                t,(p0,p1)=planar(m,h,height=amp)
                measured=analyze(t,probe(p0,m,h,0.),probe(p1,m,h,amp))[2]
                q+=sign*(measured-transport(height=amp)[0])/2
            coeff=q/(.001*np.tan(TH)*r*m*h)
            print(f"  m={m} h={h:.6f} scaled magnetic discrepancy {coeff:.7f}")
        assert abs(coeff-target)<.03


def route_tests():
    def lengths(x,w):
        return np.diff(x)*(w[1:]+w[:-1])/2
    for n in (1,2,10,40):
        x=np.linspace(0.,10.,n+1)
        equal(lengths(x,np.full_like(x,2.)).sum(),20.)
        w=1.+.1*x
        equal(lengths(x,w).sum(),15.)
        equal(np.prod(w[1:]/w[:-1]),2.)
    x=np.array([0.,1.,2.])
    w=np.array([1.,2.,1.])
    equal(lengths(x,w).sum(),3.)
    equal(np.prod(w[1:]/w[:-1]),1.)
    equal(lengths(x,np.ones_like(w)).sum(),2.)
    equal(lengths(x,w[::-1]).sum(),3.)
    print("Lengths: 10 reference units at W=2 give 20 at 1/2/10/40 subdivisions.")
    print("Identical endpoint ratio 1: constant route 2, middle stretch doubled 3.")


if __name__=="__main__":
    route_tests()
    detector_tests()
    mixed_check()
    slab_tests()
    print("All assertions passed. Conditional theoretical tests only.")
