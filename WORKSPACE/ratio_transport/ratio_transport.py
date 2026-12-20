"""Static, zero-shift layer. No measured data. Python 3, numpy and scipy."""
from pathlib import Path
import sys
import numpy as np
from numpy.linalg import norm
from scipy.linalg import solve_banded
from scipy.optimize import root
from scipy.integrate import solve_ivp, simpson
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"passage_modes"))
from passage_modes import I, X, Y, Z, B, A, r, equal

TH = np.arctan2(.36,.48)
SPEED = .6
HEIGHT = .05
ANGLE = np.degrees
SIN,COS = np.sin,np.cos


def field(u,stretch=1.):
    # Chosen static comparison, total stock equal to the far reference.
    N = np.exp(-u)
    W = np.exp(stretch*u)
    return N,W,N/W


def profile(L,h,height=HEIGHT):
    n = round(L/h)
    equal(n*h,L)
    s = np.linspace(0,1,n+1)
    return height*s**3*(10-15*s+6*s**2)


def transport(height=HEIGHT,angle=TH,speed=SPEED,stretch=1.):
    # Static orthonormal frame. u is the scalar profile, not time.
    gamma = 1/np.sqrt(1-speed**2)
    py = gamma*speed*SIN(angle)
    def motion(u):
        N,W,_ = field(u,stretch)
        g,y = gamma/N,py/W
        return np.array([g,np.sqrt(g*g-1-y*y),y])
    def connection(u):
        g,x,y = motion(u)
        a,b = -g/x,stretch*y/x
        return np.array([[0.,-a,0.],[-a,0.,b],[0.,-b,0.]])
    g,x,y = motion(0.)
    first = np.array([x,1+x*x/(1+g),x*y/(1+g)])
    seed = np.array([first,motion(0.)]).ravel()
    def ode(u,s):
        return (s.reshape(2,3)@connection(u).T).ravel()
    sol = solve_ivp(ode,[0,height],seed,rtol=2.e-12,atol=1.e-14,method="DOP853")
    assert sol.success
    spin,end = sol.y[:,-1].reshape(2,3)
    equal(end,motion(height))
    rest = spin[1:]-spin[0]*end[1:]/(1+end[0])
    equal(norm(rest),1.)
    return np.arctan2(rest[1],rest[0]),np.arctan2(end[2],end[1])-angle


def symbol(q,h,m,N=1.,v=1.,wilson=r):
    d = m*h*N/v+wilson*np.sum(1-COS(q))
    e = np.sqrt(np.sum(SIN(q)**2)+d*d)
    return v*e/h,v*SIN(q)*(COS(q)+wilson*d)/e


def incident(m,h,angle=TH,wilson=r,frequency=.4,speed=SPEED):
    direction = np.array([COS(angle),SIN(angle)])
    if m:
        def residual(q):
            return symbol(q,h,m,wilson=wilson)[1]-speed*direction
        guess = m*h*speed/np.sqrt(1-speed**2)
    else:
        def residual(q):
            e,g = symbol(q,h,0.,wilson=wilson)
            return [e-frequency,g[1]*direction[0]-g[0]*direction[1]]
        guess = frequency*h
    fit = root(residual,guess*direction,tol=1.e-11)
    assert norm(residual(fit.x))<1.e-10
    return symbol(fit.x,h,m,wilson=wilson)[0],fit.x[1]


def lead(m,h,w,E,q,s,N,v,right):
    # Small X=1-cos(kx) propagates. The other solution decays outwards.
    d0 = m*h*N/v+w*(1-COS(q))
    e = E*h/v
    c = e*e-SIN(q)**2-d0*d0
    a = 1-w*w
    b = 1+w*d0
    disc = np.sqrt(b*b-a*c)
    t,T = c/(b+disc),(b+disc)/a
    assert 0<t<2<T
    k = 2*np.arcsin(np.sqrt(t/2))
    ev = -1/(T-1+np.sqrt(T*(T-2)))
    def mode(z,x):
        return np.array([1.+0j,((z-1/z)/(2j)+1j*s*SIN(q))/(e+d0+w*x)])
    inc = mode(np.exp(1j*k),t)
    sign = 1 if right else -1
    out = np.column_stack([mode(np.exp(sign*1j*k),t),mode(ev**sign,T)])
    boundary = out@np.diag([np.exp(1j*k),ev])@np.linalg.inv(out)
    flux = symbol(np.array([k,q]),h,m,N,v,w)[1]
    return boundary,out,inc,k,flux


