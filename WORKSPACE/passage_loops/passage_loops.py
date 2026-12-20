"""Loop tests. Run with Python 3 and NumPy, with assertions enabled."""
from pathlib import Path
import sys
import numpy as np
from numpy.linalg import norm, eigh, svd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"passage_modes"))
from passage_modes import I, X, Y, Z, E, A, B, link, contrast, read, equal, r

pi = np.pi
S = np.array([np.kron(I,s) for s in (X,Y,Z)])
T = [link(a) for a in A]
rng = np.random.default_rng(113)


def spin(theta, axis=0):
    return np.cos(theta/2)*E-1j*np.sin(theta/2)*S[axis]


def unitary(h,t):
    d,v = eigh(h)
    return (v*np.exp(-1j*t*d))@v.conj().T


def twisted_loop(theta):
    # Same directed square and turn as the previous control. Use a corner
    # immediately before the corner where the twisted link begins.
    tx,ty = T[:2]
    edges = [spin(theta)@tx,ty,tx.conj().T,ty.conj().T]
    for a,b in zip(edges,[tx,ty,tx.conj().T,ty.conj().T]):
        equal(read(a),read(b))
        equal(read(a.conj().T),read(b.conj().T))

    def pull(seq, v, add):
        for t in reversed(seq):
            l,_,h = svd(t)
            u = l@h
            q = contrast(read(t))
            v = u.conj().T@v@u
            v -= np.trace(q@v).real/2*q
            if add:
                v += q
        return v

    equal(pull(edges,0*E,True),0.)
    raw = E
    for t in edges:
        l,_,h = svd(t)
        raw = l@h@raw
    equal(raw,-spin(theta))
    seq = edges[-1:]+edges[:-1]
    qy = contrast(read(ty))
    for n in (1,2,4,8):
        d = norm(pull(n*seq,0*E,True))/2
        v = pull(n*seq,qy,False)
        dot = np.trace(qy@v).real/4
        s = np.trace(np.linalg.matrix_power(spin(theta),n)).real/4
        equal([d,dot,s],[2*abs(np.sin(n*theta/2)),np.cos(n*theta),np.cos(n*theta/2)])
        print(f"  {n} lap(s): sum length {d:.8f}, carried y overlap {dot:+.6f}, spin trace/4 {s:+.6f}")


def loop_readings():
    # Calibrated ideal SU(2) rotation with scalar phase, compared to identity.
    theta,phase = 1.2,.37
    def w(a): return np.exp(1j*phase)*spin(a)
    def tr(m): return np.trace(m)/4
    for n in range(1,17):
        equal(tr(np.linalg.matrix_power(w(theta),n)),tr(np.linalg.matrix_power(w(-theta),n)))
    c = tr(w(theta))
    d = tr(w(theta)@w(theta))
    equal(2*c*c-d,np.exp(2j*phase))
    equal(w(theta+2*pi)*(-1),w(theta))
    # Three connected loops based at the same site. Same scalar reference.
    U,V,W = [spin(a,i) for i,a in enumerate((.91,1.38,.72))]
    Vr = V.conj().T
    for a,b in ((U,V),(U,W),(V,W)):
        equal(tr(a@b),tr(a)*tr(b))
    equal(tr(V),tr(Vr))
    equal(tr(U@Vr),tr(U@V))
    equal(tr(Vr@W),tr(V@W))
    gap = abs(tr(U@V@W)-tr(U@Vr@W))
    assert gap>.15
    equal(tr(U@V@W)+tr(U@W@V),
          2*(tr(U)*tr(V@W)+tr(V)*tr(W@U)+tr(W)*tr(U@V))-4*tr(U)*tr(V)*tr(W))
    print(f"Ideal loops: +/- twist indistinguishable for 16 windings. Triple-order control gap {gap:.8f}")


def signal(M,rho):
    return np.trace(rho@M.conj().T@M).real


def phase_data(tx,ty,D,rho):
    m,n = ty@D@tx,tx@ty
    return np.array([signal(n+f*m,rho) for f in (1,1j,-1,-1j)])


def fringe(data):
    return (data[0]-data[2]+1j*(data[3]-data[1]))/4


def infer(data):
    # Two spin preparations, each mixed in the other two-state factor.
    # Divide by the untwisted overlap, not the visibility of a unitary arm.
    zp,zm = [fringe(d)/(-23/256) for d in data]
    return ((zp+zm)*E+(zp-zm)*S[0])/2


