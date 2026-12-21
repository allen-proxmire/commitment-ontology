"""Ancestry requirements and a shared recoil mode that can fake a switch."""
from fork import make,arms,threshold
import numpy as np

def kick(k,theta,sigma):
    e,a,b=make(k)
    ka=e+a.sum()
    kb=b.sum()
    return np.exp(-.5*sigma**2*abs(ka+np.exp(1j*theta)*kb)**2)

if __name__=='__main__':
    h=arms(54)
    joint=threshold(h,50,True)
    separate=threshold(h,50,False)
    print('terminal contrast gap, minimum input trace distance given common future')
    print(separate-joint,(separate-joint)/2)
    for k in (46,49,50,54,60):
        e,a,b=make(k)
        print('K, directed kicks 1 and 2',k,e+sum(a),sum(b))
        for sigma in (2.,4.):
            print('sigma, recoil factor near coincidence, quarter period, half period',
                  sigma,*[kick(k,t,sigma) for t in (0.,np.pi/2,np.pi)])
            # Average over uniform relative phases checked against I0 expression.
            t=np.arange(1024)*2*np.pi/1024
            x=(e+sum(a))*sigma
            y=sum(b)*sigma
            assert abs(kick(k,t,sigma).mean()-np.exp(-.5*(x*x+y*y))*np.i0(x*y))<1.e-12
    # Two equally likely input preparations followed by the same physical
    # channel cannot create a larger contrast gap than twice the trace distance.
    for overlap in (0.,.6,.9,.95,.99,1.):
        dist=np.sqrt(1.-overlap**2)
        print('pure program overlap, max gap bound',overlap,min(2.,2*dist))
    print('max pure program overlap allowing model contrast gap',
          np.sqrt(1-((separate-joint)/2)**2))
