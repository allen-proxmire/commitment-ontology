"""Same-output spin interference for CO and range-two comparisons.
Python 3, NumPy, SciPy. Synthetic stationary scattering, no experimental input.
"""
from pathlib import Path
import sys
import itertools
import numpy as np
from numpy.linalg import norm, solve
from scipy.linalg import solve_banded
from scipy.optimize import root
from scipy.integrate import solve_ivp

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'ratio_transport'))
from ratio_transport import X,Y,Z,I,TH,SPEED,HEIGHT,field,profile,scatter,transport,equal,leading

pi=np.pi
deg=np.degrees
kinds={"C6":(1,.5),"Q50":(2,.5),"Q44":(2,4./9.),"Q25":(2,.25)}


def symbol(q,mu,name):
    # Dimensionless E*h/v in the local frame, mu=m*h*W.
    order,r=kinds[name]
    a=1-np.cos(q)
    mass=mu+(r/order)*np.sum(a**order,axis=-1)
    e=np.sqrt(np.sum(np.sin(q)**2,axis=-1)+mass**2)
    deriv=np.sin(q)*(np.cos(q)+mass[...,None]*r*a**(order-1))
    return e,deriv/np.maximum(e[...,None],1.e-50),mass


def incident(m,h,name):
    vel=SPEED*np.array([np.cos(TH),np.sin(TH)])
    g=m*h*vel/np.sqrt(1-SPEED**2)
    sol=root(lambda k:symbol(k,m*h,name)[1]-vel,g,tol=1.e-11)
    equal(sol.fun,0.,2.e-11)
    return sol.x,symbol(sol.x,m*h,name)[0]/h


def lead_modes(m,h,name,U,E,q,spin,direction):
    # Lead modes at fixed transverse q. Group one or two sites per cell.
    order,r=kinds[name]
    _,W,v=field(U)
    d0=m*h*W+r/order*(1-np.cos(q))**order
    e=E*h/v
    poly=np.polynomial.Polynomial
    t=poly([0.,1.])
    det=t*(2-t)+np.sin(q)**2+(d0+(r/order)*t**order)**2-e**2
    roots=det.roots()
    modes=[]
    for x in roots:
        opened=abs(x.imag)<1.e-9 and 0.<x.real<2.
        if opened:
            k=2*np.arcsin(np.sqrt(x.real/2))
            z=np.exp(1j*k)
            speed=symbol(np.array([k,q]),m*h*W,name)[1][0]*v
            assert speed>0
        else:
            factors=np.roots([1.,-2*(1-x),1.])
            z=min(factors,key=abs)
            assert abs(z)<.99999
            k,speed=0.,0.
        z=z**direction
        M=d0+r/order*x**order
        b=((z-1/z)/(2j)+1j*spin*np.sin(q))/(e+M)
        u=np.array([1.,b],complex)
        u/=norm(u)
        vec=np.hstack([z**i*u for i in range(order)])
        modes.append((speed,k,z,vec))
    modes.sort(key=lambda x:-x[0])
    assert modes[0][0]>0 and modes[1][0]==0
    cols=np.column_stack([a[3] for a in modes])
    jumps=np.array([a[2]**(order*direction) for a in modes])
    return (cols*jumps)@np.linalg.inv(cols),cols,modes[0][0],modes[0][1]


