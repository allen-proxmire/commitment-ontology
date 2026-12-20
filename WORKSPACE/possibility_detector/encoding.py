"""Band-limited coherent encoding into an ordinary charge plus a neutral photon."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.integrate import quad
from detector import masslift,p


def test(kind):
    # Fixed total ordinary momentum (p,0,0). Photon momentum (0,u,0).
    def lift(u):
        return masslift(1-np.cos(p),kind)+masslift(1-np.cos(u),kind)
    def E(u):
        return np.sqrt(np.sin(p)**2+np.sin(u)**2+lift(u)**2)
    def deriv(u):
        t=1-np.cos(u)
        return 1+np.sin(u)*(np.cos(u)+lift(u)*(.5 if kind=='C' else 4*t/9))/E(u)
    l=np.sin(p)
    w=lift(0)-.5
    edge=np.hypot(l,w)
    def F(y):
        return np.hypot(edge,y)
    def density(y):
        return y*y/(np.pi*.5*(w*w+y*y))*(1+l/F(y))/2
    cap=1.4
    def u_of(y):
        return brentq(lambda u:E(u)+u-F(y),0,1.5)
    start,end=u_of(0),u_of(cap)
    print(kind,'edge, photon interval',edge,start,end)
    assert start>0 and min(deriv(np.linspace(0,1.5,100)))>=1
    def y_of(u):
        return np.sqrt(max((E(u)+u)**2-edge**2,0.))
    def weight(u):
        y=y_of(u)
        # density(y) dy/du with a smooth pinch at the upper endpoint.
        return y*(E(u)+u+l)*deriv(u)/(np.pi*(w*w+y*y))*(1-y*y/cap**2)**4
    for time in (0.,1.,5.,20.,80.):
        target=quad(lambda y:density(y)*(1-y*y/cap**2)**4*np.exp(-1j*F(y)*time),
                    0,cap,complex_func=True,epsabs=1e-12)[0]
        obs=quad(lambda u:weight(u)*np.exp(-1j*(E(u)+u)*time),
                 start,end,complex_func=True,epsabs=1e-12)[0]
        print('t',time,'weight or correlation',target,'error %.4g'%abs(target-obs))
        assert abs(target-obs)<1e-9
    # A reference uniform in energy over [0,width]. Optimal visibility for
    # measurements that commute with total energy on one pulse pair.
    delta0=edge-E(0)
    delta1=F(cap)-E(0)
    def cdf(y):
        return quad(lambda z:density(z)*(1-z*z/cap**2)**4,0,y,epsabs=1e-12)[0]
    norm=cdf(cap)
    for width in (.1,.5,1.,2.,3.,8.):
        top=np.sqrt(max(0,min(cap**2,(width+E(0))**2-edge**2)))
        vis=(max(0,width-delta1)+quad(lambda z:np.sqrt(cdf(z)/norm)*z/F(z),
                                      0,top,epsabs=1e-10)[0])/width
        print('reference width',width,'pulse success %.8f'%((1+vis)/2))
        assert 0<=vis<=1 and (vis==0)==(width<=delta0)
    # Gram matrix at distinct times. Strict positive definiteness follows
    # from the positive weight on an interval. Finite-window effective rank.
    x,g=leggauss(320)
    y=(x+1)*cap/2
    weights=cap/2*g*density(y)*(1-y*y/cap**2)**4
    for span in (10,40,160):
        a=np.exp(-1j*np.outer(np.linspace(0,span,120),F(y)))*np.sqrt(weights)
        vals=np.linalg.eigvalsh(a@a.conj().T)[::-1]
        print('span',span,'modes for 99.99% sampled trace',
              1+np.searchsorted(np.cumsum(vals),.9999*vals.sum()))


if __name__=='__main__':
    for k in 'CQ':
        test(k)
