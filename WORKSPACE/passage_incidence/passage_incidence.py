"""Conditional passage reconstruction. No grid and no external data.
Run: python WORKSPACE/passage_incidence/passage_incidence.py
"""
from itertools import combinations, permutations
import numpy as np

norm = np.linalg.norm
rng = np.random.default_rng(42)
I = np.eye(2, dtype=complex)
S = np.array([I, [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
# Five distinct tags for reconstruction and an independent sixth for prediction.
Z = np.array([[1, 0], [1, 1], [1, 1j], [1, 2+3j], [1, -2+1j], [2, 3-1j]],complex)
D0 = np.array([[3, 1-1j], [1+1j, 2]], complex)


def unit(z):
    return z / norm(z, axis=-1, keepdims=True)


def perp(z):
    return np.conj(np.stack([-z[..., 1], z[..., 0]], axis=-1))


def outer(z):
    return z[..., :, None] * z[..., None, :].conj()


def apply(H,z):
    return z @ H.T


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]


def ray_err(a,b):
    return abs(wedge(unit(a),unit(b)))


def fringe(z):
    """Two blocked routes and two phase settings in the same local convention."""
    a,b=z.T
    return np.stack([abs(a)**2, abs(b)**2, abs(a+b)**2, abs(a+1j*b)**2],axis=1)


def decode(data):
    out=[]
    for A,B,C,F in data:
        x,y=C-A-B,A+B-F
        rho=.5*((A+B)*I+x*S[1]+y*S[2]+(A-B)*S[3])
        eig,U=np.linalg.eigh(rho)
        assert eig[1]>0 and abs(eig[0])<1e-11*eig[1]
        out.append(U[:,1])
    return np.array(out)


def cone():
    z=unit(Z)
    rays=decode(fringe(z))
    err=max(ray_err(a,b) for a,b in zip(z,rays))
    assert err<1e-12
    print(f"Fringes to complex directions, maximum projective error={err:.3e}")
    test=unit(np.array([[1,1j],[1,-1j]]))
    data=fringe(test)
    assert np.allclose(data[0,:3],data[1,:3])
    assert abs(np.vdot(test[0],test[1]))<1e-12
    print("  Same blocked intensities and zero-phase reading, opposite quadratures:",
          np.round(data,5).tolist())
    # Same three alternatives, two groupings, identical output and trace.
    left,right=np.array([[1+1j,1],[1,1+1j]])/3
    assert np.isclose(norm(left),norm(right)) and np.isclose(sum(left),sum(right))
    assert ray_err(left,right)>.7
    print(f"  Regroup three alternatives: same final weight {abs(sum(left))**2:.6f}, "
          f"same trace {norm(left)**2:.6f}, different directions (error {ray_err(left,right):.6f})")
    # Keep three reference directions fixed. A common projective basis
    # change cannot alter the absolute cross ratio.
    ratios=[]
    for last in (left,right):
        u,v=fraction(np.vstack([Z[:3],last]),3)
        ratios.append(abs(u/v)**2)
    assert np.allclose(ratios,[5,1])
    print(f"  Same three reference directions: four-route ratios {ratios[0]:.6f}, {ratios[1]:.6f}")
    # Averaging incoherently over an unknown relative phase.
    mixed=sum(outer(test))/2
    assert np.allclose(mixed,I/2)
    print(f"  Equal incoherent mixture has 4 det(rho)={4*np.linalg.det(mixed).real:.6f}")
    # A common change of spinor frame preserves the determinant for det G = 1.
    L=np.diag([2.,.5])
    assert abs(np.linalg.det(L@mixed@L.conj().T)-np.linalg.det(mixed))<1e-12
    print(f"  det-one change diag(2,1/2) sends trace 1 to {np.trace(L@mixed@L.conj().T).real:g}")
    # A pair of independent tags defines a timelike sum. The result depends on
    # the angular overlap, not just the equal weights.
    for a,b in combinations(z,2):
        assert abs(np.linalg.det(outer(a)+outer(b))-abs(wedge(a,b))**2)<1e-12


def fraction(z,j):
    """Homogeneous numerator and denominator, avoiding any affine division."""
    a,b,c,d=z[0],z[1],z[2],z[j]
    return np.array([wedge(a,b)*wedge(c,d),wedge(a,c)*wedge(b,d)])


def mismatch(z,w):
    return max([0.]+[ray_err(fraction(z,j).conj(),fraction(w,j))
                      for j in range(3,len(z))])


def exact(z,w):
    # Inputs here are small Gaussian integers. These products and differences
    # are represented exactly in binary64, with no division.
    return all(wedge(fraction(z,j).conj(),fraction(w,j))==0 for j in range(3,len(z)))


def search(z,w):
    return sorted((mismatch(z,w[list(p)]),p) for p in permutations(range(len(z))))


def match_tests():
    w0=apply(D0,perp(Z))
    print("Unlabeled endpoint lists, unknown relative projective frames")
    for n,expected in [(3,6),(4,4),(5,1),(6,1)]:
        z,w=Z[:n],w0[:n]
        count=sum(exact(z,w[list(p)]) for p in permutations(range(n)))
        print(f"  {n} routes: {count} compatible permutations (exact test)")
        assert count==expected
    # The reconstruction below receives readings, not spinors or geometry.
    n=5
    ra=unit(Z[:n])*np.array([.23,.2,.25,.28,.26])[:,None]
    rb=unit(w0[:n])*np.array([.29,.21,.27,.18,.24])[:,None]
    order=np.array([2,4,1,0,3])
    a,b=fringe(ra),fringe(rb[order])
    z,w=decode(a),decode(b)
    scores=search(z,w)
    best=scores[0][1]
    assert np.array_equal(order[list(best)],np.arange(n))
    assert scores[0][0]<1e-12 and scores[1][0]>.001
    print(f"  From 4 readings per direction: mapping={best}, residual={scores[0][0]:.3e}, runner-up={scores[1][0]:.8f}")
    # Independent common frame changes, arbitrary ray phases/weights.
    for _ in range(20):
        def scramble(tags):
            L=I+.35*(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
            gain=np.exp(rng.normal(size=n)*.5+1j*rng.uniform(-3,3,n))
            return decode(fringe(apply(L,tags)*gain[:,None]))
        assert mismatch(scramble(z),scramble(w[list(best)]))<1e-10
    # Every direction stays coherent and all blocked intensities are unchanged.
    bad=rb.copy()
    bad[4,1]*=1j
    assert np.allclose(fringe(rb)[:,:2],fringe(bad)[:,:2])
    score=search(z,decode(fringe(bad)))
    print(f"  One relative phase shifted by pi/2: best residual={score[0][0]:.8f}, exact matches=0")
    assert score[0][0]>1e-4
    sym=np.column_stack([np.ones(5),np.exp(2j*np.pi*np.arange(5)/5)])
    hits=sum(x<1e-10 for x,_ in search(sym,perp(sym)))
    print(f"  Symmetric five-ray control: {hits} matches")
    assert hits==10
    return z,w[list(best)]


def solve_D(z,w):
    # Necessary linear condition w_i wedge D z_i^perp=0. No endpoint positions.
    rows=np.array([[wedge(b,H@perp(a)) for H in S] for a,b in zip(z,w)])
    _,sing,Vh=np.linalg.svd(np.vstack([rows.real,rows.imag]),full_matrices=True)
    D=sum(h*M for h,M in zip(Vh[-1],S))
    if np.trace(D).real<0:
        D=-D
    return D/np.trace(D).real,sing


def relays(D,z):
    inv=np.linalg.inv(D)
    return np.array([outer(a)/np.vdot(a,inv@a).real for a in z])


def interval(X):
    return np.linalg.det(X).real


def reconstruction(z,w):
    print("Calibrated common two-component frame, trace convention Tr D=1")
    D,s=solve_D(z[:3],w[:3])
    assert s[-2]>.01 and s[-1]<1e-12 and min(np.linalg.eigvalsh(D))>0
    error=norm(D-D0/np.trace(D0))
    remaining=max(ray_err(D@perp(a),b) for a,b in zip(z[3:],w[3:]))
    print(f"  Fit first 3 matched pairs: D error={error:.3e}, last 2 direction errors <= {remaining:.3e}")
    assert max(error,remaining)<1e-12
    X=relays(D,z)
    ev=[np.linalg.eigvalsh(Y) for Y in [*X,*(D-X)]]
    null=max(abs(y[0]) for y in ev)
    assert null<1e-12 and min(y[1] for y in ev)>0
    assert max(norm((D-x)/np.trace(D-x)-outer(b)) for x,b in zip(X,w))<1e-12
    assert all(interval(a-b)<0 for a,b in combinations(X,2))
    print(f"  10 forward null legs, max small eigenvalue magnitude={null:.3e}, endpoint det={interval(D):.8f}")
    # Negative control: data coherent, cross ratios consistent, but a common
    # positive displacement cannot implement this rotation in the fixed frame.
    moved=apply(np.diag([1j,-1j]),w)
    _,sm=solve_D(z,moved)
    print(f"  Rotate receiving frame alone: cross error={mismatch(z,moved):.3e}, fixed-frame least singular value={sm[-1]:.6f}")
    assert mismatch(z,moved)<1e-12 and sm[-1]>1e-4
    # Unknown relative frame makes even more than scale ambiguous.
    alt=I/2
    other=relays(alt,z)
    def ratio(points):
        return interval(points[0]-points[1])/interval(points[0]-points[3])
    same=max(ray_err(D@np.linalg.inv(alt)@alt@perp(a),b) for a,b in zip(z,w))
    print(f"  Two fits with independent frames: squared separation ratios={ratio(X):.9f},{ratio(other):.9f}, endpoint data errors <= {same:.2e}")
    assert abs(ratio(X)-ratio(other))>.01 and same<1e-12
    # This ratio DOES survive an unknown projective frame at the receiver.
    def invariant(points):
        def s(i,j):
            return -interval(points[i]-points[j])
        return s(0,1)*s(2,3)/(s(0,2)*s(1,3))
    u,v=fraction(z,3)
    target=abs(u/v)**2
    assert max(abs(invariant(P)-target) for P in (X,other))<1e-12
    print(f"  Four-relay ratio: fits {invariant(X):.9f}, {invariant(other):.9f}, fringe prediction {target:.9f}")
    # A global change of spinor frame maps the reconstructed events by congruence.
    L=np.array([[1.2,.3j],[.25,1.]])
    D2,s2=solve_D(apply(L,z),apply(L,w))
    norm2=np.trace(L@D@L.conj().T).real
    assert norm(D2-L@D@L.conj().T/norm2)<1e-12
    assert norm(relays(D2,apply(L,z))-L@X@L.conj().T/norm2)<1e-12
    return D,X


def meet(ray1,ray2):
    # Convention: a ray tag (xi,mu) obeys X xi=mu, xi in kernel of direction.
    a,b=ray1
    c,d=ray2
    left=np.column_stack([a,c])
    if abs(np.linalg.det(left))<1e-10:
        return None
    X=np.column_stack([b,d])@np.linalg.inv(left)
    if norm(X-X.conj().T)>1e-9:
        return None
    return (X+X.conj().T)/2


def cliques(n,edges):
    # Deliberately small test. Only binary meetings, no locations or directions.
    out=[]
    for size in range(n,1,-1):
        for group in combinations(range(n),size):
            if any(set(group)<=other for other in out):
                continue
            if all(pair in edges for pair in combinations(group,2)):
                out.append(set(group))
    return out


def incidence(z,w,D,X):
    zero=0*D
    rays=[]
    for a,b in zip(z,w):
        rays.extend([(perp(a),zero@perp(a)),(perp(b),D@perp(b))])
    labels=rng.permutation(len(rays))
    origin=np.array([[1,.2j],[-.2j,-.8]],complex)
    # Translation of all reference events and independent complex rescaling.
    tags=[]
    for j in labels:
        u,v=rays[j]
        s=(1+rng.random())*np.exp(1j*rng.uniform(-3,3))
        tags.append((s*u,s*(v+origin@u)))
    meets={}
    for a,b in combinations(range(len(tags)),2):
        y=meet(tags[a],tags[b])
        if y is not None:
            meets[a,b]=y
    groups=cliques(len(tags),set(meets))
    recovered=[]
    for group in groups:
        points=np.array([meets[p] for p in combinations(sorted(group),2)])
        assert norm(points-points[0])<1e-10
        recovered.append(points[0]-origin)
    expected=[zero,D,*X]
    err=max(min(norm(x-y) for y in recovered) for x in expected)
    print(f"Shuffled affine null lines: {len(tags)} rays, {len(meets)} intersecting pairs, "
          f"{len(groups)} geometric events, multiplicities={sorted(map(len,groups))}, error={err:.2e}")
    assert len(meets)==25 and len(groups)==7 and err<1e-11
    # One missed pair from a five-ray pencil splits the recovered event.
    damaged=set(meets)
    damaged.remove(tuple(sorted(groups[0])[:2]))
    damaged_groups=cliques(len(tags),damaged)
    print(f"  One missing pair at a five-line meeting gives {len(damaged_groups)} candidates")
    assert len(damaged_groups)==8
    # The same directions can be translated separately, changing incidence.
    shifted=[(u,v+(rng.normal(size=4)@S.reshape(4,4)).reshape(2,2)@u)
             for u,v in tags]
    count=sum(meet(a,b) is not None for a,b in combinations(shifted,2))
    print(f"  Independently translate the same rays: {count} finite intersections")
    assert count==0
    # One isolated line leaves the entire affine parameter undetermined.
    assert norm(outer(z[0])@perp(z[0]))<1e-12


def independent_test(z,w):
    D,s=solve_D(z[:3],w[:3])
    z6=unit(Z[-1])
    prediction=unit(D@perp(z6))
    actual=decode(fringe(unit(np.array([D0@perp(Z[-1])]))))[0]
    err=ray_err(prediction,actual)
    print(f"Sixth route excluded from five-route matching and fit: prediction error={err:.3e}")
    assert err<1e-11
    # A direct shared-frame fit to the matched first three; generate new
    # coherent input/output tags without noise.
    errors=[]
    for _ in range(50):
        L=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        D=L@L.conj().T+.5*I
        a=rng.normal(size=(6,2))+1j*rng.normal(size=(6,2))
        b=apply(D,perp(a))
        x,y=decode(fringe(a)),decode(fringe(b))
        fit,s=solve_D(x[:3],y[:3])
        assert min(np.linalg.eigvalsh(fit))>0 and s[-2]>1e-6
        errors.extend([ray_err(fit@perp(u),v) for u,v in zip(x[3:],y[3:])])
    print(f"50 new synthetic networks with known pairings, 150 unused direction predictions, maximum error={max(errors):.3e}")
    assert max(errors)<1e-10


def support_check():
    # Axis sector k_y=k_z=0. Continuous-time, nearest-plaquette transverse
    # Maxwell example, and massless r=1/2 Wilson flow. This is a grid control.
    k=np.pi/4
    r=.5
    speed_em=np.cos(k/2)
    energy=np.hypot(np.sin(k),r*(1-np.cos(k)))
    speed_c6=(np.sin(k)*np.cos(k)+r**2*(1-np.cos(k))*np.sin(k))/energy
    assert 0<speed_c6<speed_em<1
    # Extreme Fourier coefficient of H^n. The opposite shift has the same norm.
    hop=S[1]/(2j)-r*S[3]/2
    assert np.allclose(hop@hop,(r*r-1)*I/4)
    for n in range(1,13):
        assert norm(np.linalg.matrix_power(hop,n))>0
    print(f"Grid control at pi/4: transverse Maxwell example v={speed_em:.8f}, massless C6 v={speed_c6:.8f}")
    print("  C6 outermost coefficient of H^n nonzero for n=1..12")


if __name__=="__main__":
    support_check()
    cone()
    z,w=match_tests()
    D,X=reconstruction(z,w)
    independent_test(z,w)
    incidence(z,w,D,X)
    print("All assertions passed. Conditional synthetic reconstruction only.")