def solve_arm(m,h,name,E,q,spin,height,L):
    order,r=kinds[name]
    u=np.r_[0.,0.,profile(L,h,height),height,height]
    if len(u)%order:
        u=np.r_[u,u[-1]]
    N,W,v=field(u)
    left,lo,gi,k=lead_modes(m,h,name,0.,E,q,spin,-1)
    right,ro,go,k1=lead_modes(m,h,name,height,E,q,spin,1)
    inc=lead_modes(m,h,name,0.,E,q,spin,1)[1][:,0]
    # Explicit axial hoppings. For Q, (1-cos k)^2/2 has coefficients
    # 3/4, -1/2 at each first neighbor, 1/8 at each second neighbor.
    on=r if order==1 else .75*r
    d=(np.sin(q)*spin*Y+(on+r/order*(1-np.cos(q))**order)*Z)/h
    onsite=v[:,None,None]*d+m*N[:,None,None]*Z-E*I
    hop=[(-1j*X-r*Z)/(2*h)]
    if order==2:
        hop.append(r*Z/(8*h))
    nc=len(N)//order
    size=2*order
    H=np.zeros((nc,size,size),complex)
    F=np.zeros_like(H)
    vs=np.r_[v,np.repeat(v[-1],order)]
    for a in range(order):
        ia=slice(2*a,2*a+2)
        H[:,ia,ia]=onsite[a::order]
        idx=np.arange(a,len(N),order)
        for j,M in enumerate(hop,1):
            b=(a+j)%order
            ib=slice(2*b,2*b+2)
            mat=(.5*(vs[idx]+vs[idx+j]))[:,None,None]*M
            if a+j<order:
                H[:,ia,ib]=mat
                H[:,ib,ia]=mat.conj().transpose(0,2,1)
            else:
                F[:,ia,ib]=mat
    # For a range-two cell, the left boundary crosses two starting sites.
    # Two extra constant sites at either end keep the entire join uniform.
    foot=np.zeros((size,size),complex)
    for a in range(order):
        for j,M in enumerate(hop,1):
            b=a+j-order
            if b>=0:
                foot[2*a:2*a+2,2*b:2*b+2]=.5*(1+v[b])*M
    # Boundary equations require the cells bordering each lead to be
    # entirely uniform. Padding below ensures these equalities.
    assert np.all(v[:order]==1.) and np.all(v[-order:]==v[-1])
    H[0]+=foot.conj().T@left
    H[-1]+=F[-1]@right
    rhs=np.zeros(nc*size,complex)
    rhs[:size]=foot.conj().T@(left@inc-np.exp(-1j*k*order)*inc)
    width=2*size-1
    ab=np.zeros((2*width+1,len(rhs)),complex)
    for i,j in itertools.product(range(size),repeat=2):
        l=width+i-j
        ab[l,j::size]=H[:,i,j]
        ab[l-size,size+j::size]=F[:-1,i,j]
        ab[l+size,j:-size:size]=F[:-1,j,i].conj()
    sol=solve_banded((width,width),ab,rhs)
    refl=solve(lo,sol[:size]-inc)[0]
    trans=solve(ro,sol[-size:])[0]*np.sqrt(go/gi)
    assert abs(abs(refl)**2+abs(trans)**2-1)<2.e-9
    return trans,k1


def arm(m,h,name,sign=1,height=HEIGHT,L=160.):
    p,E=incident(m,h,name)
    q=sign*p[1]
    modes=[solve_arm(m,h,name,E,q,s,height,L) for s in (1,-1)]
    trans=np.array([x[0] for x in modes])
    assert min(abs(trans))>.99
    return trans,p[0],q,modes[0][1],E


def pos(k,q,spin,m,h,U,name):
    # Canonical upper-component convention in each lead.
    _,W,v=field(U)
    if h:
        e,_,D=symbol(np.array([k,q]),m*h*W,name)
        d=np.sin(k)+1j*spin*np.sin(q)
    else:
        D=m*W
        d=k+1j*spin*q
        e=np.sqrt(D*D+abs(d)**2)
    u=np.array([e+D,d])
    return u/norm(u)


