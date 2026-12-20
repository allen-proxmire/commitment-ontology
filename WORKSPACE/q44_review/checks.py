"""Link, weak field ordering, magnetic spectrum and vertex checks. Units h=1."""
import numpy as np
from numpy.linalg import norm,eigvalsh
from scipy.linalg import expm

X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
I = np.eye(2)
r = 4/9
rng = np.random.default_rng(462)


def adj(t):
    return t.conj().T


def check(a,b):
    np.testing.assert_allclose(a,b,atol=2e-12,rtol=2e-12)


def parts(t):
    return (t-adj(t))/(2j),np.eye(len(t))-(t+adj(t))/2


def links():
    n = 13
    t = np.diag(np.exp(1j*rng.normal(size=n)))@np.roll(np.eye(n),-1,axis=0)
    g = np.diag(np.exp(1j*rng.normal(size=n)))
    u = np.diag(.05*np.cos(2*np.pi*np.arange(n)/n))
    v = np.eye(n)+2*u
    s,l = parts(t)
    q = r/2*l@l
    check(q,r*(.75*np.eye(n)-(t+adj(t))/2+(t@t+adj(t@t))/8))
    check(q[0,2],r/8*t[0,1]*t[1,2])
    def orders(t,v):
        _,a = parts(t)
        return r/4*(v@a@a+a@a@v),r/2*a@v@a
    for a,b in zip(orders(t,v),orders(g@t@adj(g),v)):
        check(a,adj(a))
        check(b,g@a@adj(g))
    check(*orders(t,np.eye(n)))
    a,b = orders(t,v)
    check(a-b,r/4*(l@(l@v-v@l)-(l@v-v@l)@l))
    spec = max(abs(eigvalsh(a)-eigvalsh(b)))
    assert spec>1.e-6
    print("varying v max Wilson eigenvalue difference %.8g"%spec)
    # Test auxiliary block elimination at two energies.
    delta = 5.
    link = np.sqrt(delta*r/2)*np.kron(I,l)
    for z in (0.,.5):
        eff = link@np.kron(np.linalg.inv(z*I+delta*Z),np.eye(n))@adj(link)
        err = norm(eff-np.kron(Z,q))/norm(q)/np.sqrt(2)
        if not z:
            check(err,0.)
        else:
            assert err>.09
        print("auxiliary z/delta %.2f relative error %.6g"%(z/delta,err))
    # Spin-up to spin-up C6 term of H^2 has nonzero range-two coefficient.
    for model,w in (("C6",l/2),("Q44",q)):
        h = np.kron(X,s)+np.kron(Z,.2*np.eye(n)+w)
        vals = [abs(expm(-1j*dt*h)[0,2]) for dt in (.001,.0005)]
        print(model,"two-site amplitudes %.9g %.9g ratio %.8g"%(*vals,vals[0]/vals[1]))
        assert abs(vals[0]/vals[1]-(4 if model=='C6' else 2))<1.e-5


def joint():
    # Pointwise continuity for the charged one-particle Hamiltonian with
    # nonconstant lapse, stretch, shift and electrostatic potential.
    n = 13
    x = 2*np.pi*np.arange(n)/n
    u = .03*np.cos(x)
    v = np.diag(np.exp(-2*u))
    lapse = np.diag(np.exp(-u))
    shift = np.diag(.05*np.sin(x))
    pot = np.diag(.2*np.cos(2*x))
    psi = rng.normal(size=2*n)+1j*rng.normal(size=2*n)
    psi /= norm(psi)
    theta = rng.normal(size=n)
    def h(t,model):
        op = np.diag(np.exp(1j*t))@np.roll(np.eye(n),-1,axis=0)
        s,l = parts(op)
        w = l/2 if model=="C6" else r/2*l@l
        return (np.kron(X,(v@s+s@v)/2)+np.kron(Z,.4*lapse+(v@w+w@v)/2)
                +np.kron(I,pot+(shift@s+s@shift)/2))
    for model in ("C6","Q44"):
        dpsi = -1j*h(theta,model)@psi
        drho = 2*(psi.conj()*dpsi).reshape(2,n).real.sum(axis=0)
        eps = 1e-5
        current = np.array([np.vdot(psi,(h(theta+j,model)-h(theta-j,model))@psi).real
                            /(2*eps) for j in eps*np.eye(n)])
        error = max(abs(drho+current-np.roll(current,1)))
        print(model,"mixed background max continuity residual %.2e"%error)
        assert error<2e-10


