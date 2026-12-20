"""Post-hoc 2D free Wilson-Dirac tests of a reciprocal G4/P7e coupling.
Run: python WORKSPACE/reciprocal_metric/reciprocal_checks.py [original G4 source path]
Requires numpy/scipy; no change to existing code. Units c=hbar=ell=1.
"""
from pathlib import Path
import sys
import numpy as np
from scipy import sparse
from scipy.linalg import eigh, expm, expm_frechet
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import solve_ivp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"g4_stock_response"))
from g4_stock_checks import solve, maxabs, plus, minus, DEFAULT


def herm(A):
    return (A+A.conj().T)*.5


def coeffs(ns,o):
    """Hermitian part of a solved local operator; real weights then give H=H†."""
    P=ns["patch"](o); u=ns["u"]; var=ns["var"]
    for a in P:
        for b in P:
            for i in range(2):
                for j in range(2):
                    v=(u[var[o,a,b,i,j]]+u[var[o,b,a,j,i]].conjugate())/2
                    yield a,b,i,j,v


def dense_form(ns,L,weights):
    out=np.zeros((2*L*L,2*L*L),complex)
    x,y=np.indices((L,L))
    for o,f in weights.items():
        f=np.broadcast_to(f,(L,L))
        for a,b,i,j,v in coeffs(ns,o):
            rows=2*((x+a[0])%L*L+(y+a[1])%L)+i
            cols=2*((x+b[0])%L*L+(y+b[1])%L)+j
            out[rows,cols]+=v*f
    assert maxabs(out-out.conj().T)<1e-12
    return herm(out)


def dense_H(ns,L):
    x,y=np.indices((L,L))
    out=np.zeros((2*L*L,2*L*L),complex)
    for (a,b),h in ns["h"].items():
        for i in range(2):
            for j in range(2):
                out[2*(x*L+y)+i,2*((x+a)%L*L+(y+b)%L)+j]+=h[i,j]
    return out


def p7f_gradient_shift(L,a):
    """P7f link-centered sin(k) coupling; gradient has no lattice curl."""
    x,y=np.indices((L,L)); out=np.zeros((2*L*L,2*L*L),complex)
    for j in range(2):
        b=plus(a,j)
        for i in range(2):
            row=2*(x*L+y)+i
            col=2*((x+(j==0))%L*L+(y+(j==1))%L)+i
            out[row,col]+=b/(2j)
            out[col,row]-=b/(2j)
    return out


def spectral_integral(H,A,T):
    e,V=eigh(H); d=e[:,None]-e[None,:]
    fac=T*np.exp(1j*d*T/2)*np.sinc(d*T/(2*np.pi))
    return V@(fac*(V.conj().T@A@V))@V.conj().T


def comm(H,Q):
    return 1j*(H@Q-Q@H)


