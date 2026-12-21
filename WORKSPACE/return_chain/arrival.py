"""Causal pulse propagation. Time measured on the source clock, 1/Gamma units."""
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov
from scipy.optimize import brentq
from chain import v,tail


class Arrival:
    def __init__(self,m,k=1):
        # C=-i R, S and R real, plus one causal low-pass per conversion.
        # Constant phases do not affect the single-port intensity.
        s=k/2
        a=np.zeros((m+2,m+2))
        a[:2,:2]=[[0,-v],[v,-.5]]
        for j in range(2,m+2):
            a[j,j-1]=s
            a[j,j]=-s
        g=np.zeros_like(a)
        g[-1,-1]=-1
        self.a=a
        self.obs=solve_continuous_lyapunov(a.T,g)
        self.total=self.obs[0,0]
        assert np.isclose(self.total,tail(m,k),rtol=1e-10)

    def cdf(self,t,delay=0):
        if t<=delay:
            return 0.
        z=expm(self.a*(t-delay))[:,0]
        return self.total-z@self.obs@z

    def quantile(self,q):
        return brentq(lambda t:self.cdf(t)-self.total*q,0.,2000.)


if __name__=='__main__':
    print('m filters, total probability, 10%, 50%, 90% arrival times after geometric delay')
    for m in (0,1,2,4,8,16,32,64):
        arr=Arrival(m)
        print(m,*(f'{y:.7f}' for y in [arr.total]+[arr.quantile(q) for q in (.1,.5,.9)]))
    print('eight conversions, static stations x=1,...,8, c=1. t, probability of complete return by t')
    arr=Arrival(8)
    for t in (0,10,16,24,32,40,48,64,128):
        assert np.isclose(arr.cdf(t,16),arr.cdf(t-16))
        print(t,f'{arr.cdf(t,16):.8f}')
