"""Checks for the conditional momentum and displacement analysis.

Run from the repository root with NumPy and SciPy:
OPENBLAS_NUM_THREADS=1 python WORKSPACE/displacement_momentum/displacement_momentum.py
"""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relation_variation"))
from relation_variation import analytic, hsymbol, spinors
from three_d_checks import SIGMA

M, R = .3, .5
I = np.eye(4, dtype=complex)
norm = np.linalg.norm


def current(k, m=M):
    mass = m + R*np.sum(1-np.cos(k))
    return np.sin(k)*(np.cos(k)+R*mass)


def ward_tests():
    """Separate conserved currents, a common shift, and symmetric stress."""
    rng = np.random.default_rng(119)
    defects = np.zeros(5)
    stress_skew = shared = 0.
    for _ in range(60):
        ko, ki = rng.uniform(-np.pi, np.pi, (2, 3))
        ho, hi = hsymbol(ko, M, R), hsymbol(ki, M, R)
        d = 2*np.sin((ko-ki)/2)
        E, J, P, A, _ = analytic(ko, ki, M, R)
        dp = lambda X: ho @ X - X @ hi
        div = lambda Y: sum(d[j]*Y[j] for j in range(3))
        f = np.sin((ko+ki)/2)
        tilt = sum(d[i]*f[i] for i in range(3))
        defects[0] = max(defects[0], norm(dp(E) - div(J)))
        shared = max(shared, norm(dp(E)-tilt*I))
        for i in range(3):
            s = [f[i]*a for a in A]
            defects[1] = max(defects[1], norm(dp(f[i]*I)-div(s)))
            defects[2] = max(defects[2], norm(dp(J[i]/(1+R*M)) -
                        div([P[i,j]/(1+R*M) for j in range(3)])))
            for j in range(3):
                stress_skew = max(stress_skew, norm(s[j]-f[j]*A[i]))
                defects[3] = max(defects[3], norm(P[i,j]-P[j,i]))
        u, e = spinors(ki, M, R)
        _, J0, P0, A0, _ = analytic(ki, ki, M, R)
        for i in range(3):
            defects[4] = max(defects[4], norm(J0[i]-current(ki)[i]*I))
            for j in range(3):
                expected = current(ki)[i]*current(ki)[j]/e*np.eye(2)
                assert norm(u.conj().T@P0[i,j]@u-expected) < 1e-12
                assert norm(u.conj().T@A0[j]@u-current(ki)[j]/e*np.eye(2)) < 1e-12
    assert max(defects) < 1e-11 and min(stress_skew, shared) > .01
    print("60 random pairs, full 4-component operator norms")
    print("  energy, sine momentum, rescaled momentum, symmetric stress, uniform current")
    print("  " + ", ".join(f"{x:.3e}" for x in defects))
    print(f"  sine stress skew={stress_skew:.8f}, sine in common-shift energy equation={shared:.8f}")


def shell_checks():
    """Check elastic kinematics, clock invertibility and incompatible stress ratios."""
    print("Elastic pairs and projected clock")
    ks = [np.array([.19, .37, z]) for z in [.11, .61]]
    for mode in ["mirror", "swap"]:
        jumps = []
        for u in np.linspace(.11, .72, 19):
            if mode == "mirror":
                ko, ki = np.array([.12,u,.17]), np.array([-.12,u,.17])
            else:
                ko, ki = np.array([u+.12,u-.12,.17]), np.array([u-.12,u+.12,.17])
            a, ea = spinors(ko, M, R)
            b, eb = spinors(ki, M, R)
            E = analytic(ko, ki, M, R)[0]
            minimum = np.linalg.svd(a.conj().T @ E @ b, compute_uv=False)[-1]
            assert minimum > .01 and abs(ea-eb) < 1e-13
            df = lambda k: np.array([k[0], np.sin(k[0]), current(k)[0]/(1+R*M)])
            jumps.append([minimum, *(df(ko)-df(ki))])
        spread = np.ptp(np.array(jumps)[:, 1:], axis=0)
        print(f"  {mode}, min clock singular value={min(x[0] for x in jumps):.9f}, "
              f"jump spreads k, sin, normalized J={','.join(f'{x:.9f}' for x in spread)}")
        assert spread[0] < 1e-12 and spread[2] > 1e-4
        if mode == "swap":
            assert spread[1] > 1e-4
    # Momentum parallel to velocity forces p_x/p_y to take both ratios.
    rows = []
    for k in ks:
        x, y, _ = current(k)
        rows.append([y, -x])
        print(f"  k={k}, required p_x/p_y={x/y:.12f}")
    singular = np.linalg.svd(rows, compute_uv=False)
    print(f"  minimum singular value of two stress constraints={singular[-1]:.9g}")
    assert singular[-1] > 1e-6


