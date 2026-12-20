"""Independent matrix and perturbation checks for the free ring and loop."""
import numpy as np
from walls import ring, light, R, lift
from scipy.integrate import quad_vec

X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
unit = np.eye(4)
g = np.array([np.kron(Z,np.eye(2))]+[np.kron(X,v) for v in (X,Y,Z)])
chiral = g[0]@g[1]@g[2]@g[3]
plus,minus = (unit+chiral)/2,(unit-chiral)/2


def raw(L,kind):
    a,f,e,u = ring(L,kind)
    eye = np.eye(2*L)
    col = np.kron(plus,f)+np.kron(minus,eye)
    row = np.kron(minus,f)+np.kron(plus,eye)
    k = np.array([.83,-.31,1.43])
    ph = .12
    p0 = .013
    p = np.array([.21,0.,0.])
    q = p+k
    t = np.roll(eye,-1,axis=0)
    w5 = eye-(t+t.T)/2
    if kind=='Q':
        w5 = R/2*w5@w5
    else:
        w5 = w5/2
    mat = np.diag(np.repeat([.5,-.5],L))+w5+sum(lift(1-np.cos(q),kind))*eye
    m = .017
    add = (m-e)*np.outer(u,u)
    base = (np.kron(unit,mat)+np.kron(chiral,(t-t.T)/2)
            +np.kron(plus,add@f)+np.kron(minus,f@add)
            +np.kron(1j*np.einsum('i,ijk->jk',np.sin(q),g[1:]),eye))
    d0 = np.kron(1j*g[0],eye)
    r = p+k/2
    c = np.cos(r)
    s = (lift(1-np.cos(q),kind)-lift(1-np.cos(p),kind))/(2*np.sin(k/2))
    vs = [d0]+[np.kron(1j*gx*cx+sx*unit,eye) for gx,cx,sx in zip(g[1:],c,s)]
    w = 1/(1+np.sin(k/2)**2/3)
    om = np.sqrt(ph**2+sum(4*np.sin(k/2)**2/w))
    _,v = light(a+add+sum(lift(1-np.cos(p),kind))*f,u)
    pr = np.kron(unit,v[:,None])
    def fn(t):
        inv = np.linalg.inv(base+(p0+t)*d0)
        term = sum(weight*vertex@inv@vertex for weight,vertex in zip(np.r_[1,w],vs))
        ret = pr.T@row@term@col@pr
        return np.array([np.trace(ret).real,np.trace(g[0]@ret).imag,
                         np.trace(g[1]@ret).imag])/(4*2*np.pi*(om**2+t**2))
    direct = quad_vec(fn,-np.inf,np.inf,epsabs=1e-12,epsrel=1e-11)[0]
    val,vec = np.linalg.eigh(a+add+sum(lift(1-np.cos(q),kind))*f)
    x,z = v@vec,v@f@vec
    en = np.sqrt(sum(np.sin(q)**2)+val**2)
    fac = (om+en)/(2*om*en*((om+en)**2+p0**2))
    sc = -val*x*x
    ct = x*x
    cx = -x*x*np.sin(q[0])
    for j in range(3):
        mix = 2*s[j]*c[j]*x*z
        sc += w[j]*(val*((s[j]*z)**2-(c[j]*x)**2)+mix*np.sin(q[j]))
        ct -= w[j]*((s[j]*z)**2+(c[j]*x)**2)
        cx += w[j]*(((2*(j==0)-1)*(c[j]*x)**2-(s[j]*z)**2)*np.sin(q[0])
                    +(j==0)*mix*val)
    reduced = np.array([sum(fac*y) for y in (sc,ct*p0*en/(om+en),cx)])
    print(kind,'max direct versus spectral exchange error %.4g'%max(abs(direct-reduced)))
    np.testing.assert_allclose(direct,reduced,atol=1e-12,rtol=1e-11)


def disorder():
    # Same perturbations for C and Q. No reflection symmetry assumed here.
    rng = np.random.default_rng(7402)
    for L in (8,12,16,17,20,24,25,32):
        draws = rng.uniform(-.12,.12,(128,2*L))
        for kind in 'CQ':
            a,f,e,u = ring(L,kind)
            mat = a@f+np.eye(2*L)*draws[:,None,:]
            s = np.linalg.svd(mat,compute_uv=False)
            print('local mass',L,kind,'median max next-min',
                  *['%.6g'%v for v in (np.median(s[:,-1]),max(s[:,-1]),min(s[:,-2]))])
            assert min(s[:,-2])>.25
            # Uniform change of the sine coefficient costs no wall mixing.
            p = .0001
            mass = light(a+lift(1-np.cos(p),kind)*f)[0]
            ratio = ((1.01*np.sin(p))**2+mass**2-e**2)/p**2
            if L>=24:
                assert abs(np.sqrt(ratio)-1.01)<1.e-6


if __name__=='__main__':
    for kind in 'CHQ':
        raw(4,kind)
    disorder()


def bands():
    rng = np.random.default_rng(667)
    for kind in 'CHQ':
        a,f,e,u = ring(16,kind)
        k = rng.uniform(-np.pi,np.pi,(300,3))
        t = 1-np.cos(k)
        b = np.sum(lift(t,kind),axis=1)
        vals,vec = np.linalg.eigh(a+b[:,None,None]*f)
        overlap = np.sum(vec*(f@vec),axis=1)
        q = vals*overlap
        assert np.min(q-b[:,None])>=-.50000000001
        derivative = .5 if kind=='C' else R*t[:,None,:]
        num = np.sum((np.sin(k)[:,None,:]*(np.cos(k)[:,None,:]+q[:,:,None]*derivative))**2,axis=2)
        speed = np.sqrt(num/(np.sum(np.sin(k)**2,axis=1)[:,None]+vals**2))
        assert np.max(speed)<1+1e-12
        # On an axis find the finite-L light mode below and above the boundary.
        print(kind,'max sampled ordinary-space band speed',round(np.max(speed),7))
        for l in (12,24,48):
            a,f,e,u = ring(l,kind)
            y = [min(abs(np.linalg.eigvalsh(a+c*f))) for c in (.2,.48,.5,.52,.8)]
            print('edge check',l,*['%.6g'%x for x in y])
            assert y[-1]>.29
        # Location of the two chiral wavefunctions at zero momentum.
        i = np.arange(2*l)
        center = np.argmax(abs(u))
        dist = abs((i-center+l)%(2*l)-l)
        print(kind,'weight within 6 sites on this and opposite profile',
              round(sum(u[dist<=6]**2),7),'%.5g'%sum((f@u)[dist<=6]**2))


if __name__=='__main__':
    bands()
