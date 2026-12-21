"""A pair of independently available ends, versus correlated gates and lossless lines."""
import numpy as np
from scipy.stats import nbinom
from math import sqrt

def readiness(n):
    # Both ends ready if shares of reference stock are below independent thresholds.
    # Extremal couplings use the same draw / one reflected draw.
    return max(2*n-1,0),n*n,n

def passage(n, length):
    p=n*n
    # A marker takes one step right on success. Bin absorbed first passages by tick.
    state=np.zeros(length)
    state[0]=1
    arrival=[]
    for i in range(4*length+80):
        arrival.append(p*state[-1])
        state=(1-p)*state+p*np.r_[0.,state[:-1]]
    t=np.arange(1,len(arrival)+1)
    assert np.allclose(arrival,nbinom.pmf(t-length,length,p),atol=1e-13)
    mean=t@arrival
    sd=sqrt((t-mean)**2@arrival)
    assert np.isclose(mean,length/p) and np.isclose(sd,sqrt(length*(1-p))/p)
    print('hops',length,'mean rms-width first-tick mass before-mean mass',
          *np.round([mean,sd],6),f'{arrival[length-1]:.6g}',round(sum(arrival[:int(np.ceil(length/p))-1]),6))

def two_port(rate, Y, freq=1e-6):
    # For signed right/left data, field = r+l, flux = Y(r-l).
    # Pulses acquire opposite phases across one relation at a fixed frequency.
    S=np.array([[1.,1.],[Y,-Y]])
    T=S@np.diag(np.exp(1j*np.array([1,-1])*freq/rate))@np.linalg.inv(S)
    A=freq/T[0,1].imag
    M=T[1,0].imag/freq
    assert abs(A-Y*rate)<1e-7 and abs(M-Y/rate)<1e-7
    return A,M

def reflection(Y):
    # Impose field and flux continuity on a step from vacuum; no return from infinity.
    # Repeat on a finite slab, adding successive delayed copies from internal bounces.
    r,t=np.linalg.solve([[1.,-1.],[-1.,-Y]],[-1.,-1.])
    assert abs(r*r+Y*t*t-1)<1e-12
    out=[t*(1-r)*r**(2*j) for j in range(20)]
    assert abs(sum(out)-1)<1e-12
    return r,t,out[0],out[1]

def main():
    n=.8
    print('min independent synchronized',np.round(readiness(n),6))
    for d in (8,64,256):
        passage(n,d)
    print('rule A M reflected entry first-through second-through')
    p=n*n
    for name,Y in [('fixed-quantity',p),('fixed-ratio',1.),('fixed-stiffness',1/p)]:
        print(name,*np.round([*two_port(p,Y),*reflection(Y)],6))
    print('off-reference P/P0, N, ready fraction, speed, P7a weak speed')
    for stock in (.9,1.,1.1):
        f=stock*n
        print(*np.round([stock,n,f,f*f,n*f],6))
    print('N, independent rate, spherical target speed, inferred A and M, spherical A and M, needed corr')
    for n in (.99,.9,.8,.5):
        W=4/(1+n)**2
        rate=n*n
        A,M=two_port(rate,1/rate)
        corr=(n/W-rate)/(n*(1-n))
        assert np.isclose(corr,(1-n)/4)
        print(*np.round([n,rate,n/W,A,M,n*W,W**3/n,corr],7))
    # Long waves on an equal three-axis star of lines. Sum currents at a node.
    print('long-wave cubic speed, axial rate, diagonal one-hop speed bound')
    for n in (1.,.8):
        k=.001
        p=n*n
        omega=p*np.arccos((np.cos(k)+2)/3)
        assert abs(omega/k-p/sqrt(3))<1e-7
        print(*np.round([omega/k,p,1/sqrt(3)],7))
    print('eight-hop support by time four',0.,'old substeps',.5**16)
if __name__=='__main__':
    main()