def translations():
    """Uniform translations on an odd ring, with transverse momenta held zero."""
    n = 65
    k = 2*np.pi*np.fft.fftfreq(n)
    c = np.array([current(np.array([x,0.,0.]))[0] for x in k])
    shift = np.roll(np.eye(n), 1, axis=0)
    fourier = np.exp(-1j*np.outer(k,np.arange(n)))/np.sqrt(n)
    def op(w):
        return fourier.conj().T @ np.diag(w) @ fourier
    print("65-site ring, unit displacement")
    for label, p in [("k", k), ("sin", np.sin(k)), ("J", c), ("J/(1+rm)", c/(1+R*M))]:
        U = op(np.exp(-1j*p))
        distance = norm(U-shift)/np.sqrt(n)
        impulse = abs(U[1,0])**2
        print(f"  {label}: rms column error={distance:.9g}, probability at next site={impulse:.9f}")
        if label == "k":
            assert distance < 1e-12
        else:
            assert distance > .1
    # Principal generator with eigenvalue k, versus local sine on same sites.
    for j in [1,2,8,16,32]:
        exact = np.pi/(n*np.sin(np.pi*j/n))
        val = abs(op(k)[j,0])
        print(f"  |K[{j},0]|={val:.9f}, |sin[{j},0]|={abs(op(np.sin(k))[j,0]):.2e}")
        assert abs(val-exact) < 2e-13
    ki, q = np.pi-.1, .2
    ko = (ki+q+np.pi)%(2*np.pi)-np.pi
    print(f"  zone crossing, q={q}, principal jump={ko-ki:.10f}, integer phase defect="
          f"{abs(np.exp(-1j*(ko-ki))-np.exp(-1j*q)):.2e}")
    assert abs(ko-ki-q+2*np.pi) < 1e-12


