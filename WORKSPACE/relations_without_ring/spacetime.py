"""Spacetime polar control, finite time regulator and continuous-time spectrum."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
from scipy.integrate import quad
from spatial import X,Y,Z,B,A,G,I,lift

M=.5
gammas=[B]+[-1j*B@a for a in A]


def kernel(nt,kind,angle=0.,anti=False,probe='wave',nx=3,beta=6.,gauge=None,ky=0.,kz=0.):
    # Periodic x, one transverse momentum slice with both y and z links.
    # nt time slices regulate the Euclidean interval beta. Not an inner ring.
    size=nx*nt
    t,x=np.indices((nt,nx)).reshape(2,-1)
    ids=np.arange(size).reshape(nt,nx)
    unit=np.eye(size)
    phase=2*np.pi*(x/nx+t/nt)
    ph=[np.zeros(size) for _ in range(4)]
    if probe=='wave':
        ph[2]=angle*np.cos(phase)
    elif probe=='time':
        ph[0]=angle*np.cos(2*np.pi*x/nx)*beta/nt
    elif probe=='mixed':
        ph[1]=angle*np.cos(2*np.pi*t/nt)
        ph[2]=angle*np.sin(phase)
        ph[0]=.7*angle*np.cos(2*np.pi*x/nx)*beta/nt
    else:
        raise ValueError(probe)
    ph[2]+=ky
    ph[3]+=kz
    if anti:
        ph[0]=ph[0]+np.pi*(t==nt-1)
    d=-M*np.eye(size*4,dtype=complex)
    for i,g in enumerate(gammas):
        src=np.roll(ids,-1,axis=i).ravel() if i<2 else ids.ravel()
        if gauge is not None:
            ph[i]=ph[i]+gauge-gauge[src]
        op=np.exp(1j*ph[i][:,None])*unit[src]
        diff=unit-(op+op.conj().T)/2
        kinetic=(op-op.conj().T)/2
        if i==0:
            w=nt/beta*diff
            kinetic=nt/beta*kinetic
        else:
            w=.5*diff if kind=='C' else (2/9)*diff@diff
        d+=np.kron(g,kinetic)+np.kron(I,w)
    c=np.kron(G,unit)
    h=c@d
    assert norm(h-h.conj().T)<1e-11
    return h,c


def polar(h,c,depth=None,scale=None):
    vals,vec=eigh(h)
    assert min(abs(vals))>.05
    s=np.sign(vals) if depth is None else np.tanh(depth*np.arctanh(vals/scale))
    return M*(np.eye(len(h))+c@((vec*s)@vec.conj().T))


def mass_test(kind,probe):
    # At zero external four-momentum the constant spinors span the kernel.
    nt=6
    size=3*nt
    p=np.kron(I,np.ones((size,1))/np.sqrt(size))
    h,c=kernel(nt,kind)
    d=polar(h,c)
    assert norm(d@p)<1e-11
    g=np.linalg.pinv(d,rcond=1e-10)
    def obs(e):
        up=polar(*kernel(nt,kind,e,False,probe))
        dn=polar(*kernel(nt,kind,-e,False,probe))
        d1=(up-dn)/(2*e)
        d2=(up+dn-2*d)/(2*e**2)
        return d1,d2
    d1,d2=[(4*a-b)/3 for a,b in zip(obs(.001),obs(.002))]
    assert norm(p.conj().T@d1@p)<1e-8
    out=np.array([np.trace(p.conj().T@v@p).real/4 for v in (d2,-d1@g@d1)])
    print(kind,probe,'contact, exchange, sum',*['%.10g'%z for z in (*out,sum(out))])
    assert max(abs(out))>.0001 and abs(sum(out))<2e-8


def static_tests(kind):
    nt=6
    h,c=kernel(nt,kind,.21,True,'mixed')
    d=polar(h,c)
    inv=np.linalg.inv(d)-np.eye(len(d))/(2*M)
    gauge=np.random.default_rng(27).normal(size=nt*3)
    u=np.kron(I,np.diag(np.exp(1j*gauge)))
    d2=polar(*kernel(nt,kind,.21,True,'mixed',gauge=gauge))
    errs=[norm(c@d+d@c-d@c@d/M),norm(c@inv+inv@c),norm(d2-u@d@u.conj().T)]
    assert max(errs)<1e-10
    print(kind,'GW, inverse anticommutator, gauge errors',*['%.4g'%v for v in errs])


def response(kind,nt,depths):
    # Include all y,z momenta of a 3^3 periodic spatial box.
    # Reuse each eigensystem across approximation depths.
    scale=8+2*nt/6
    actions=np.zeros((len(depths),3))
    gw=np.zeros(len(depths))
    for y in (0,1,-1):
        for z in (0,1,-1):
            for j,amp in enumerate((0.,.12,-.12)):
                h,c=kernel(nt,kind,amp,True,'wave',ky=y*2*np.pi/3,kz=z*2*np.pi/3)
                vals,vec=eigh(h)
                assert max(abs(vals))<scale and min(abs(vals))>.05
                for row,depth in enumerate(depths):
                    sv=np.sign(vals) if depth is None else np.tanh(depth*np.arctanh(vals/scale))
                    d=M*(np.eye(len(h))+(c@vec*sv)@vec.conj().T)
                    actions[row,j]+=np.linalg.slogdet(d)[1]
                    gw[row]=max(gw[row],M*max(abs(1-sv**2)))
    results=(2*actions[:,0]-actions[:,1]-actions[:,2])/(.12**2*6*27)
    print(kind,'time samples',nt,'fixed interval 6, depth, max GW norm, even action response')
    for depth,err,val in zip(depths,gw,results):
        print(depth,'%.8g %.10g'%(err,val))
    if len(depths)>1:
        assert abs(results[-2]-results[-1])<1e-7


def spectrum():
    # Check the Stieltjes representation for the scalar factor of the
    # contact-subtracted propagator. t=threshold^2+y^2.
    for kind in 'CQ':
        for x in (.2,1.3,2.5,np.pi):
            w=lift(1-np.cos(x),kind)-M
            s2=np.sin(x)**2
            threshold=s2+w*w
            pole=max(-w/M,0.)
            for p0 in (.13,.9,4.):
                z=p0**2
                g=(np.sqrt(z+threshold)-w)/(2*M*(z+s2))
                def integrand(y):
                    return y*y/(np.pi*M*(w*w+y*y)*(z+threshold+y*y))
                value=quad(integrand,0.,np.inf,epsabs=1e-12)[0]+pole/(z+s2)
                assert abs(value-g)<1e-10
            print(kind,'k %.5f pole weight %.6g continuum edge %.6g'%(x,pole,np.sqrt(threshold)))


if __name__=='__main__':
    for k in 'CQ':
        static_tests(k)
        for probe in ('wave','time','mixed'):
            mass_test(k,probe)
        response(k,6,[4,8,16,32,64,128,256,None])
        for nt in (12,24):
            response(k,nt,[None])
    spectrum()