def scatter(m,h,L=160.,height=HEIGHT,angle=TH,stretch=1.,w=r,frequency=.4,speed=SPEED):
    u = profile(L,h,height)
    N,W,v = field(u,stretch)
    E,q = incident(m,h,angle,w,frequency,speed)
    F = (v[:-1]+v[1:])[:,None,None]*(-1j*X-w*Z)/(4*h)
    F0 = (-1j*X-w*Z)/(2*h)
    results = []
    for s in (1,-1):
        left,lo,inc,k,gi = lead(m,h,w,E,q,s,N[0],v[0],False)
        right,ro,_,_,go = lead(m,h,w,E,q,s,N[-1],v[-1],True)
        D = (v[:,None,None]/h)*(s*SIN(q)*Y+w*(2-COS(q))*Z)+m*N[:,None,None]*Z-E*I
        D[0] += v[0]*F0.conj().T@left
        D[-1] += v[-1]*F0@right
        rhs = np.zeros(2*len(N),complex)
        rhs[:2] = -v[0]*F0.conj().T@(np.exp(-1j*k)*inc-left@inc)
        # Store the 2x2 block tridiagonal system directly as seven bands.
        ab = np.zeros((7,len(rhs)),complex)
        for i in range(2):
            for j in range(2):
                ab[3+i-j,j::2] = D[:,i,j]
                ab[1+i-j,2+j::2] = F[:,i,j]
                ab[5+i-j,j:-2:2] = F[:,j,i].conj()
        state = solve_banded((3,3),ab,rhs)
        refl = np.linalg.solve(lo,state[:2]-inc)[0]
        trans = np.linalg.solve(ro,state[-2:])[0]
        flux_ratio = go[0]*norm(ro[:,0])**2/(gi[0]*norm(inc)**2)
        results.append([trans,abs(refl)**2,abs(trans)**2*flux_ratio])
    t,R,prob = np.array(results).T
    err = max(abs(R+prob-1))
    assert err<1.e-8 and min(prob.real)>.95
    return (np.angle(t[1]/t[0]),np.arctan2(go[1],go[0])-angle,
            max(R.real),err,abs(prob[0]-prob[1]),prob.real)





def adiabatic(m,h,H=HEIGHT,angle=TH,stretch=1.,w=r):
    E,q = incident(m,h,angle,w)
    u=np.linspace(0,H,1025)
    N,W,v=field(u,stretch)
    b0 = m*h*W+w*(1-COS(q))
    e=E*h/v
    c=e**2-SIN(q)**2-b0**2
    b=1+w*b0
    t=c/(b+np.sqrt(b*b-(1-w*w)*c))
    c1=1-t
    s1=np.sqrt(t*(2-t))
    l=(s1+1j*SIN(q))/(e+b0+w*t)
    current=2*c1*l.real+w*s1*(1-abs(l)**2)
    z=2*((c1-w*s1*np.conj(l))*np.gradient(l,u,edge_order=2)).imag/current
    return simpson(z,x=u)
def ratio_tests():
    # P1 log ratios on a Cartesian patch. The chart and stretch law
    # supply the transverse operation. No graph embedding is inferred.
    h = .1
    x,y = np.meshgrid(np.arange(-15,16)*h,np.arange(-15,16)*h,indexing="ij")
    def loop(u,box,scale=1.):
        a,b,c,d = box
        P = scale*np.exp(-u)
        # Integrated U differences equal the oriented log ratios.
        jx = np.log(P[:-1]/P[1:])
        jy = np.log(P[:,:-1]/P[:,1:])
        circ = (jx[a:b,c].sum()+jy[b,c:d].sum()
                -jx[a:b,d].sum()-jy[a,c:d].sum())
        equal(circ,0.)
        dx = (jx[1:,1:-1]+jx[:-1,1:-1])/(2*h)
        dy = (jy[1:-1,1:]+jy[1:-1,:-1])/(2*h)
        # Integrate the Levi-Civita comparison along all four sides.
        def line(v):
            return (v.sum()-.5*(v[0]+v[-1]))*h
        return (line(dy[a-1:b,c-1])-line(dx[b-1,c-1:d])
                -line(dy[a-1:b,d-1])+line(dx[a-1,c-1:d]))
    A0 = .01
    box = (5,25,10,20)
    # U=A0*(x^2-y^2)+const. The three coordinate planes through
    # the origin are totally geodesic in the supplied conformal metric.
    turns=[]
    for u,t in [(x*x-y*y,0.),(x*x,-.04),(-x*x,.04)]:
        f=.1+A0*u
        actual=loop(f,box)
        equal(actual,t)
        equal(loop(f,box,13),actual)
        equal(loop(f,(5,12,10,20))+loop(f,(12,25,10,20)),actual)
        turns.append(actual)
    print("Static saddle: ratio circulations 0, xy/xz/yz spatial turns (rad)",np.round(turns,7))
    # Spatially flat control: inversion pulls flat space back to W^2 I.
    v=np.array([.3,.6,.4])
    M=(np.eye(3)-2*np.outer(v,v)/(v@v))/(v@v)
    equal(M.T@M,np.eye(3)/(v@v)**2)
    print("Flat inversion check passed with nonconstant free stock")
    for s in (1,-1):
        ids = [0,3] if s==1 else [1,2]
        def block(a): return a[np.ix_(ids,ids)]
        for actual,target in [(A[0],X),(A[1],s*Y),(B,Z)]:
            equal(block(actual),target)
            equal(actual[np.ix_(ids,[i for i in range(4) if i not in ids])],0.)