def gauge_test():
    """Two choices of basis along the same nonuniform closed relabeling path."""
    n = 9
    k = np.zeros((n,3))
    k[:,0] = np.fft.fftfreq(n)*2*np.pi
    H = np.zeros((4*n,4*n),complex)
    J = np.zeros_like(H)
    F = np.zeros_like(H)
    V = np.zeros_like(H)
    def block(i):
        return slice(i*4, i*4+4)
    # Link-centered displacement and velocity quadratures. The physical field
    # retained in the fixed-label description is an independent lapse wave.
    for a, ko in enumerate(k):
        H[block(a),block(a)] = hsymbol(ko,M,R)
        for b, ki in enumerate(k):
            E, flux, _, _, _ = analytic(ko,ki,M,R)
            q = ko[0]-ki[0]
            nodes = np.arange(n)
            u = np.cos(2*np.pi*(nodes+.5)/n)
            coeff = np.mean(u*np.exp(-1j*q*(nodes+.5)))
            J[block(a),block(b)] = flux[0]*coeff
            F[block(a),block(b)] = I*np.sin((ko[0]+ki[0])/2)*coeff
            V[block(a),block(b)] = E*np.mean(np.sin(4*np.pi*nodes/n)*np.exp(-1j*q*nodes))
    for x in [H,J,F,V]:
        assert norm(x-x.conj().T) < 1e-11
    H = H+.13*V
    # Independent unitary propagator integration in three different bases.
    from scipy.integrate import solve_ivp
    rng = np.random.default_rng(129)
    psi = rng.normal(size=len(H))+1j*rng.normal(size=len(H))
    psi /= norm(psi)
    finish = 1.1
    baseline = expm(-1j*finish*H)@psi
    print("Explicit displacement variable, closed path in a fixed physical lapse wave")
    for label, G in [("zero", 0*J), ("sine", F), ("energy current", J)]:
        def ham(t):
            a = .21*np.sin(2*np.pi*t/finish)
            da = .21*2*np.pi/finish*np.cos(2*np.pi*t/finish)
            U = expm(-1j*a*G)
            return U@H@U.conj().T + da*G
        def rhs(t, v):
            return -1j*ham(t)@v
        sol = solve_ivp(rhs, (0, finish), psi, method="DOP853", rtol=1e-11, atol=2e-13)
        assert sol.success
        delta = norm(sol.y[:,-1]-baseline)
        change = norm(ham(0)-H)
        print(f"  {label}: endpoint difference={delta:.3e}, initial generator change={change:.8f}")
        assert delta < 1e-9
    assert norm(J-F) > .1


def pair_test():
    """A translation-invariant contact interaction between distinguishable copies.

    Remove the common volume factor 1/N^3 and the coupling strength. All
    four legs are positive-energy states on the same periodic C6 cube.
    """
    def compare(label, n, ki, ko):
        ki, ko = np.array(ki)*2*np.pi/n, np.array(ko)*2*np.pi/n
        overlap = np.eye(1)
        for a, b in zip(ki, ko):
            u, e = spinors(a, M, R)
            v, f = spinors(b, M, R)
            assert abs(e-f) < 1e-13
            overlap = np.kron(overlap, v.conj().T @ u)
        amplitude = np.linalg.svd(overlap, compute_uv=False)[0]
        def charge(k):
            return np.array([k[0], np.sin(k[0]), current(k)[0]])
        jumps = sum(map(charge, ko))-sum(map(charge, ki))
        phase = norm(np.exp(1j*np.sum(ko-ki,axis=0))-1)
        assert phase < 1e-12 and amplitude > .1 and min(abs(jumps[1:])) > 1e-9
        print(f"  {label}, N={n}: phase error={phase:.2e}, max spin overlap={amplitude:.8f}, "
              f"jumps k,sin,J={','.join(f'{x:.9g}' for x in jumps)}")
        return jumps
    print("Two distinguishable C6 copies, illustrative contact interaction")
    for n in [32, 64, 128, 256, 512]:
        jumps = compare("swap", n, [[1,4,0],[5,2,0]], [[4,1,0],[2,5,0]])
        assert abs(jumps[0]) < 1e-12
    jumps = compare("zone transfer", 32, [[8,1,0],[8,2,0]], [[-8,1,0],[-8,2,0]])
    assert abs(jumps[0]+2*np.pi) < 1e-12