def kicks(data,m,h,name,height):
    # Optional single-scattering matrix elements for three weak scalar
    # steering operations, conditioned on the selected outgoing modes.
    from scipy.optimize import brentq
    _,k,q,k1,E=data
    def normal(u):
        _,W,v=field(u)
        if not h:
            return np.sqrt((E/v)**2-(m*W)**2)
        return brentq(lambda x:symbol(np.array([x,0]),m*h*W,name)[0]-E*h/v,0.,1.)
    pin,pout=normal(0.),normal(height)
    def overlap(s):
        def u(a,b,H):
            return pos(a,b,s,m,h,H,name)
        return (np.vdot(u(k,q,0.),u(pin,0.,0.))*
                np.vdot(u(k1,-q,height),u(k1,q,height))*
                np.vdot(u(pout,0.,height),u(k1,-q,height)))
    return np.array([overlap(1),overlap(-1)])


def fringe(a,b,phase=.7):
    # One balanced output port, one spin state at a time.
    # Common spin-independent gains and a static arm phase are nuisance inputs.
    z=[]
    for s,gain in enumerate((.73,.91)):
        intensities=np.array([gain*abs(b[s]+1j**j*np.exp(1j*phase)*a[s])**2/4
                              for j in range(4)])
        z.append(intensities[0]-intensities[2]+1j*(intensities[3]-intensities[1]))
    assert min(np.abs(z))>1.e-6
    return np.angle(z[1]/z[0])


def common_meter(a,b,m,h,name,height,E):
    # Unpolarized input. One downstream two-port analyzer in the common
    # normal mode. Calibrate from a small elastic transverse kick.
    from scipy.optimize import brentq
    N,W,v=field(height)
    k=brentq(lambda x:symbol(np.array([x,0]),m*h*W,name)[0]-E*h/v,0.,1.)
    order,r=kinds[name]
    grad=r*np.sin(k)*(1-np.cos(k))**(order-1)
    eta_values=[]
    for q in (.001*h,.0005*h):
        e,_,D=symbol(np.array([k,q]),m*h*W,name)
        current=np.cos(k)*X+grad*Z
        amp=np.array([np.vdot(pos(k,q,s,m,h,height,name),
                              current@pos(k,-q,s,m,h,height,name)) for s in (1,-1)])
        odd=-amp.imag*e/np.sin(q)
        strength=np.cos(k)-grad*np.sin(k)/(e+D)
        equal(odd,strength*np.array([1.,-1.]),1.e-8)
        g=.23*strength
        eta_values.append(2*g/(1+g*g))
    eta=eta_values[-1]
    assert .25<eta<.6 and abs(eta_values[0]-eta)<1.e-6
    # The two output ports condition on the same magnetic response for
    # either path. No intermediate route measurement.
    weights=(1+eta*np.array([[1.,-1.],[-1.,1.]]))/2
    intensities=np.array([weights@(abs(b+1j**j*np.exp(.39j)*a)**2/8)
                          for j in range(4)])
    Zport=intensities[0]-intensities[2]+1j*(intensities[3]-intensities[1])
    z=solve(weights,Zport)
    equal(np.angle(z[1]/z[0]),fringe(a,b))
    # Summing ports loses the sign of the phase for the mirror pair.
    assert abs(np.imag(sum(Zport)*np.exp(-.39j)))<1.e-8


def interfere(a,b,m,h,name,height):
    plain=fringe(a[0],b[0])
    equal(plain,fringe(b[0],a[0],phase=1.17)*(-1))
    equal(fringe(a[0],a[0]),0.)
    equal(plain,fringe(a[0],b[0],phase=-2.4))
    # With equal arm weights an unresolved spin mixture loses the sign.
    equal(a[0],b[0][::-1],2.e-9)
    ka,kb=[d[0]*kicks(d,m,h,name,height) for d in (a,b)]
    if h:
        common_meter(a[0],b[0],m,h,name,height,a[-1])
        common_meter(ka,kb,m,h,name,height,a[-1])
    return np.array([plain,fringe(ka,kb)])


