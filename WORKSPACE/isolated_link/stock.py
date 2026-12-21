"""Which interpretation of P1 admits hidden repeated motion?"""
from math import log
import numpy as np

def main():
    # Optional conservative link. q=A-stock minus midpoint; j is outward.
    # qdot=-j, jdot=omega^2 q. Time not supplied by a place.
    theta=np.arange(8192)*2*np.pi/8192
    x=1.5*np.cos(theta)
    print('frequency, mean net, mean abs current, mean x*j, mean x*P1, peak j')
    for omega in (.25,1.,4.):
        j=1.5*omega*np.sin(theta)
        required=np.log((3+x)/(3-x))
        assert np.allclose(x*x+(j/omega)**2,1.5**2)
        assert abs(np.mean(x*j))<1.e-13 and np.mean(x*required)>0
        assert np.allclose(j[1:],-j[:0:-1])
        print(omega,*np.round([j.mean(),np.mean(abs(j)),np.mean(x*j),np.mean(x*required),max(j)],9))
    # Integer jump control, one unit. At 2-1 only one direction is allowed.
    # At stationarity the average of x*J equals half the jump activity.
    print('instantaneous jumps, x times conditional P1, half activity at 2-1',log(2)/2,log(2)/2)
    # Distinct clocks: mark all arrivals, or only new durable commits.
    for b in (1,2,6):
        print('free budget incl 1 protected, maximum paired paid returns at delta=.01 and two renewals each',
              b,(b-1)*50)
if __name__=='__main__': main()
