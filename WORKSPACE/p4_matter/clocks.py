"""Two-way clock comparison for a smooth interpolant of an axial C6 mode."""
import numpy as np
from scipy.integrate import quad
from matter import run


def compare(mode):
    q,w,rho,j,s=mode
    # h00=hxx=2U, h0x=-B U. Unit link centered at x=0.
    B=4*j/(rho+s)
    def radar(n):
        # n=+1 from left to right. Remote turnaround at t=0.
        def z(l):
            x=n*(l-.5)
            return np.exp(1j*q*x)*((2+n*B)*np.exp(-1j*w*(1-l))
                                  -(2-n*B)*np.exp(1j*w*(1-l)))
        diff=quad(z,0,1,complex_func=True)[0]
        # Remote held share relative to the mean of the two local readings.
        return np.exp(1j*q*n/2)-np.cos(w)*np.exp(-1j*q*n/2)-.5j*w*diff
    a,b=radar(1),radar(-1)
    assert abs(a-np.conj(b))<1e-12
    f=(a-b)/(4j*np.sin(q/2))
    assert abs(f.imag)<1e-12
    return f.real


if __name__=='__main__':
    print('mass, modes, two-way gradient / coordinate gradient, fraction opposed')
    for m,ks in ((.3,(1,3)),(.3,(0,2)),(.3,(1,5)),(.6,(2,4))):
        z=run(m=m,momenta=ks)
        q,w,r,j,s=z['mode']
        assert abs(compare((q,0,r,0,s))-1)<1e-12
        f=compare(z['mode'])
        a,b=z['trace'][400:].transpose(1,0,2)
        print(m,ks,round(f,8),np.mean((f*a)*b<0))
