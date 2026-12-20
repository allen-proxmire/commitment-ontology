"""Uniform Ward range bounds, C6 finite-step and projected-response tests.
No new physical law; existing analytic comparison tensor on fixed cubic C6.
Run OPENBLAS_NUM_THREADS=1 python WORKSPACE/elementary_response/elementary_response.py.
"""
from pathlib import Path
import sys,itertools as it
import numpy as np
from scipy.linalg import eigh,expm
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/n) for n in ("three_d_reciprocal","relation_variation","tetrahedral_geometry","composed_relations")]
from three_d_checks import hsymbol,ALPHA,BETA
from relation_variation import analytic
from composition_checks import Connection,generator,blockdict,shear,effective_matter,sl,N,V

I=np.eye(4,dtype=complex)
def norm(x):return np.linalg.norm(x)
def comm(a,b):return a@b-b@a
def scalar_trace(x):return np.trace(x)/4

def harmonic_tests(m=.3):
    # Discrete FFT with 11 points per direction is exact for the finite
    # trig-polynomial coefficients of degree through 4 (no alias).
    n=11;angles=np.arange(n)*2*np.pi/n
    dist=np.sum(abs(np.fft.fftfreq(n)*n).round().astype(int)[np.array(list(it.product(range(n),repeat=3)))],axis=1).reshape((n,)*3)
    for r in (0.,.3,.5,1.):
        flux=np.zeros((n,)*3,complex);fxy=np.zeros_like(flux)
        Pxy=np.zeros((n,n,n,4,4),complex);Hs=np.zeros_like(Pxy)
        maxerr=0.
        for p in it.product(range(n),repeat=3):
            k=angles[list(p)];H=hsymbol(k,m,r)
            E,J,Q,A,C=analytic(k,k,m,r)
            c=np.sin(k)*(np.cos(k)+r*(m+r*np.sum(1-np.cos(k))))
            j=scalar_trace(J[0]);w=scalar_trace(H@Q[0,1])
            maxerr=max(maxerr,norm(J[0]-c[0]*I),abs(w-c[0]*c[1]))
            hval=np.sqrt(scalar_trace(H@H).real);pplus=(I+H/hval)/2;pminus=(I-H/hval)/2
            # Trace invariant is an observable difference of average
            # first-order energy shifts in the two degenerate bands.
            eplus=np.trace(pplus@Q[0,1]).real/2
            eminus=np.trace(pminus@Q[0,1]).real/2
            maxerr=max(maxerr,abs(hval*(eplus-eminus)/2-w))
            flux[p]=j;fxy[p]=w;Pxy[p]=Q[0,1];Hs[p]=H
        jh=np.fft.fftn(flux)/n**3;fh=np.fft.fftn(fxy)/n**3
        ja=jh[2,0,0];jb=jh[1,1,0];t=fh[2,2,0]
        j_pred=(1-r*r)/(4j);j_cross=-r*r/(4j)
        f_pred=-((1-r*r)**2+r**4)/16
        assert abs(ja-j_pred)<1e-12 and abs(jb-j_cross)<1e-12 and abs(t-f_pred)<1e-12 and maxerr<1e-12
        # Any range<=2 P has H*P range<=3, so it cannot contain this
        # higher-frequency tail in the band-invariant trace.
        minrms=norm(fh[dist>3]);jmin=norm(jh[dist>1])
        print(f"m={m}, r={r}: uniform Ward invariant verification={maxerr:.3e}; J_x harmonic (2,0,0)={ja.imag:+.9f}i, (1,1,0)={jb.imag:+.9f}i; F_xy harmonic (2,2,0)={t.real:+.9f}")
        print(f"  rigorous Parseval lower bound on J_x scalar RMS error (range<=1)={jmin:.9f}, F_xy trace RMS error (P range<=2)={minrms:.9f}")
        assert jmin>1e-3 and minrms>1e-3
        # Project actual uniform P on range<=2; this is NOT optimized,
        # but independent verification of missing observable harmonics.
        ph=np.fft.fftn(Pxy,axes=(0,1,2))/n**3
        assert norm(ph[dist>3])<1e-12
        ph[dist>2]=0
        P2=np.fft.ifftn(ph*n**3,axes=(0,1,2))
        t2=np.trace(Hs@P2,axis1=-2,axis2=-1)/4
        t2h=np.fft.fftn(t2)/n**3
        err=norm(fxy-t2)/np.sqrt(n**3)
        print(f"  truncated actual shear: high F_xy coefficient={abs(t2h[2,2,0]):.3e}, full RMS defect={err:.9f}, min forbidden-tail bound={minrms:.9f}")
        assert abs(t2h[2,2,0])<1e-12 and err>=minrms-1e-12
    # Independence from E'(q): arbitrary smooth density redistribution
    # creates off-band commutator. Energy alone permits it; q=0 momentum
    # conservation forbids it. No interpolation ansatz assumed.
    rng=np.random.default_rng(307);k=np.array([.37,-.63,1.14]);H=hsymbol(k,m,.5)
    Z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));Ep=(Z-Z.conj().T)/2
    C=scalar_trace(H@(ALPHA[0]*np.cos(k[0])+.5*BETA*np.sin(k[0])))
    J=C*I+comm(H,Ep)
    defect=norm(comm(H,J))
    val=np.sqrt(scalar_trace(H@H).real)
    assert abs(defect-2*val*norm(J-C*I))<1e-12 and defect>1
    print(f"arbitrary energy-density first variation: off-band added current={norm(J-C*I):.9f}, uniform momentum Ward defect={defect:.9f}; gap factor={2*val:.9f}")
    # Remove only commutator part by keeping density variation in the
    # H-diagonal blocks. Then both Ward conditions at this order pass.
    plus=(I+H/val)/2;minus=(I-H/val)/2
    Ec=plus@Ep@plus+minus@Ep@minus
    assert norm(comm(H,Ec))<1e-12