def continuum(m,height=HEIGHT,L=160.):
    # Stationary continuum Dirac wave reference, chi=sqrt(v)*psi.
    E=1.25*m
    def branch(sign):
        q=sign*E*.36
        k=E*.48
        N,W,v=field(height)
        k1=np.sqrt((E/v)**2-(W*m)**2-q*q)
        amplitudes=[]
        for s in (1,-1):
            out=pos(k1,q,s,m,0.,height,None)
            def ode(x,state):
                y=x/L
                u=height*y**3*(10-15*y+6*y**2)
                return (1j*E*np.exp(2*u)*X-m*np.exp(u)*Y+s*q*Z)@state
            sol=solve_ivp(ode,[L,0.],out,method='DOP853',rtol=1.e-11,atol=1.e-13)
            assert sol.success
            incoming,reflected=solve(np.column_stack([pos(j*k,q,s,m,0.,0.,None)
                                                      for j in (1,-1)]),sol.y[:,-1])
            amp=np.sqrt(v*k1/k)/incoming
            equal(abs(amp)**2+abs(reflected/incoming)**2,1.,2.e-8)
            amplitudes.append(amp)
        return np.array(amplitudes),k,q,k1,E
    return interfere(branch(1),branch(-1),m,0.,None,height)


def pair(m,h,name):
    a,b=[arm(m,h,name,sign=i) for i in (1,-1)]
    if name=='C6':
        check=scatter(m,h)[0]
        equal(check,np.angle(a[0][1]/a[0][0]),1.e-9)
    result=interfere(a,b,m,h,name,HEIGHT)
    # No-profile reference with the same rules for steering.
    flat=interfere(*[arm(m,h,name,i,0.) for i in (1,-1)],m,h,name,0.)
    equal(flat[0],0.,1.e-9)
    return result-flat


def trials():
    print("Two-arm relative spin phase, degrees, with zero-profile subtraction")
    print("mass mode h      ideal         scalar steer   ideal error   steering error")
    for m in (.4,.8):
        benchmark=continuum(m)-continuum(m,0.)
        equal(benchmark[0],2*transport()[0],5.e-7)
        print(f"{m:.1f} continuum    {deg(benchmark[0]):+.9f} {deg(benchmark[1]):+.9f}")
        for name in kinds:
            ds=[]
            for h in (.25,.125,.0625,.03125,.015625):
                obs=pair(m,h,name)
                ds.append(deg(obs-benchmark))
                print(f"{m:.1f}  {name:3s} {h:.6f} "+" ".join(f"{x:+.9f}" for x in np.r_[deg(obs),ds[-1]]))
            print("  last halving factor",np.round(ds[-2]/ds[-1],5))
            factors=ds[-2]/ds[-1]
            if name=='C6':
                assert np.all((factors>1.9)&(factors<2.1))
            else:
                assert np.all((factors>3.7)&(factors<4.5))


def free_checks():
    print("Free symbols: massless corner gaps, sampled max group speeds")
    rng=np.random.default_rng(506)
    k=rng.uniform(-pi,pi,(30000,3))
    corners=pi*np.array(list(itertools.product((0,1),repeat=3)))
    for name,(power,r) in kinds.items():
        gaps=symbol(corners,0.,name)[0]
        equal(gaps,2*r*np.sum(corners/pi,axis=1))
        assert np.count_nonzero(gaps<1.e-10)==1
        # Fourier reconstruction of the 3D lifting term at random momenta.
        expected=(r*np.sum(1-np.cos(k),axis=1) if power==1 else
                  r*np.sum(.75-np.cos(k)+.25*np.cos(2*k),axis=1))
        equal(symbol(k,0.,name)[2],expected)
        e,g,_=symbol(k,0.,name)
        equal(e,symbol(-k[:,[2,0,1]],0.,name)[0])
        peaks=[]
        for mu in (0.,.2,1.,10.):
            e,g,_=symbol(k,mu,name)
            speeds=norm(g,axis=1)
            peaks.append(speeds.max())
            if name!="Q50" or mu<=1:
                assert peaks[-1]<=1+1.e-12
            if name!="Q25":
                assert max(e)<=mu+6*r+1.e-12
        print(name,"gaps",np.round(gaps[[1,3,7]],7),"sampled maxima",np.round(peaks,7))
    k=np.full(3,2*pi/3)
    bad=norm(symbol(k,10.,"Q50")[1])
    assert bad>1.
    print(f"Q50 speed at (2pi/3)^3 and mu=10: {bad:.9f}")
    print("Q44 large-mass diagonal speed tends to",9*kinds["Q44"][1]/4)
    # Covariant path for range-two coefficient uses a product of two links.
    n=17
    phases=rng.normal(size=n)
    G=np.diag(np.exp(1j*rng.normal(size=n)))
    shift=np.diag(np.exp(1j*phases))@np.roll(np.eye(n),1,axis=1)
    def quartic(L):
        t=np.eye(n)-(L+L.conj().T)/2
        return t@t
    equal(quartic(G@shift@G.conj().T),G@quartic(shift)@G.conj().T)
    print("Straight two-link U(1) covariance passed")


