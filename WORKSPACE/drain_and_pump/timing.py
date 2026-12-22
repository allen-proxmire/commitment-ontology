"""The same net pressure can drive a regular threshold or a random first dispatch."""
from pump import *
from scipy.integrate import quad
from math import exp,log
import numpy as np

def first_window(a,b):
    # Probability that the first random dispatch has arrived, given none yet
    # at t=1. No more draws from L before the probe.
    v=log(1.5)/log(2)
    assert a<1
    return 1-exp(-v*max(0,b-1-.15))

def main():
    # Compare stationary two-pool dynamics starting at (2,1). During flight
    # both ends have 1 and no net pressure. Times below refer to steady means.
    T=1.
    D=.15
    H=T+D
    x=simulate(100*H)
    high=T/(2*H)
    mean=1+high
    rate=(1-high)*g(1)+high*g(2)
    assert np.allclose(np.array(x[-1][-4:])/(100*H),[rate,rate,mean,mean])
    print('period, fraction high, mean stock, true time-mean gain, gain at mean stock',
          *[round(q,10) for q in (2*H,high,mean,rate,g(mean))])
    print('fractional shortfall vs smooth level',round(1-rate/g(mean),10))
    # A rival with the same pre-event conditions decides whether to pay.
    # Exact measure of the set of check dates yielding different responses.
    l,u=pulse(.75)
    m,w=pulse(.25)
    assert 1<l<m<u<w<2.25
    width=u-l
    disparity=(m-l)+(w-u)
    print('check uniformly in [1,2.25), P paid early and late, fraction different',
          round(width/1.25,10),round((w-m)/1.25,10),round(disparity/1.25,10))
    print('optimal timing-aware guess vs count-only',round((1+disparity/1.25)/2,10),.5)
    n=5000
    p=np.array([[sample(a,t)[1].count for t in 1+(np.arange(n)+.5)*1.25/n] for a in (.25,.75)])
    assert abs((p[0]!=p[1]).mean()-disparity/1.25)<3/n
    assert abs(p[0].mean()-p[1].mean())<2/n
    # Post-selecting no dispatch by t=1 is a matched-state question.
    # Random waiting quoted below uses a fixed rate when balances are fixed.
    v=log(1.5)/log(2)
    for a in (.25,.75):
        z=a+v*(1-a)
        survive=exp(-z)
        prob=first_window(a,1.5)
        assert abs(prob-quad(lambda t:v*exp(-z-v*(t-1)),1,1.35)[0]/survive)<1e-12
        print('random starts, drain time, chance no dispatch by 1, conditional first arrival by 1.5',
              a,round(survive,10),round(prob,10))
    # Staged timing interpolates from exponential to regular dispatch.
    from scipy.special import gammaincc
    for n in (1,2,4,16,64,256,1024):
        result=[]
        for a in (.25,.75):
            z=a+v*(1-a)
            result.append(1-gammaincc(n,n*(z+.35*v))/gammaincc(n,n*z))
        print('stages, conditional first arrivals, difference',n,*[round(val,10) for val in (*result,result[1]-result[0])])
    # A finite mean exposure can conceal an exact timing difference.
    # A paired sequence of high and low samples never records an order if
    # only the terminal sum of gains is kept.
    assert abs(first_window(.25,1.5)-first_window(.75,1.5))<1e-12
if __name__=='__main__':
    main()