def pairdist(a,b):
    d=np.abs(np.array(a)-b);return int(np.sum(np.minimum(d,N-d)))
def limited(M,R):
    out=M.copy()
    for a in V:
        for b in V:
            if pairdist(a,b)>R:out[sl(a),sl(b)]=0.
    return out

def finite_unitary_and_schur():
    m=.3;r=.5
    H=generator(m,r,Connection(I,r))
    P=shear(blockdict(m,r),Connection(I,r),"A") # actual P_xy on one carrier
    D1=limited(P,1);D2=limited(P,2)
    eig,U=eigh(H);delta=eig[:,None]-eig[None,:]
    print(f"actual anchored G4 P_xy range projection: total norm={norm(P):.9f}, missing beyond range1={norm(P-D1):.9f}, beyond range2={norm(P-D2):.9f}; H norm={max(abs(eig)):.9f}")
    assert norm(P-D2)>1e-3
    for tau in (.04,.4,.9):
        assert tau*max(abs(eig))<np.pi
        # Fréchet derivative of exp(-i tau H). Eigenvalue gap divided
        # differences, including repeated eigenspace limit.
        factors=-1j*tau*np.exp(-1j*tau*(eig[:,None]+eig[None,:])/2)*np.sinc(tau*delta/(2*np.pi))
        lower=np.min(abs(factors))
        DD=lambda D: U@(factors*(U.conj().T@D@U))@U.conj().T
        actual=DD(P)
        eps=1e-5
        fd=(expm(-1j*tau*(H+eps*P))-expm(-1j*tau*(H-eps*P)))/(2*eps)
        err=norm(fd-actual)
        print(f"tau={tau:.2f}, min exponential derivative singular value={lower:.9f}, independent finite difference defect={err:.3e}")
        assert lower>1e-3 and err<1e-8
        for R,D in [(1,D1),(2,D2)]:
            defect=norm(actual-DD(D));bound=lower*norm(P-D)
            print(f"  range<={R}: truncated response defect={defect:.9f}; lower bound for ANY static generator variation of this range={bound:.9f}")
            assert defect>=bound-1e-12 and bound>1e-4
    # Taking a changing local volume/overlap inner product into account
    # does not salvage nearest-only variation if its own first variation
    # is at most nearest-neighbor, about S0=I:
    # d(S^-1/2 K S^-1/2) = K' - {S', H0}/2.
    # Site-only overlap gives range1; nearest overlap gives range2.
    for R in (0,1):
        S1=limited(P,R)+.1*limited(H,R)
        K1=D1
        eff=K1-(S1@H+H@S1)/2
        support=norm(eff-limited(eff,R+1))
        eps=1e-5
        def weighted(t):
            ev,Q=eigh(np.eye(len(H))+t*S1)
            assert ev.min()>0
            W=(Q/np.sqrt(ev))@Q.conj().T
            return W@(H+t*K1)@W
        der=(weighted(eps)-weighted(-eps))/(2*eps)
        err=norm(der-eff)
        defect=norm(P-eff)
        print(f"local overlap R={R}, support beyond {R+1}={support:.3e}, finite difference defect={err:.3e}, shear mismatch={defect:.9f}")
        assert support<1e-12 and err<1e-7 and defect>=norm(P-D2)-1e-12
    # Exact projected derivative using Schur reduction. Compare target
    # extended local response with arbitrary range<=2 variation limit.
    a=(0,0,0);b=(1,1,1)
    keep=np.r_[np.arange(sl(a).start,sl(a).stop),np.arange(sl(b).start,sl(b).stop)]
    assert norm(D2[sl(a),sl(b)])==0
    tar=norm(P[sl(a),sl(b)])
    print(f"body-diagonal projected generator target direct block norm={tar:.9f}")
    assert tar>1e-3
    for z in (10.,20.,40.,100.,1000.):
        _,dp=effective_matter(H,z,keep,P)
        _,d2=effective_matter(H,z,keep,D2)
        _,d1=effective_matter(H,z,keep,D1)
        num=(effective_matter(H+1e-5*P,z,keep)-effective_matter(H-1e-5*P,z,keep))/(2e-5)
        err=norm(dp-num)
        print(f"z={z:.0f}: exact projected target derivative block={norm(dp[:4,4:]):.9f}, truncated R2={norm(d2[:4,4:]):.9f}, R1={norm(d1[:4,4:]):.9f}, R2 mismatch={norm((dp-d2)[:4,4:]):.9f}, fd defect={err:.3e}")
        assert err<1e-8
        if z==1000.:
            assert norm(dp[:4,4:]-P[sl(a),sl(b)])<1e-3
            assert norm(d2[:4,4:])<1e-3
    # This test concerns the whole projected response as an analytic
    # function of z on the resolvent domain. A fit at isolated energies
    # cannot evade the asymptotic necessary condition.