def linear_arm(mu,H):
    # Dimensionless mu=m*h. Retain terms correct to first order in mu.
    # Work in units m=1. The entrance GROUP velocity is fixed.
    a=.5*mu
    energy=(1-SPEED**2/(1+a))**(-.5)
    q=np.sin(TH)*np.sqrt((energy**2-1)/(1+a))
    def lower(u,frac):
        e,D=energy*np.exp(2*u),np.exp(u)
        K2=(e**2-D**2)/(1+a*D)
        y=frac*q
        return (np.sqrt(K2-y*y)+1j*y)/(e+D+.5*a*K2)
    def overlap(u,outside,inside):
        return 1+np.conj(lower(u,outside))*lower(u,inside)
    prod=overlap(0.,1,0)*overlap(H,-1,1)*overlap(H,0,-1)
    base=2*leading(1.,mu,height=H)
    return np.array([base,base-4*np.angle(prod)])


def slope(H,eps=1.e-4):
    def obs(mu):
        return linear_arm(mu,H)-linear_arm(mu,0.)
    return (obs(eps)-obs(-eps))/(2*eps)


def physical():
    print("Relative phase coefficient per m*c*ell/hbar in radians, C6 only")
    a=slope(.05)
    equal(a,slope(.05,5.e-5),1.e-8)
    weak=(slope(.0001)-slope(-.0001))/.0002
    equal(weak[0],np.tan(TH)*(1.125+1.25**2/2.25),2.e-6)
    print("Profile .05, ideal and scalar",np.round(a,9))
    print("Per unit weak profile, ideal and scalar",np.round(weak,8))
    print("profile .05 and g*1m/c^2, ideal then scalar in rad")
    for particle,lam in (("electron",3.8615926744e-13),("muon",1.867594306e-15)):
        for label,ell in (("delta=1",np.sqrt(4*pi)*1.616255e-35),("nu",1.e-32),
                          ("Crab",3.2e-32),("photon",2.4e-31)):
            x=ell/lam
            d=a*x
            earth=weak*(9.81/299792458**2)*x
            print(f"{particle:8s} {label:7s} {ell:.4e}  "+" ".join(f"{i:.5e}" for i in np.r_[d,earth]))
    # Confirm the small-spacing dimensionless coefficient against a full
    # finite-width scattering run, without subtracting tiny physical phases.
    h=.0078125
    measured=(pair(.4,h,"C6")-(continuum(.4)-continuum(.4,0.)))/(.4*h)
    print("Direct scattering check at mu=.003125",np.round(measured,9))
    assert np.max(abs(measured/a-1))<.005


if __name__=="__main__":
    free_checks()
    trials()
    physical()
    print("Common two-port readout matched the separate-spin phase in all lattice trials.")
    print("All checks passed. Conditional comparisons only.")
