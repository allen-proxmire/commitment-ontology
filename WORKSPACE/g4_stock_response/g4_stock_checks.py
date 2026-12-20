"""Desk audit of G4; no change to G4 or physical rules.
Run with Python 3, numpy, scipy from any cwd. Optional path to original G4 solver.
Lattice units c=hbar=ell=1; the run is in two spatial dimensions.
"""
from pathlib import Path
import contextlib
import io
import os
import sys
import tempfile
import numpy as np

DEFAULT = Path(__file__).resolve().parents[2] / "RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/g4_matter_coupling.py"


def solve(path, m, r, R=1, variant="sym"):
    source = path.read_text()
    assert source.count("r = 1.0") == 1
    source = source.replace("r = 1.0", f"r = {r}")
    oldcwd, oldargv = os.getcwd(), sys.argv
    ns = {"__name__": "__main__"}
    try:
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            os.chdir(tmp)
            sys.argv = [str(path), "2", str(R), str(m), variant]
            exec(compile(source, str(path), "exec"), ns)
    finally:
        os.chdir(oldcwd)
        sys.argv = oldargv
    return ns


def plus(a, j):
    return np.roll(a, -1, axis=j) - a


def minus(a, j):
    return a - np.roll(a, 1, axis=j)


def shift(a, offset):
    return np.roll(a, tuple(-v for v in offset), axis=(0, 1))


def fields(ns, psi):
    hp = sum(np.einsum("ab,xyb->xya", h, shift(psi, k)) for k, h in ns["h"].items())
    dp = -1j*hp
    ev, dt = {}, {}
    for o in ns["objs"]:
        ev[o] = np.zeros(psi.shape[:2], complex)
        dt[o] = np.zeros_like(ev[o])
        for a in ns["patch"](o):
            for b in ns["patch"](o):
                mat = np.array([[ns["u"][ns["var"][(o,a,b,i,j)]] for j in range(2)] for i in range(2)])
                pa, pb, da, db = shift(psi,a), shift(psi,b), shift(dp,a), shift(dp,b)
                ev[o] += np.einsum("xya,ab,xyb->xy", pa.conj(), mat, pb)
                dt[o] += np.einsum("xya,ab,xyb->xy", da.conj(), mat, pb)
                dt[o] += np.einsum("xya,ab,xyb->xy", pa.conj(), mat, db)
    return {o:v.real for o,v in ev.items()}, {o:v.real for o,v in dt.items()}, np.vdot(psi,hp).real


def maxabs(a):
    return np.max(np.abs(a))


def virial(P, origin=(0.,0.)):
    X = np.indices(P[0,0].shape, dtype=float) - np.array(origin)[:,None,None]
    W = []
    for j in range(2):
        p = P[j,j]
        w = (X[j]*np.roll(p,-1,axis=j)+(X[j]+1)*p)/2
        i = 1-j
        w += X[i]*(P[i,j]+np.roll(P[i,j],1,axis=i))/2
        W.append(w)
    return X, W, sum(minus(w,j) for j,w in enumerate(W))


def stress_improvement(F):
    # Same face anchoring as G4, exact commuting finite differences.
    return {(0,0):minus(plus(F,1),1), (1,1):minus(plus(F,0),0),
            (0,1):-plus(plus(F,0),1), (1,0):-plus(plus(F,0),1)}


