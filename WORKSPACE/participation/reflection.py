"""A C8-shaped input and two conditional one-port responses.
Units: opening width = 1. Optical carrier is much higher than all widths.
"""
from math import pi
import numpy as np
from scipy.integrate import quad

v = .18
assert 0 < v < .25


def density(w):
    return v*v/(2*pi*((w*w-v*v)**2+w*w/4))


def average(f):
    # Fold the negative-frequency envelope onto the positive half.
    return quad(lambda w: density(w)*(f(w)+f(-w)),0,np.inf,
                epsabs=3.e-12,epsrel=3.e-12,limit=300)[0]


def r(x):
    return (1j*x-1)/(1j*x+1)


def response(width,shift=1):
    def h(w):
        x=2*w/width
        return r(x+shift)*r(x-shift).conjugate()
    z = average(lambda w:h(w).real)+1j*average(lambda w:h(w).imag)
    z2 = average(lambda w:(h(w)**2).real)
    p1,p2 = (1-z.real)/2,(1-z2)/2
    dwell = average(lambda w:4/(1+(2*w/width+shift)**2))
    assert np.isclose(dwell,average(lambda w:4/(1+(2*w/width-shift)**2)))
    if shift==1:
        assert np.isclose(p1,average(lambda w:4/(4+(2*w/width)**4)))
    return p1,p2,(1-(z*z).real)/2,dwell


if __name__=='__main__':
    assert abs(average(lambda w:1)-1)<1e-11
    for a in (0,.25,.5,1,2,3):
        h=r(a)*r(-a).conjugate()
        phase=quad(lambda x:4/(1+x*x),0,a)[0]
        assert np.isclose(h,np.exp(-1j*phase))
        assert np.isclose((1-h.real)/2,4*a*a/(1+a*a)**2)
    print('Exact center: linewidth, carrier, mark probability, omega*tau')
    for k,omega in [(1,1000),(2,1000),(1,2000),(2,2000)]:
        print(k,omega,1,2*omega/k)
    print('v=.18, shift=1. width ratio, one hit, same reflected packet twice, two independent packets, kappa*tau')
    for k in (.05,.1,.25,.5,1,2,5,10,50):
        print(f'{k:5g}',*(f'{x:.9f}' for x in response(k)))
    print('width ratio 1. shift ratio, one hit, same packet twice, independent packets, kappa*tau')
    for a in (0,.5,.9,1,1.1,1.5,2):
        print(f'{a:5g}',*(f'{x:.9f}' for x in response(1,a)))