def pulsed_uniform_control(m=.3,r=.5):
    # A noncommuting time-dependent nearest-link variation over the fixed
    # free C6 path. At first order, same-band interaction-picture trace
    # reduces to the integrated elementary perturbation, independent of
    # time ordering. Numerical verification with two different pulses.
    n=11;angles=np.arange(n)*2*np.pi/n;tau=.4
    F=np.zeros((n,n,n),complex);T=F.copy();trace_err=0.;noncomm=0.
    for p in it.product(range(n),repeat=3):
        k=angles[list(p)];H=hsymbol(k,m,r)
        _,_,Q,*_=analytic(k,k,m,r);target=Q[0,1]
        D1=.31*BETA*np.cos(k[0])+.19*ALPHA[1]*np.sin(k[0])
        D2=.21*ALPHA[2]*np.sin(k[1])+.10*BETA*np.cos(k[2])
        noncomm=max(noncomm,norm(comm(H,D1)),norm(comm(H,D2)))
        eig,U=eigh(H);gap=eig[:,None]-eig[None,:]
        # interaction generator (1/tau) integral exp(iHs) D(s) exp(-iHs) ds
        s0=tau*.3
        fac1=s0/tau*np.exp(1j*gap*s0/2)*np.sinc(gap*s0/(2*np.pi))
        s1=tau-s0
        fac2=s1/tau*np.exp(1j*gap*(s0+tau)/2)*np.sinc(gap*s1/(2*np.pi))
        K=U@(fac1*(U.conj().T@D1@U)+fac2*(U.conj().T@D2@U))@U.conj().T
        F[p]=scalar_trace(H@K);T[p]=scalar_trace(H@target)
        trace_err=max(trace_err,abs(F[p]-scalar_trace(H@(.3*D1+.7*D2))))
    a=np.fft.fftn(F)/n**3;b=np.fft.fftn(T)/n**3
    print(f"two noncommuting elementary pulses: max commutator norm={noncomm:.9f}, interaction band trace vs average defect={trace_err:.3e}, harmonic (2,2,0) control={abs(a[2,2,0]):.3e}, target={b[2,2,0].real:+.9f}")
    assert noncomm>1 and trace_err<1e-12 and abs(a[2,2,0])<1e-12 and abs(b[2,2,0])>1e-3

if __name__=="__main__":
    harmonic_tests();finite_unitary_and_schur();pulsed_uniform_control()
    print("All assertions passed. Uniform Ward range bounds, C6 step derivative, exact projected response obstruction. No new physical coupling or clock law.")