def main():
    path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT
    N = 11
    core = (slice(1,-1),slice(1,-1))
    rng = np.random.default_rng(840)
    psi = rng.normal(size=(N,N,2))+1j*rng.normal(size=(N,N,2))
    psi /= np.linalg.norm(psi)
    for m,r,R in [(0.3,1.,1), (0.,1.,1), (0.3,.5,2), (0.,.5,2)]:
        ns = solve(path,m,r,R)
        ev,dt,H = fields(ns,psi)
        J = [ev["J",i] for i in range(2)]
        dJ = [dt["J",i] for i in range(2)]
        P = {(i,j): ev["P",min(i,j),max(i,j)] for i in range(2) for j in range(2)}
        S = P[0,0]+P[1,1]
        eerr = maxabs(dt["E",]+sum(minus(J[i],i) for i in range(2)))
        jerr = max(maxabs(dJ[i]+plus(P[i,i],i)+minus(P[i,1-i],1-i)) for i in range(2))
        herr = abs(ev["E",].sum()-H)
        X,W,div = virial(P, (4.,6.))
        dB = sum(X[i]*(dJ[i]+np.roll(dJ[i],1,axis=i))/2 for i in range(2))
        verr = maxabs((S-div-dB)[core])
        print(f"m={m:.1f} r={r:.1f} R={R}: solve={ns['resid']:.3e} E={eerr:.3e} J={jerr:.3e} H={herr:.3e} virial={verr:.3e}")
        assert max(ns["resid"],eerr,jerr,herr,verr)<1e-10

        F = np.sum(abs(psi)**2,axis=-1)
        I = stress_improvement(F)
        ds = I[0,0]+I[1,1]
        ierr = max(maxabs(plus(I[i,i],i)+minus(I[i,1-i],1-i)) for i in range(2))
        lap = sum(minus(plus(F,i),i) for i in range(2))
        assert max(ierr,maxabs(ds-lap),abs(ds.sum()))<1e-12
        # One scalar weak-field Poisson comparator: L U = S, not a G4 gravity simulation.
        # On the zero-mean sector the improvement changes U by F - mean(F).
        print(f"  improvement: divergence={ierr:.3e}, max trace shift={maxabs(ds):.6f}, max U shift={maxabs(F-F.mean()):.6f}")

        # On a periodic lattice choose an allowed nonzero momentum.
        k = 2*np.pi*np.array([1.,2.])/N
        hk = sum(h*np.exp(1j*np.dot(k,a)) for a,h in ns["h"].items())
        eig,vec = np.linalg.eigh(hk)
        E = eig[-1]
        phase = np.exp(1j*np.einsum("i,ixy->xy",k,np.indices((N,N))))
        wave = phase[:,:,None]*vec[:,-1]/N
        f,df,h = fields(ns,wave)
        v = np.sin(k)*(np.cos(k)+r*(m+r*np.sum(1-np.cos(k))))/E
        stress = np.array([[f["P",min(i,j),max(i,j)].sum() for j in range(2)] for i in range(2)])
        current = np.array([f["J",i].sum() for i in range(2)])
        assert max(abs(h-E),maxabs(current-E*v),maxabs(stress-E*np.outer(v,v)))<1e-9
        pwP = {(i,j):f["P",min(i,j),max(i,j)] for i in range(2) for j in range(2)}
        _,_,pwdiv = virial(pwP)
        assert maxabs((pwdiv-pwP[0,0]-pwP[1,1])[core])<1e-10
        print(f"  plane wave: E={E:.6f} |v|^2={v@v:.6f} G4 E-S={E-np.trace(stress):.6f} C10 m^2/E={m*m/E:.6f}, periodic sum div W={pwdiv.sum():.3e}")

        # Uniform P7f variations: H(N,psi,b)=N/psi^2 K + N beta m + b.sin(k).
        # P7e and G4 require the total stress projections instead.
        beta=ns["beta"]
        K=hk-m*beta
        vstate=vec[:,-1]
        Kexp=np.vdot(vstate,K@vstate).real
        # A constant shift has zero spin curl and its derivative is sin(k).
        shift_defect=maxabs(current-np.sin(k))
        stretch_defect=abs(np.trace(stress)-Kexp)
        eps=1e-6
        eplus=np.linalg.eigvalsh(np.exp(-2*eps)*K+m*beta)[-1]
        eminus=np.linalg.eigvalsh(np.exp(2*eps)*K+m*beta)[-1]
        assert abs(-(eplus-eminus)/(4*eps)-Kexp)<1e-8
        print(f"  uniform P7f: shift mismatch={shift_defect:.6f}, stretch trace mismatch={stretch_defect:.6f}; G4 S={np.trace(stress):.6f}, P7f K={Kexp:.6f}")
        # At k->0 all these continuum mismatches tend to zero in absolute units,
        # but massive per-species relative speed corrections are already known.
    # Compare same solver with the current chosen coefficient. Residuals are
    # diagnostic, not a proof of impossibility at arbitrary range.
    for R,variant,m in [(1,"sym",.3),(1,"nosym",.3),(2,"nosym",.3),(1,"sym",0.)]:
        ns=solve(path,m,.5,R,variant)
        res=ns["res"]
        print(f"r=0.5 m={m:.1f} R={R} {variant}: solve={ns['resid']:.6e} stop={res[1]} iterations={res[2]} normal_res={res[7]:.3e} cond_est={res[6]:.3e}")

    # Nonzero static, exactly conserved stress (local improvement of a scalar);
    # translation changes current even though the divergence is unchanged away from seam.
    x,y = np.indices((N,N))
    F = np.exp(-((x-5)**2+(y-5)**2)/4)
    P = stress_improvement(F)
    S = P[0,0]+P[1,1]
    _,w0,d0 = virial(P,(5.,5.))
    _,w1,d1 = virial(P,(7.,2.))
    oerr = maxabs((d0-d1)[core])
    wdiff = max(maxabs((a-b)[core]) for a,b in zip(w0,w1))
    print(f"static origin shift: max delta W={wdiff:.6f}, max interior delta div={oerr:.3e}")
    assert max(oerr,maxabs((d0-S)[core]))<1e-12 and wdiff>0

    # Radiation sphere, normalized radius/energy/δ: interior S=3p.
    R=1.; Erad=1.; Wwall=.75
    p=Erad/(4*np.pi*R**3)
    for s in [.5,2.]:
        metric_flux = -(2*Erad*s**3 if s<R else Erad+Wwall)/(4*np.pi*s*s)
        virial_flux = 2*p*s if s<R else 0.
        actual_flux = metric_flux+virial_flux
        target = 0. if s<R else -(Erad+Wwall)/(4*np.pi*s*s)
        print(f"shell r/R={s:g}: metric current={metric_flux:.6f}, correction={virial_flux:.6f}, total={actual_flux:.6f}")
        assert abs(actual_flux-target)<1e-12

    # Weak Newtonian hydrostatic sphere, energy/radius/c=1.
    # Gaussian quadrature integrates these polynomials exactly.
    nodes, weights = np.polynomial.legendre.leggauss(16)
    rad=(nodes+1)/2; dv=4*np.pi*rad**2*weights/2
    rho=3/(4*np.pi)
    for g in [.01,.001]:
        p=rho*g*(1-rad**2)/2
        dp=-rho*g*rad
        Nl=1-g*(3-rad**2)/2
        dN=g*rad
        S=3*p
        grav=np.sum(dv*rho*rad*dN)
        stress=np.sum(dv*S)
        div=np.sum(dv*(3*p+rad*dp))
        weighted=np.sum(dv*Nl*S)
        print(f"self-gravity g={g:g}: integrated S={stress:.6f}, force moment={grav:.6f}, integrated div(r p)={div:.3e}, required correction={2*stress:.6f}, lapse-weighted={2*weighted:.6f}")
        assert abs(stress-3*g/5)<1e-12 and abs(grav-stress)<1e-12 and abs(div)<1e-12
    print("All checks passed. These are conditional algebra/representation tests, not a simulation of CO's commitment dynamics.")


if __name__=="__main__":
    main()