def field(n,sign):
    x,y = np.indices((n,n)).reshape(2,-1)
    b = sign*2*np.pi/n**2
    tx,ty = (np.zeros((n*n,n*n),complex) for _ in range(2))
    tx[n*x+y,n*((x+1)%n)+y] = np.exp(-1j*b*n*y*(x==n-1))
    ty[n*x+y,n*x+(y+1)%n] = np.exp(1j*b*x)
    check(tx@ty,np.exp(1j*b)*ty@tx)
    sx,lx = parts(tx)
    sy,ly = parts(ty)
    m = .4
    out = []
    for w in ((lx+ly)/2,r*(lx@lx+ly@ly)/2):
        energies = []
        for spin in (-1,1):
            h = np.kron(X,sx)+spin*np.kron(Y,sy)+np.kron(Z,w+m*np.eye(n*n))
            e = eigvalsh(h)
            energies.append(e[e>0][0])
        out.append(energies)
    return np.array(out)


def magnetic():
    print("n model m*gap/B (min E-m)/B (min E-m)/B^2")
    for n in (10,14,20):
        energies = field(n,1)
        if n==10:
            check(energies,field(n,-1)[:,::-1])
        b = 2*np.pi/n**2
        for model,es in zip(("C6","Q44"),energies):
            gap = .4*np.ptp(es)/b
            slope = (min(es)-.4)/b
            print(n,model,"%.7f %.7f %.7f"%(gap,slope,slope/b))
            if n==20:
                assert abs(gap-1)<.08
                assert abs(slope-.25)<.01 if model=="C6" else abs(slope/b-1/12)<.01


def vertices():
    gamma = np.array([np.kron(Z,I)]+[np.kron(X,t) for t in (X,Y,Z)])
    unit = np.eye(4)
    def D(p):
        q = p[1:]
        return 1j*np.einsum("i,ijk->jk",np.r_[p[0],np.sin(q)],gamma)+r/2*sum((1-np.cos(q))**2)*unit
    for _ in range(40):
        p,k = rng.normal(size=(2,4))
        a = p[1:]+k[1:]/2
        c = np.cos(a)
        s = r*np.sin(a)-r/2*np.cos(k[1:]/2)*np.sin(2*a)
        vs = np.array([1j*gamma[0]]+[1j*g*v+u*unit for g,v,u in zip(gamma[1:],c,s)])
        kh = np.r_[k[0],2*np.sin(k[1:]/2)]
        check(np.einsum('i,ijk->jk',kh,vs),D(p+k)-D(p))
        # Check contracted link seagull against the symmetric finite difference.
        seag = sum(kh[i]**2*(-1j*gamma[i]*np.sin(p[i])+unit*r*(
            np.cos(p[i])-np.cos(k[i]/2)**2*np.cos(2*p[i])))/2 for i in range(1,4))
        check(seag,(D(p+k)+D(p-k))/2-D(p))
        w = 1/(1+np.sin(k[1:]/2)**2/3)
        q = p+k
        b = np.r_[q[0],np.sin(q[1:])]
        m = np.trace(D(q)).real/4
        mat = sum(t*v@adj(D(q))@v for v,t in zip(vs,np.r_[1,w]))
        num = -m+sum(w*(m*(s*s-c*c)+2*s*c*b[1:]))
        nt = 1-sum(w*(s*s+c*c))
        nx = (nt-2+2*w[0]*c[0]**2)*b[1]+2*w[0]*m*s[0]*c[0]
        check(np.trace(mat)/4,num)
        check(np.trace(gamma[0]@mat)/(4j),nt*b[0])
        check(np.trace(gamma[1]@mat)/(4j),nx)
    print("40 Ward, contact and gamma trace checks passed.")


if __name__=='__main__':
    links()
    joint()
    magnetic()
    vertices()