def step_block(m,D,axis,phase,t):
    # Exact exponential on the four selected sites. Sites 0,1,2,3 are
    # origin, +x, +other, +x+other. All absent boundary hops are cut.
    # Keep the 3D on-site Wilson term. The upper x link is the reference.
    H = np.kron(np.eye(4),(m+3*r)*B)
    for a,b,F in [(0,1,np.exp(1j*phase)*D@T[0]),(0,2,T[axis]),
                  (1,3,T[axis]),(2,3,T[0])]:
        H[4*b:4*b+4,4*a:4*a+4] = F
        H[4*a:4*a+4,4*b:4*b+4] = F.conj().T
    equal(H,H.conj().T)
    return unitary(H,t)[12:16,:4]


def coherent_square():
    tx,ty,tz = T
    inputs = [(E+s*S[0])/4 for s in (1,-1)]
    for u in inputs:
        equal(fringe(phase_data(tx,ty,E,u)),-23/256)
        equal(signal(tx@ty,u),25/256)
    nm, mis, nulls, other = [],[],[],[]
    for _ in range(48):
        theta,phase = rng.uniform(-pi,pi,2)
        D = np.exp(1j*phase)*spin(theta)
        alt = np.exp(1j*phase)*spin(-theta)
        equal(phase_data(tx,ty,D,E/4),phase_data(tx,ty,alt,E/4))
        data = [phase_data(tx,ty,D,p) for p in inputs]
        fit = infer(data)
        nm.append(norm(fit-D))
        # Held out a different loop sharing the same modified edge.
        rho = (E+.7*S[1]+.4*S[0])/4
        mis.append(max(abs(phase_data(tx,tz,D,rho)-phase_data(tx,tz,fit,rho))))
        for m in (.05,.37,.71):
            a = step_block(m,D,2,.59,.7)
            b = step_block(m,fit,2,.59,.7)
            other.append(abs(signal(a,rho)-signal(b,rho)))
        # Different coupling on the second carrier, identical local weights.
        wrong = step_block(.37,alt,2,.59,.7)
        nulls.append(abs(signal(wrong,rho)-signal(step_block(.37,fit,2,.59,.7),rho)))
    print(f"48 phase and spin fits, max matrix error {max(nm):.2e}, other plane error {max(mis):.2e}")
    print(f"144 finite-time held-out checks, max probability error {max(other):.2e}, "
          f"carrier-dependent reversal max mismatch {max(nulls):.8f}")
    assert max(nm+mis+other)<1.e-11 and max(nulls)>1.e-4
    # Detect the limit of the shortest-path formula, scaling M by -2/t^2.
    D = np.exp(.43j)*spin(pi/2)
    errors = []
    for t in (.8,.4,.2,.1,.05):
        data = [[signal((-2/t**2)*step_block(.37,D,1,u,t),p)
                 for u in (0,pi/2,pi,3*pi/2)] for p in inputs]
        errors.append(norm(infer(data)-D))
    print("Using leading inversion directly on finite times .8 to .05, errors",np.round(errors,7))
    assert all(a>b for a,b in zip(errors,errors[1:]))


def finite_data(angles,t=.65,m=.23):
    # Angles are the two (scalar phase +/- half spin angle) eigenphases.
    a,b = angles
    D = np.exp(.5j*(a+b))*spin(b-a)
    return np.array([[signal((-2/t**2)*step_block(m,D,1,k*pi/2,t), (E+s*S[0])/4)
                      for k in range(4)] for s in (1,-1)])


def finite_inverse():
    errors, predictions, noise = [],[],[]
    for _ in range(20):
        hidden = rng.uniform(-pi,pi,2)
        data = finite_data(hidden)
        # Spatial reflection in the square plane reverses the axial twist.
        equal(data.mean(axis=0),finite_data(hidden[::-1]).mean(axis=0))
        for noisy in (False,True):
            y = data.copy()
            if noisy:
                y += 1.e-4*rng.normal(size=y.shape)
            x = np.angle([fringe(row)/(-23/256) for row in y])
            for _ in range(6):
                v = finite_data(x)
                J = np.stack([((finite_data(x+d)-finite_data(x-d))/2.e-5).ravel()
                              for d in np.eye(2)*1.e-5],axis=1)
                assert np.linalg.matrix_rank(J)==2
                x += np.linalg.lstsq(J,(y-v).ravel(),rcond=None)[0]
            err = max(abs(np.exp(1j*x)-np.exp(1j*hidden)))
            if noisy:
                noise.append(err)
                continue
            errors.append(err)
            def predict(a):
                D = np.exp(.5j*sum(a))*spin(a[1]-a[0])
                return signal(step_block(.47,D,2,.35,.9),(E+.8*S[0])/4)
            predictions.append(abs(predict(x)-predict(hidden)))
    print(f"Finite-time inversion, 20 cases, max eigenphase chord {max(errors):.2e}, "
          f"held-out probability error {max(predictions):.2e}, noisy max chord {max(noise):.6f}")
    assert max(errors+predictions)<1.e-9 and max(noise)<.02


