"""Leading kinematics and high precision checks. Energies in eV unless marked."""
import mpmath as mp
mp.mp.dps = 85
sqrt = mp.sqrt
hc, me = mp.mpf('1.973269804e-7'), mp.mpf('510998.95')
lam = hc/me
lp = mp.mpf('1.616255e-35')
r = mp.mpf(4)/9


def energy(k,mu,d,model):
    # Dimensionless momentum along the diagonal of d axes.
    t = 2*mp.sin(k/(2*sqrt(d)))**2
    b = d*(t/2 if model=='C6' else r*t*t/2)
    return sqrt(d*mp.sin(k/sqrt(d))**2+(mu+b)**2)


def parameters(d,model):
    s = mp.mpf('.25') if model=='C6' else mp.mpf(0)
    return s,1/(mp.mpf(6)*d)-s*s/2


def photon(d,model,discrete):
    s,A = parameters(d,model)
    z = (s+sqrt(6*A))/(A-1/(mp.mpf(24)*d) if discrete else A)
    y = 1/(sqrt(6*A)*z)
    x = (1-sqrt(1-4*y))/2
    assert 0<x<.5
    mu = mp.mpf('1e-20')

    def gap(z,x):
        k = sqrt(mu*z)
        w = 2*sqrt(d)*mp.sin(k/(2*sqrt(d))) if discrete else k
        return (w-energy(k*x,mu,d,model)-energy(k*(1-x),mu,d,model))*k/mu**2
    ze,xe = mp.findroot((gap,lambda a,b: mp.diff(lambda t: gap(a,t),b)),(z,x),
                        tol=mp.mpf('1e-42'))
    assert abs(ze/z-1)+abs(xe-x)<mp.mpf('1e-16')
    return x,*(me*hc*z/mp.mpf(e)**2 for e in ('3.32e15','3.73e15'))


def crab(d,model,field=mp.mpf('1.25e-8')):
    s,A = parameters(d,model)
    ratio = field/mp.mpf('4.414e9')
    target = mp.mpf('1e8')
    gamma2 = 2*target/(3*me*ratio)
    old = lam/(2*gamma2*(sqrt(6*A)-s))
    y = (s+sqrt(s*s+48*A))/(24*A)
    new = hc*3*ratio*y/(2*target*(1-2*s*y+6*A*y*y)**mp.mpf('1.5'))
    mu = new/lam

    def critical(u):
        k = sqrt(mu*u)
        speed = mp.diff(lambda q: energy(q,mu,d,model),k)
        return 3*ratio*me*mu/(2*k*(1-speed**2)**mp.mpf('1.5'))
    root = mp.findroot(lambda u: mp.diff(critical,u),y)
    assert abs(root/y-1)+abs(critical(root)/target-1)<mp.mpf('1e-15')
    return old,new


def neutrino(ell):
    dm,dm2 = mp.mpf('.041'),mp.mpf('.0025')
    m2,m3 = (dm2/dm-dm)/2,(dm2/dm+dm)/2
    scale = hc/ell
    p = mp.mpf('18e12')
    for d in (1,2,3):
        for model in ('C6','Q44'):
            def err(m):
                return scale*energy(p/scale,m/scale,d,model)-mp.hypot(p,m)
            exact = err(m3)-err(m2)
            pred = dm*p/(4*scale) if model=='C6' else (
                dm2*p/(12*d*scale**2)+r*dm*p**3/(8*d*scale**3))
            assert abs(exact/pred-1)<mp.mpf('1e-12')
    # Off-diagonal coefficients at maximal mixing, Q44 at S4=1.
    c4,c6 = dm2/(24*scale**2),r*dm*mp.mpf('1e18')/(16*scale**3)
    print("ell, C6 c4, Q44 c4, Q44 c6 (GeV^-2), Q44 fractional splitting change at 18 TeV (axis)")
    show(ell,dm/(8*scale),c4,c6,4*(p*p*c4+p**4*c6/mp.mpf('1e18'))/dm2)
    print("C6 c4 crossing, Q44 axis c4 and c6 separate template crossings (m)")
    show(8*hc*mp.mpf('2.7e-28')/dm,ell*sqrt(mp.mpf('2.7e-28')/c4),
         ell*mp.root(mp.mpf('9.1e-37')/c6,3))


def show(*args):
    print(" ".join(mp.nstr(x,7) for x in args))


if __name__=='__main__':
    for model in ('C6','Q44'):
        print(model,"d, straight x ell_low ell_central, lattice x ell_low ell_central, Crab gamma proxy and frequency (125 uG, 1 mG)")
        for d in (1,2,3):
            show(d,*photon(d,model,False),*photon(d,model,True),
                 *crab(d,model),*crab(d,model,mp.mpf('1e-7')))
    ceiling = crab(3,'Q44')[1]
    print("conditional floor (delta<=1), Q44 Crab ceiling, delta minimum")
    show(sqrt(4*mp.pi)*lp,ceiling,4*mp.pi*(lp/ceiling)**2)
    neutrino(mp.mpf('1e-32'))
    neutrino(ceiling)
    print("Exact dispersion checks passed.")