def gauge_and_tick(ns):
    L=7; rng=np.random.default_rng(412)
    a=rng.normal(size=(L,L)); b=[rng.normal(size=(L,L)) for _ in range(2)]
    H=dense_H(ns,L)
    assert maxabs(H-dense_form(ns,L,{("E",):1.}))<1e-10
    Qe=dense_form(ns,L,{("E",):a})
    Qj=dense_form(ns,L,{("J",i):b[i] for i in range(2)})
    Ge=dense_form(ns,L,{("J",i):plus(a,i) for i in range(2)})
    Gj=dense_form(ns,L,{("P",0,0):minus(b[0],0),("P",1,1):minus(b[1],1),
                        ("P",0,1):plus(b[0],1)+plus(b[1],0)})
    Te=maxabs(comm(H,Qe)-Ge); Tj=maxabs(comm(H,Qj)-Gj)
    # P7f uniform-shift symbol sin(k) extended to anchored links; explicit P7f
    # lapse derivative is {a,H}/2. Static time relabel only, no curl.
    af=np.repeat(a.ravel(),2); Qp=(af[:,None]*H+H*af[None,:])/2
    Gp=p7f_gradient_shift(L,a)
    test_p=np.linalg.norm(comm(H,Qp)-Gp)/np.linalg.norm(comm(H,Qp))
    T=.4
    U=expm(-1j*T*H)
    tick_e=maxabs((U.conj().T@Qe@U-Qe)/T-spectral_integral(H,Ge,T)/T)
    tick_j=maxabs((U.conj().T@Qj@U-Qj)/T-spectral_integral(H,Gj,T)/T)
    # Static carrier response: i U† dU/dλ equals time-integrated source.
    G=Ge+Gj
    dU=expm_frechet(-1j*T*H,-1j*T*G,compute_expm=False)
    response=maxabs(1j*U.conj().T@dU-spectral_integral(H,G,T))
    # Source evaluated at start of tick instead of averaged through it.
    start_error=np.linalg.norm(spectral_integral(H,G,T)/T-G)/np.linalg.norm(G)
    # Linear pure relabeling, propagator changes only by endpoint conjugation.
    static_gauge=maxabs(dU-(-1j*(Qe+Qj)@U+1j*U@(Qe+Qj)))
    # A time-dependent relabeling with endpoints identically zero.
    # Q(t)=sin(pi t/T)*Qe + sin(2 pi t/T)*Qj.
    nodes,ws=np.polynomial.legendre.leggauss(20)
    e,V=eigh(H); d=e[:,None]-e[None,:]
    dh=np.zeros_like(H)
    qeb=V.conj().T@Qe@V; qjb=V.conj().T@Qj@V
    geb=V.conj().T@Ge@V; gjb=V.conj().T@Gj@V
    for t,w in zip((nodes+1)*T/2,ws*T/2):
        a1=np.sin(np.pi*t/T); a2=np.sin(2*np.pi*t/T)
        b1=np.pi/T*np.cos(np.pi*t/T); b2=2*np.pi/T*np.cos(2*np.pi*t/T)
        dh+=w*np.exp(1j*d*t)*(b1*qeb+b2*qjb+a1*geb+a2*gjb)
    timed_gauge=maxabs(dh)
    # Improvement of the same stress, using F=site occupation.
    # Changes conformal response by ΔΦ at each site; pure relabel has zero response.
    f=rng.normal(size=(L,L)); Lap=sum(minus(plus(f,i),i) for i in range(2))
    improve=np.diag(np.repeat(Lap.ravel(),2))
    imp_g=minus(plus(minus(b[0],0),1),1)+minus(plus(minus(b[1],1),0),0)
    # adjoint of -D_x^+D_y^+ equals -D_x^-D_y^-.
    imp_g-=minus(minus(plus(b[0],1)+plus(b[1],0),0),1)
    print(f"G4 gauge: energy={Te:.3e}, momentum={Tj:.3e}; P7f time-relabel relative defect={test_p:.6f}")
    print(f"tick tau={T}: energy={tick_e:.3e}, momentum={tick_j:.3e}, reciprocal derivative={response:.3e}, static gauge={static_gauge:.3e}, time-dependent gauge={timed_gauge:.3e}")
    print(f"mean within-tick versus start-time source relative difference={start_error:.6f}; improvement gauge={maxabs(imp_g):.3e}, nonuniform conformal coupling shift={maxabs(improve):.6f}")
    assert max(Te,Tj,tick_e,tick_j,response,static_gauge,timed_gauge,maxabs(imp_g))<1e-10
    assert test_p>1e-3 and start_error>1e-3 and maxabs(improve)>0
    return H, Qe, Ge


def tick_support(ns):
    # A single carrier's exact response after a frozen finite step is the
    # averaged Heisenberg operator, not the bare finite-stencil operator.
    L=13; H=dense_H(ns,L)
    f=np.zeros((L,L)); f[0,0]=1.
    o=("J",0)
    q=dense_form(ns,L,{o:f})
    patch={tuple(v%L for v in a) for a in ns["patch"](o)}
    allowed=np.repeat(np.array([(i,j) in patch for i in range(L) for j in range(L)]),2)
    outside=~(allowed[:,None]&allowed[None,:])
    print(f"bare link carrier: outside original R=2 patch norm={np.linalg.norm(q[outside]):.3e}")
    for T in (.02,.4):
        avg=spectral_integral(H,q,T)/T
        print(f"tick support tau={T}: relative outside-patch norm={np.linalg.norm(avg[outside])/np.linalg.norm(avg):.6e}")
        assert np.linalg.norm(avg[outside])>1e-8


def H1d(ns,L,ky):
    x=np.arange(L); rows=[]; cols=[]; vals=[]
    for (a,b),h in ns["h"].items():
        for i in range(2):
            for j in range(2):
                rows.extend(2*x+i); cols.extend(2*((x+a)%L)+j)
                vals.extend(np.full(L,h[i,j]*np.exp(1j*ky*b)))
    return sparse.coo_matrix((vals,(rows,cols)),shape=(2*L,2*L)).tocsr()


def form1d(ns,L,ky,weights):
    # Translation-invariant transverse direction, exact momentum-sector reduction.
    x=np.arange(L); rows=[]; cols=[]; vals=[]
    for o,f in weights.items():
        agg={}
        for a,b,i,j,v in coeffs(ns,o):
            key=(a[0],b[0],i,j)
            agg[key]=agg.get(key,0)+v*np.exp(1j*ky*(b[1]-a[1]))
        for (a,b,i,j),v in agg.items():
            rows.extend(2*((x+a)%L)+i); cols.extend(2*((x+b)%L)+j)
            vals.extend(v*f)
    mat=sparse.coo_matrix((vals,(rows,cols)),shape=(2*L,2*L)).tocsr()
    return (mat+mat.getH())*.5


def hsymbol(ns,k):
    return sum(h*np.exp(1j*np.dot(k,a)) for a,h in ns["h"].items())