def light(L=160.,height=HEIGHT,stretch=1.,omega=.4):
    # Continuum metric Maxwell TE. TM is the same equation for epsilon=mu.
    p = omega*SIN(TH)
    v1 = field(height,stretch)[2]
    k0,k1 = omega*COS(TH),np.sqrt((omega/v1)**2-p*p)
    def f(x,w):
        s=x/L
        v=field(height*s**3*(10-15*s+6*s**2),stretch)[2]
        return [w[1]/v,(v*p*p-omega**2/v)*w[0]]
    sol=solve_ivp(f,[L,0],[1.+0j,1j*v1*k1],method="DOP853",rtol=1.e-12,atol=1.e-14)
    assert sol.success
    y,d=sol.y[:,-1]
    incoming=(y+d/(1j*k0))/2
    R=abs((y-incoming)/incoming)**2
    trans=v1*k1/(k0*abs(incoming)**2)
    equal(R+trans,1.,1.e-9)
    assert trans>.999
    return np.arctan2(p,k1)-TH,R


def maxwell_grid(h,L=160.,height=HEIGHT,omega=.4):
    # One chosen spatial discretization for comparison, continuous time.
    v=field(profile(L,h,height))[2]
    s=omega*h
    def lead(q,speed):
        k=2*np.arcsin(np.sqrt((s/speed)**2-4*SIN(q/2)**2)/2)
        return k,np.arctan2(SIN(q),SIN(k))
    q=root(lambda z:lead(z[0],v[0])[1]-TH,s*SIN(TH)).x[0]
    k0,angle=lead(q,v[0])
    equal(angle,TH)
    k1,beta=lead(q,v[-1])
    edge=(v[:-1]+v[1:])/2
    ab=np.zeros((3,len(v)),complex)
    ab[1]=s*s/v-4*v*SIN(q/2)**2-np.r_[v[0],edge]-np.r_[edge,v[-1]]
    ab[0,1:]=edge
    ab[2,:-1]=edge
    ab[1,0]+=v[0]*np.exp(1j*k0)
    ab[1,-1]+=v[-1]*np.exp(1j*k1)
    rhs=np.zeros(len(v),complex)
    rhs[0]=2j*v[0]*SIN(k0)
    u=solve_banded((1,1),ab,rhs)
    trans=v[-1]*SIN(k1)*abs(u[-1])**2/(v[0]*SIN(k0))
    equal(abs(u[0]-1)**2+trans,1.,1.e-9)
    assert trans>.999
    return beta-angle


def packet(m,h):
    # Finite spread in BOTH speed and heading. The observable traces
    # momentum after transmission. No assumed path or fitted spin angle.
    z,p=np.polynomial.hermite.hermgauss(5)
    z=z*np.sqrt(2)
    spin=0j
    ref=0j
    weight=0.
    for i,du in enumerate(z):
        for j,da in enumerate(z):
            speed=SPEED+.018*du
            th=TH+.024*da
            w=p[i]*p[j]/np.pi
            row=scatter(m,h,angle=th,speed=speed)
            a,b=row[-1]
            spin+=w*np.sqrt(a*b)*np.exp(1j*row[0])
            weight+=w*(a+b)/2
            ref+=w*np.exp(1j*transport(angle=th,speed=speed)[0])
    assert abs(spin)/weight>.99
    return np.angle(spin),np.angle(ref),abs(spin)/weight


def leading(m,h,height=HEIGHT,g=1.,w=r):
    # Keep linear Wilson contributions in the symbol and current.
    delta = w*h
    u=np.linspace(0,height,1025)
    N,W,v=field(u,g)
    energy=m/np.sqrt(1-SPEED**2/(1+delta*m))
    e=energy/v
    D=m*W
    K2=(e**2-D**2)/(1+delta*D)
    py=np.sqrt(K2[0])*SIN(TH)
    px=np.sqrt(K2-py*py)
    numerator=(1+g)*e+g*D
    return simpson(-(py/px)*numerator/((e+D+delta*K2/2)*(1+delta*D)),x=u)


