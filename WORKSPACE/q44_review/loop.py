"""Q44 scalar and vector projections, Euclidean one-loop check in lattice units."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def integration(n, eps=.0002, improved=True, shifted=False, point=None):
    # Octant quadrature. Reflect k_x using +/- external momentum.
    x, w = leggauss(n)
    x, w = np.pi*(1+x)/2, w/2
    b1, b2 = -4/9, 1/9
    y, z = x[None,:,None], x[None,None,:]
    if point is not None:
        x,y,z = (np.full((1,),u) for u in point)
        y,z = y[None,:,None],z[None,None,:]
        w = np.ones(1)

    def b(q):
        return 2/9*(2*np.sin(q/2)**2)**2

    def photon(k):
        t = np.sin(k/2)**2
        f2 = 1+t/3 if improved else 1.
        return 4*t*f2, 1/f2

    acc = np.zeros(6)
    for j in range(0,n,8):
        k = x[j:j+8,None,None]
        wt = w[j:j+8,None,None]*w[None,:,None]*w[None,None,:]
        oy, wy = photon(y)
        oz, wz = photon(z)

        def obs(p):
            # If shifted, the fermion loop momentum is held fixed.
            a = k-p if shifted else k
            q = a+p
            ox, wx = photon(a)
            om = np.sqrt(ox+oy+oz)
            m = b(q)+b(y)+b(z)
            en = np.sqrt(np.sin(q)**2+np.sin(y)**2+np.sin(z)**2+m*m)
            num = -m
            nt = 1.
            for l,ext,u in [(a,p,wx),(y,0.,wy),(z,0.,wz)]:
                c = np.cos(ext+l/2)
                s = -b1*np.sin(ext+l/2)-2*b2*np.cos(l/2)*np.sin(2*ext+l)
                num = num+u*(m*(s*s-c*c)+2*s*c*np.sin(l+ext))
                nt = nt-u*(s*s+c*c)
                if l is a:
                    cx, sx = c, s
            nx = (nt-2+2*wx*cx**2)*np.sin(q)+2*wx*m*sx*cx
            integral = 1/(2*om*en*(om+en))
            rain = num*integral
            # Bare mass derivatives of the two vector projections of V G V.
            dnx = integral*(2*wx*sx*cx-nx*m*(1/en+1/(om+en))/en)
            dnt = -2*m*nt*integral/(om+en)**2
            return np.array([np.sum(wt*v) for v in
                             (rain,rain/(om+en)**2,dnx,dnt)])

        value,time,_,dt = obs(0.)
        plus, minus = obs(eps), obs(-eps)
        # - V G V contributes to the inverse propagator.
        sec = -(plus[0]+minus[0]-2*value)/(2*eps**2)
        dx = -(plus[2]-minus[2])/(2*eps)
        ox, wx = photon(k)
        w0 = np.sqrt(ox+oy+oz)
        tad = np.sum(wt*wx*3*(-b1-4*b2*np.cos(k/2)**2)/(4*w0))
        tad2 = np.sum(wt*wx*(b1+16*b2*np.cos(k/2)**2)/(8*w0))
        acc += tad-value,tad2,sec,time,dx,-dt
    return acc


def coeffs(a):
    scalar = a[1]+a[2]-a[3]
    return np.array([scalar,scalar+a[4]-a[5]])


if __name__ == '__main__':
    for imp in (False,True):
        print("improved photon",imp)
        print("n   mass   spatial tadpole   spatial exchange   temporal   "
              "vector x'   vector t'   |   C   D")
        ref = integration(80,improved=imp)
        for n in (16,32,56,80):
            a = integration(n,improved=imp) if n!=80 else ref
            print(n," ".join("%.9f"%v for v in a),"|",*np.round(coeffs(a),9))
            if n>=56:
                assert max(abs(a-ref))<2e-7
        for eps in (.001,.0002,.0001):
            for shift in (False,True):
                a = integration(56,eps,imp,shift)
                print(eps,"shifted",shift,*np.round(coeffs(a),9))
                assert max(abs(a-ref))<2e-6
        print("illustrative e^2 D",4*np.pi/137.036*coeffs(ref)[1])


def independent():
    """Re-evaluate the exchange with explicit spin matrices at fixed spatial k.
    Integrate time directly. Differentiate bare mass by finite differences.
    """
    from scipy.integrate import quad_vec
    X = np.array([[0,1],[1,0]])
    Y = np.array([[0,-1j],[1j,0]])
    Z = np.diag([1,-1])
    gamma = np.array([np.kron(Z,np.eye(2))]+[np.kron(X,t) for t in (X,Y,Z)])
    unit = np.eye(4)
    k = np.array([.73,-1.51,2.31])
    f2 = 1+np.sin(k/2)**2/3
    om2 = sum(4*f2*np.sin(k/2)**2)
    def integral(p,x,mu):
        q = k+[x,0.,0.]
        m = mu+2/9*sum((1-np.cos(q))**2)
        a = (q+[x,0.,0.])/2
        c = np.cos(a)
        s = (2/9)*(2-np.cos(q)-np.cos([x,0.,0.]))*np.sin(a)
        v = np.array([1j*gamma[0]]+[(1j*g*u+unit*b)/f for g,u,b,f in
                                     zip(gamma[1:],c,s,np.sqrt(f2))])
        def fun(t):
            inv = m*unit+1j*np.einsum('i,ijk->jk',np.r_[p+t,np.sin(q)],gamma)
            a = -(v@np.linalg.inv(inv)@v).sum(axis=0)/(t*t+om2)/(2*np.pi)
            return np.array([np.trace(a).real,np.trace(gamma[0]@a).imag,
                             np.trace(gamma[1]@a).imag])/4
        return quad_vec(fun,-np.inf,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
    eps = .0003
    zero = integral(0.,0.,0.)
    raw = []
    for i in (0,1):
        p,x = (eps,0.) if i==0 else (0.,eps)
        raw.append((integral(p,x,0.)+integral(-p,-x,0.)-2*zero)[0]/(2*eps**2))
        raw.append(sum(a*b*integral(a*p,a*x,b*eps)[i+1] for a in (-1,1)
                       for b in (-1,1))/(4*eps**2))
    # Reuse the 3D formula at just this k via singleton nodes.
    val = integration(1,eps,True,point=k)
    pred = [val[3],val[5],val[2],val[4]]
    print("direct frequency integration, max difference %.3g"%max(abs(np.array(raw)-pred)))
    assert max(abs(np.array(raw)-pred))<1e-8


if __name__=='__main__':
    independent()