def wavepacket(ns,m,ky,sigma):
    L=int(12.8*sigma); T=40.; g=2.e-5
    x=np.arange(L)-L//2
    H=H1d(ns,L,ky)
    ks=2*np.pi*np.fft.fftfreq(L)
    packet=[]
    u0=eigh(hsymbol(ns,(0.,ky)))[1][:,-1]
    for k in ks:
        v=eigh(hsymbol(ns,(k,ky)))[1][:,-1]
        z=np.vdot(u0,v)
        if abs(z)>1e-14: v*=np.exp(-1j*np.angle(z))
        packet.append(v*np.exp(-sigma**2*k*k/2)*np.exp(-1j*k*(L//2)))
    psi=np.fft.ifft(np.array(packet),axis=0).ravel(); psi/=np.linalg.norm(psi)
    phi=g*x
    lapse=form1d(ns,L,ky,{("E",):phi})
    stress=form1d(ns,L,ky,{("P",0,0):phi,("P",1,1):phi})
    F=sparse.diags(np.repeat(phi,2))
    mass=sparse.diags(np.tile([m,-m],L))
    K=H-mass
    p7f_lapse=(F@H+H@F)*.5
    p7f_stress=(F@K+K@F)*.5
    def pos(h):
        z=expm_multiply(-1j*T*h,psi)
        return np.dot(x,np.sum(abs(z.reshape(L,2))**2,axis=1)), abs(np.linalg.norm(z)-1)
    ref,err=pos(H)
    q=[pos(H+lapse),pos(H+lapse+stress),pos(H+p7f_lapse+p7f_stress)]
    accel=np.array([2*(v-ref)/T**2/g for v,e in q])
    r=.5; M=m+r*(1-np.cos(ky))
    E=np.sqrt(np.sin(ky)**2+M*M)
    # ∂²E/∂kx² at kx=0, group velocity y; leading narrow packet/ramp result.
    Hxx=(1+r*M)/E
    vy=np.sin(ky)*(np.cos(ky)+r*M)/E
    pred=np.array([-Hxx*E,-Hxx*E*(1+vy*vy),-Hxx*(2*E-m*M/E)])
    print(f"packet m={m} ky={ky} sigma={sigma}: a/g lapse,G4,P7f={','.join(f'{v:.6f}' for v in accel)}; center-band={','.join(f'{v:.6f}' for v in pred)}; G4 full/lapse={accel[1]/accel[0]:.6f}; norm error={max(err,*[e for v,e in q]):.3e}")
    assert max(err,*[e for v,e in q])<1e-10
    # finite width and ramp cause small corrections; not exact equality.
    if sigma>=60: assert maxabs(accel-pred)<.04
    return accel,pred


def coupled_mode(H,Q,other):
    # A one-mode classical oscillator coupled to a quantum field on fixed graph.
    # It is not the G3 field action. Exact total energy for reciprocal source only.
    rng=np.random.default_rng(51); n=H.shape[0]
    z=rng.normal(size=n)+1j*rng.normal(size=n); z/=np.linalg.norm(z)
    # Scale the operator to keep response moderate; use a deliberately different source
    # (omission of its exchange) as a control, not a full P7f gravity simulation.
    Q=Q/np.linalg.norm(Q,2)
    other=other/np.linalg.norm(other,2)
    y0=np.r_[.14,.23,z].astype(complex)
    for label,source in [("reciprocal",Q),("unmatched",other)]:
        def rhs(t,y):
            q,p=y[0].real,y[1].real; psi=y[2:]
            return np.r_[p,-q-np.vdot(psi,source@psi).real,-1j*(H+q*Q)@psi]
        sol=solve_ivp(rhs,(0,12),y0,rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,12,121))
        assert sol.success
        et=[]; norms=[]
        for y in sol.y.T:
            q,p=y[0].real,y[1].real; psi=y[2:]
            et.append((p*p+q*q)/2+np.vdot(psi,(H+q*Q)@psi).real)
            norms.append(abs(np.linalg.norm(psi)-1))
        err=maxabs(np.array(et)-et[0])
        print(f"mode {label}: peak total energy drift={err:.6e}, norm error={max(norms):.3e}")
        if label=="reciprocal": assert err<1e-8
        else: assert err>1e-4


def main():
    path=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else DEFAULT
    ns=solve(path,.3,.5,2,"sym")
    print(f"G4 r=.5 m=.3 R=2 residual={ns['resid']:.3e}")
    H,Qe,Ge=gauge_and_tick(ns)
    tick_support(ns)
    coupled_mode(H,Qe,Ge)
    for width in (30.,60.): wavepacket(ns,.3,0.,width)
    ns=solve(path,0.,.5,2,"sym")
    print(f"G4 r=.5 m=0 R=2 residual={ns['resid']:.3e}")
    for ky in (.2,.8):
        for width in (30.,60.): wavepacket(ns,0.,ky,width)
    print("All checks passed. 2D fixed-grid flat-space Ward identities and weak probes only; not a physical stock law or full coupled gravity simulation.")


if __name__=="__main__":
    main()