def slope_test():
    gamma=1/np.sqrt(1-SPEED**2)
    coeff=(gamma+1)/2+gamma**2/(gamma+1)
    print(f"Weak-profile Wilson coefficient {coeff:.9f}")
    diffs=[]
    for h in (.125,.0625,.03125,.015625):
        x=adiabatic(.4,h)
        y=leading(.4,h)
        diffs.append(abs(ANGLE(x-y)))
    print("First-order symbol vs full adiabatic turn, degrees",np.round(diffs,9))
    assert all(3.7<a/b<4.3 for a,b in zip(diffs,diffs[1:]))
    equal(leading(.4,0.),transport()[0])
    # Actual scattering with a small profile. Antisymmetrize in both
    # the Wilson coefficient and profile sign to isolate the mixed term.
    for h in (.125,.0625,.03125):
        amp=.001
        odd=sum(i*j*scatter(.4,h,height=i*amp,w=j*r)[0]
                for i in (1,-1) for j in (1,-1))/4
        numeric=odd/(np.tan(TH)*r*.4*h*amp)
        print(f"  h={h:.5f}, mixed coefficient from scattering {numeric:.8f}")
    assert abs(numeric-coeff)<.001


def main():
    ratio_tests()
    slope_test()
    target=transport()
    print("Continuum parallel spin and ray turns (deg)",np.round(ANGLE(target),8))
    print("mass  spacing    spin(deg)    ray(deg)     spin-WKB(deg)    reflection")
    maxerr=0.
    for m in (.4,.8):
        errors=[]
        for h in (.25,.125,.0625,.03125,.015625):
            s,ray,R,err,polar,_=scatter(m,h)
            maxerr=max(err,maxerr)
            a=adiabatic(m,h)
            print(f"{m:.1f}  {h:8.6f}   {ANGLE(s):11.7f}  {ANGLE(ray):11.7f}    {ANGLE(s-a):+.3e}       {R:.3e}")
            errors.append(s-target[0])
            assert abs(s-a)<2.e-7 and R<1.e-7 and polar<1.e-7
        assert all(1.8<x/y<2.1 for x,y in zip(errors,errors[1:]))
        limit=2*errors[-1]-errors[-2]
        assert abs(ANGLE(limit))<.001
        print(f"  two-finest linear extrapolation discrepancy {ANGLE(limit):+.7f} deg")
    print(f"Worst flux error in table {maxerr:.2e}")
    for m in (.4,.8):
        for h in (.125,.03125):
            s,ref,p=packet(m,h)
            print(f"Packet m={m} h={h}: spin {ANGLE(s):.7f}, ray-average spin {ANGLE(ref):.7f}, contrast {p:.8f}")
    equal(scatter(.4,.125,height=0.)[:2],[0.,0.])
    equal(scatter(.4,.125,angle=-TH)[:2],-np.array(scatter(.4,.125)[:2]))
    equal(scatter(.4,.125,angle=0.)[:2],[0.,0.])
    print("Flat, reversed and normal incidence controls passed")
    for L in (80.,160.,320.):
        d=scatter(.4,.125,L=L)[0]-adiabatic(.4,.125)
        print(f"Layer width {L:g} spin-WKB {ANGLE(d):+.8f} deg")
    for w in (.5,.25,-.5):
        d=scatter(.4,.0625,w=w)[0]-target[0]
        print(f"Wilson r={w:+.2f} residual {ANGLE(d):+.7f} deg")
        assert d*w>0
    s0,ray0=transport(stretch=0.)
    test=scatter(.4,.03125,stretch=0.)
    assert abs(test[0]-s0)<.0003
    print(f"Same ratios, clock only: target spin {ANGLE(s0):.7f}, C6 {ANGLE(test[0]):.7f}, ray {ANGLE(ray0):.7f} deg")
    a,R=light()
    equal(a,np.arcsin(SIN(TH)*np.exp(-2*HEIGHT))-TH)
    print(f"Maxwell metric comparator {ANGLE(a):.8f} deg, reflection {R:.2e}")
    print("spacing    Maxwell grid    massless C6    (outgoing direction changes, deg)")
    for h in (.25,.125,.0625,.03125,.015625):
        b=maxwell_grid(h)
        c=scatter(0.,h)[1]
        print(f"{h:.6f}    {ANGLE(b):.8f}    {ANGLE(c):.8f}")
    assert max(abs(b-a),abs(c-a))<1.e-5
    print("All checks passed. Static prescribed layer, no experimental data.")


if __name__=="__main__":
    main()