def loop_test():
    """Gradient perturbation of a common drift on a periodic cube.

    Use a forward difference on links and the mean of the two adjacent
    links at the site for P7f. The site curl uses centered differences.
    """
    print("Unit Fourier coefficient of clock gradient, cyclic elastic pair")
    for n in [32,64,128,256,512]:
        h = 2*np.pi/n
        ki, ko = h*np.array([0.,1.,2.]), h*np.array([1.,2.,0.])
        q = ko-ki
        d = 2*np.sin(q/2)
        site = d*np.cos(q/2)
        assert norm(np.cross(np.sin(q), site)) < 1e-14
        # Explicit plaquette and winding checks for a complex mode. The
        # physical real perturbation includes its complex conjugate.
        step = np.exp(1j*q) - 1
        circulation = np.max(abs(np.outer(step, step) -
                                np.outer(step, step).T))
        winding = np.max(abs(step*np.exp(1j*np.outer(np.arange(n), q)).sum(axis=0)))
        assert circulation < 1e-12 and winding < 1e-12
        drift = site @ (np.sin(ko)+np.sin(ki))/2
        predicted = np.sin(h)**2*(1-np.cos(h))*(1+2*np.cos(h))
        assert abs(drift-predicted) < 1e-15 and drift > 0
        for m in [0.,.01,.3]:
            u, eo = spinors(ko,m,R)
            v, ei = spinors(ki,m,R)
            E,J,*_ = analytic(ko,ki,m,R)
            g4 = sum(d[j]*J[j] for j in range(3))
            clock = hsymbol(ko,m,R)@E-E@hsymbol(ki,m,R)
            assert abs(eo-ei) < 1e-13 and norm(g4-clock) < 1e-12
            amp = np.linalg.svd(u.conj().T@(1j*drift*I)@v, compute_uv=False)[0]
            assert amp > .25*drift and norm(u.conj().T@g4@v) < 1e-12
            if n == 32:
                print(f"  m={m:.2f}, N=32: P7f elastic amplitude={amp:.9g}, "
                      f"G4 norm={norm(u.conj().T@g4@v):.2e}")
        # For m=.3 the projected spin and identity matrices are independent.
        proj = np.column_stack([(u.conj().T@mat@v).ravel() for mat in [I,*SIGMA]])
        spin_min = np.linalg.svd(proj, compute_uv=False)[-1]
        assert spin_min > .1
        # Direct map arbitrary complex site shift to the projected vertex.
        basis = np.eye(3)
        curl = np.column_stack([np.cross(np.sin(q), b) for b in basis])
        response = proj @ np.vstack([(np.sin(ko)+np.sin(ki))/2, 1j*curl/4])
        site_min = np.linalg.svd(response, compute_uv=False)[-1]
        assert site_min > 1e-10
        print(f"  m=.30, min singular values spin={spin_min:.8g}, site shift={site_min:.8g}")
        print(f"  N={n}, drift={drift:.9g}, drift/h^4={drift/h**4:.8f}, "
              f"winding error={winding:.2e}")
    # A transposition, in contrast to an axis cycle, cancels by pairing.
    assert abs(np.sin(ki[[1,0,2]]-ki) @ (np.sin(ki)+np.sin(ki[[1,0,2]]))) < 1e-14
    print("Unit uniform shift along x, k_x=2pi/64 (energy derivative)")
    for m in [0.,.01,.3]:
        k = np.array([2*np.pi/64,0.,0.])
        print(f"  m={m:.2f}, P7f={np.sin(k[0]):.9g}, G4={current(k,m)[0]:.9g}")


def scaling():
    print("k=h*(1,2,3), m=.3, stress skew for p=k")
    for h in [.08,.04,.02,.01,.005]:
        k = h*np.array([1.,2.,3.])
        C = current(k)
        skew = (k[0]*C[1]-k[1]*C[0])/(1+R*M)
        print(f"  h={h:.3f}, skew={skew:.9g}, skew/h^4={skew/h**4:.8f}")
    coeff = -(1+3/(1+R*M))
    assert abs(skew/h**4-coeff) < .001
    print("Small-k current slope before and after separate mass normalizations")
    for m in [0.,.01,.3]:
        k = np.array([1e-5,0.,0.])
        c = current(k,m)[0]/k[0]
        print(f"  m={m:.2f}, J/k={c:.10f}, normalized={c/(1+R*m):.10f}")
        assert abs(c-1-R*m) < 1e-9


if __name__ == "__main__":
    ward_tests()
    shell_checks()
    translations()
    gauge_test()
    pair_test()
    loop_test()
    scaling()
    print("All assertions passed.")
