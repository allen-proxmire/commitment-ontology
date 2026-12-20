"""Causal free response, positive spectral weights and a conservative half-line."""
import numpy as np
from scipy.integrate import quad
from scipy.special import j1
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial.legendre import leggauss

M=.5


def kernel(k,kind):
    t=1-np.cos(k)
    w=(t/2 if kind=='C' else 2*t*t/9)-M
    return np.sin(k),w


def target(s,l,w):
    return (np.sqrt(s*s+l*l+w*w)-w)/(2*M*(s+1j*l))


def continuum(l,w,kind):
    om=np.hypot(l,w)
    # Laplace inversion includes delta(t)/(2M) at zero, handled separately.
    def regular(t):
        if t<0:
            return 0j
        def body(u):
            return np.exp(1j*l*u)*(om*j1(om*u)/u if u else om**2/2)
        integral=quad(body,0,t,complex_func=True,epsabs=2e-11)[0]
        return np.exp(-1j*l*t)*(-w-1j*l+integral)/(2*M)
    for s in [1.2,.9+.7j]:
        direct=1/(2*M)+quad(lambda t:np.exp(-s*t)*regular(t),0,50,
                             complex_func=True,epsabs=2e-10)[0]
        weight=max(-w/M,0.)
        def integrand(y):
            return (y*y/(np.pi*M*(w*w+y*y)))*(s-1j*l)/(s*s+om*om+y*y)
        spectral=weight/(s+1j*l)+quad(integrand,0,np.inf,complex_func=True)[0]
        assert max(abs(direct-target(s,l,w)),abs(spectral-direct))<1e-8
    print(kind,'lambda w, regular kernel at t=-1, .5, 4, 12',round(l,5),round(w,5),
          *[complex(round(regular(t).real,6),round(regular(t).imag,6)) for t in (-1,.5,4,12)])
    print('total spectral weight for cutoffs 2, 8, 32',
          *['%.6f'%(weight+(c-abs(w)*np.arctan2(c,abs(w)))/(np.pi*M)) for c in (2,8,32)])


def finite(l,w,length,h,s):
    # Piecewise linear finite elements in the upper half-line channel,
    # Dirichlet at the distant endpoint. Midpoint D=d/dx-w. Lumped norm.
    n=round(length/h)
    left=(-1/h-w/2)*np.ones(n)
    left[0]*=np.sqrt(2)
    right=(1/h-w/2)*np.ones(n-1)
    diag=left*left+np.r_[0.,right*right]+s*s+l*l
    off=left[:-1]*right
    for i in range(n-2,-1,-1):
        diag[i]-=off[i]**2/diag[i+1]
    return (s-1j*l)/(M*h*diag[0])


def closed(l,w,n=120,h=.08):
    # Basis order upper(0), lower(0), upper(1), lower(1), ...
    off=np.tile([-1/h-w/2,1/h-w/2],n)[:-1]
    off[0]*=np.sqrt(2)
    diag=np.tile([l,-l],n)
    energies,u=eigh_tridiagonal(diag,off)
    index=np.arange(2*n)
    psi=np.exp(-((index-6)/4)**2+1j*.44*index)
    psi/=np.linalg.norm(psi)
    coeff=u.T@psi
    ts=np.linspace(0,36,721)
    waves=u@(np.exp(-1j*energies[:,None]*ts)*coeff[:,None])
    hw=diag[:,None]*waves
    hw[1:]+=off[:,None]*waves[:-1]
    hw[:-1]+=off[:,None]*waves[1:]
    prob=abs(waves)**2
    energy=(waves.conj()*hw).real.sum(axis=0)
    dp=2*(waves.conj()*hw).imag
    current=-2*off[:,None]*(waves[:-1].conj()*waves[1:]).imag
    div=np.diff(np.pad(current,((1,1),(0,0))),axis=0)
    errs=[max(abs(prob.sum(axis=0)-1)),np.ptp(energy),np.max(abs(dp+div))]
    assert max(errs)<2e-10
    print('norm, energy, continuity residual',*['%.4g'%x for x in errs],
          'probability range first ten cells',round(prob[:20].sum(axis=0).min(),5),
          round(prob[:20].sum(axis=0).max(),5))
    # Gauge covariance of a directed inner link. Compare phases at both ends.
    phase=np.exp(1j*np.sin(index*.31))
    new=phase[:,None]*waves
    hop=phase[:-1]*off*phase[1:].conj()
    assert np.max(abs(-2*(new[:-1].conj()*hop[:,None]*new[1:]).imag-current))<1e-10


def interference():
    # Pole and one positive-energy packet approximated by a single spectral bin.
    l,w=kernel(.4,'Q')
    es=np.array([l,np.sqrt(l*l+w*w+1.)])
    read=np.ones(2)/np.sqrt(2)
    pair=np.column_stack([np.array([1,1j*c])*np.exp(-1j*c*np.pi/4)/np.sqrt(2)
                          for c in (1,-1)])
    assert np.max(abs(abs(pair)**2-.5))<1e-14
    assert abs(np.diff(read@pair)[0])<1e-14
    time=np.pi/(2*np.diff(es)[0])
    outcome=abs(read@(np.exp(-1j*time*es)[:,None]*pair))**2
    assert np.allclose(outcome,[1.,0.])
    print('same records and visible amplitude',read@pair,'energy',es@abs(pair)**2)
    print('later readout t=%.7g'%time,outcome)
    # The two histories persist for narrow continuum packets.
    for width in (.1,.02,.004):
        u,wts=leggauss(48)
        band=np.sqrt(l*l+w*w+(1+width*u)**2)
        propagator=np.array([np.exp(-1j*l*time),wts@np.exp(-1j*band*time)/2])
        print('packet half-width',width,abs(read@(propagator[:,None]*pair))**2)


def space(kind,t):
    # Axial response in the other two zero-momentum sectors.
    size=2048
    l,w=kernel(2*np.pi*np.arange(size)/size,kind)
    om=np.hypot(l,w)
    pole=np.maximum(-w/M,0.)*np.exp(-1j*l*t)
    nodes,wt=leggauss(92)
    u=(nodes+1)*t/2
    body=np.exp(1j*l[:,None]*u)*om[:,None]*j1(om[:,None]*u)/u
    reg=np.exp(-1j*l*t)*(-w-1j*l+body@(wt*t/2))/(2*M)
    print(kind,'time',t,'absolute axial amplitudes at 0,4,8,12,16,24,32')
    for name,x in [('pole',pole),('full',reg)]:
        print(name,*['%.5g'%a for a in abs(np.fft.ifft(x))[[0,4,8,12,16,24,32]]])


if __name__=='__main__':
    for kind in 'CQ':
        for k in (.4,2.6):
            l,w=kernel(k,kind)
            continuum(l,w,kind)
            exact=target(.21+.3j,l,w)
            errors=[abs(finite(l,w,60,h,.21+.3j)-exact) for h in (.2,.1,.05,.025)]
            print('boundary resolvent errors',*['%.5g'%e for e in errors])
            assert errors[-1]<.03*errors[0]
            closed(l,w)
        space(kind,4.)
    interference()