def gravity():
    # Static P7f slice. Isotropic radius R, a=GM/(2c^2), h=psi^2.
    a = 3.
    def background(R):
        w = a/R
        return (1-w)/(1+w),(1+w)**2

    def local(R,m,anomaly=0.):
        N,h = background(R)
        return B*(m*(1+anomaly)*N+3*r*N/h)

    def extract(R):
        def reading(m):
            return np.trace(B@local(R,m)).real/4
        v = reading(0.)/(3*r)
        N = (reading(.2)-reading(0.))/.2
        return N,N/v

    for R in (21.,9.):
        N,h = extract(R)
        equal([N,h],background(R))
        def circumradius(x):
            return x*extract(x)[1]
        ds = .001
        slope = (circumradius(R+ds)-circumradius(R-ds))/(2*ds*h)
        theta = 2*pi*(1-slope)
        equal(theta,2*pi*(1-N),2.e-8)
        equal(local(R,.6),B*(.6*N+3*r*N/h))
        # A different massive clock response at identical hopping strengths.
        mismatch = norm(local(R,.6,.01)-local(R,.6))/2
        equal(mismatch,.006*N)
        print(f"Isotropic R/a={R/a:g}, N={N:.3f}, circumference slope {slope:.9f}, "
              f"metric rotation {np.degrees(theta):.6f} degrees, 1% mass control {mismatch:.6f}")

        # Independent conditional Maxwell check on a local frozen patch.
        # In metric vacuum D=(h/N)E, H=(N/h)B. For one transverse pair,
        # the absolute characteristic speed is the positive eigenvalue.
        n0,h0 = background(R)
        def light(index):
            return eigh(np.array([[0.,1/index],[1/index,0.]]))[0][-1]
        v = light(h0/n0)
        equal(v,N/h)
        equal(light((1.1*h0)/(1.1*n0)),v)
        equal(abs(light(1.01*h0/n0)/v-1.),1/101)
        # Frozen massless C6 symbol at small k on an axis.
        def energy(k):
            symbol = (N/h)*(np.sin(k)*A[0]+r*(1-np.cos(k))*B)
            return eigh(symbol)[0][-1]
        equal(energy(.00001)/.00001,v,1.e-8)
        print(f"  Maxwell comparator and limiting massless C6 speed {v:.9f}. "
              f"At pi/4, C6 phase speed {energy(pi/4)/(pi/4):.9f}")
    # Static conformally spatial background: all scalar link rescalings
    # leave the normalized contrasts and the polar factors unchanged.
    for d in range(3):
        for R in (9.,21.,40.):
            N,h = background(R)
            n,g = background(R+1)
            t = T[d]*(N/h+n/g)/2
            equal(contrast(read(t)),contrast(read(T[d])))
            x,_,y = svd(t)
            equal(x@y,-1j*A[d])
    # P7f spin term sampled on a centered patch. b = Omega cross x.
    omega = .11
    def shift(y,z):
        return np.array([0.,-omega*z,omega*y])
    curl_x = (shift(1,0)[2]-shift(-1,0)[2]-shift(0,1)[1]+shift(0,-1)[1])/2
    for t in (.2,1.,3.):
        equal(unitary(curl_x*S[0]/4,t),spin(omega*t))
    print("Static normalized links unchanged. Isolated P7f curl precession rate",curl_x/2)


if __name__=="__main__":
    for angle in (pi/2,pi):
        print(f"Twist {angle*180/pi:g} degrees")
        twisted_loop(angle)
    loop_readings()
    coherent_square()
    finite_inverse()
    gravity()
    print("All assertions passed. Constructed examples and operator checks only.")
