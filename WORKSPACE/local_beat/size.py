"""One-dimensional C6/P7f bound-state test in a homogeneous patch."""
import numpy as np
from scipy.optimize import brentq
from beat import R,CAL,data,infer

def bound(m,N,power,g=.5,n=8192):
    # E=N*e. In H/N the kinetic and Wilson terms have coefficient 1/W.
    # A single local upper-component attraction has strength g/W**power.
    W=1/N
    k=2*np.pi*np.fft.fftfreq(n)
    a=m+R*(1-np.cos(k))/W
    b=np.sin(k)/W
    v=g/W**power
    def green(e):
        den=a*a+b*b-e*e
        return (a+e)/den,b/den
    def residual(e):
        return v*green(e)[0].mean()-1
    e=brentq(residual,-m*.99999999,m*.99999999,xtol=1e-15)
    up,down=np.fft.ifft(green(e),axis=1)
    norm=np.sqrt(np.vdot(up,up).real+np.vdot(down,down).real)
    up/=norm
    down/=norm
    # Independent nearest-neighbor real-space check, including impurity.
    def derivative(y):
        return (np.roll(y,-1)-np.roll(y,1))/(2j*W)
    def diagonal(y):
        return m*y+R/W*(y-(np.roll(y,-1)+np.roll(y,1))/2)
    u=diagonal(up)+derivative(down)-e*up
    u[0]-=v*up[0]
    d=derivative(up)-diagonal(down)-e*down
    err=np.linalg.norm(np.r_[u,d])
    assert err<1e-9
    prob=abs(up)**2+abs(down)**2
    x=np.minimum(np.arange(n),n-np.arange(n))
    width=np.sqrt(prob@(x*x))
    # Gap to the undisturbed bulk band edge, not another bound eigenstate.
    return np.array([width,W*width,N*(m-e),N*e,err])

if __name__=='__main__':
    print('true mass, power, N | proper flat width, reference ratio, proper ratio, binding gap ratio, gap ratio/N, residual, finite-size change')
    for true in (.2,.05,.01,.005):
        y=data(CAL,true,.65)
        m,_,_=infer(y[1:]-y[0])
        for power in (1,0):
            base=bound(m,1,power)
            for N in (1,.99,.9,.75):
                z=bound(m,N,power)
                doubled=bound(m,N,power,n=16384)
                diff=max(abs(doubled[:4]/z[:4]-1))
                ratio=z[:3]/base[:3]
                print(true,power,N,*np.round([base[1],*ratio,ratio[2]/N],8).tolist(),
                      format(z[-1],'.2g'),format(diff,'.2g'))
