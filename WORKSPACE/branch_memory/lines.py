"""Accessible one-line optical data without labeling the earlier photon by hand."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import hyp1f1
from scipy.integrate import quad
from junction import make

def report(n,swap=False):
    _,A,B=make(54)
    if swap: A,B=B,A
    rate=A[0]**3+B[0]**3
    a,b,c=A[0]**3/rate,B[0]**3/rate,A[1]**3/rate
    # Raw times of the first lines in the two distinct physical ladders.
    x,w=leggauss(n)
    times=(1+x)*40
    t=times[:,None]
    weight=np.sqrt(40*w)
    u=np.minimum(t,t.T)
    h=abs(t-t.T)
    def moment(k,l,x):
        return x**(k+1)/(k+1)*hyp1f1(k+1,k+2,l*x)
    first=[moment(k,a-.5,u) for k in range(3)]
    middle=[moment(k,(a-b)/2-.25,h) for k in range(2)]
    def reduced(p,q):
        def f(t):
            return np.exp(-t/4)*(p+q*t)
        l=np.exp(-a*(2*u+h)/2)*(p*p*first[0]+2*p*q*first[1]+q*q*first[2])
        m=f(u)*np.exp(-a*h/2-u/4)*((p+q*u)*middle[0]+q*middle[1])
        r=f(u)*f(u+h)*np.exp(-b*h/2)/b
        rho=a*b*(l+m+r)*np.exp(-c*h/2)
        assert abs((40*w)@rho.diagonal()-1)<1e-10
        for s,y in ((1,2),(4,5.2),(1.5,4)):
            def joint(i,j):
                return np.sqrt(a*b)*f(min(i,j))*np.exp(-.5*(a*max(i-j,0)+b*max(j-i,0)))
            test=sum(quad(lambda z:joint(s,z)*joint(y,z),i,j)[0]
                     for i,j in ((0,s),(s,y),(y,np.inf)))*np.exp(-c*(y-s)/2)
            assert abs(test-a*b*np.exp(-c*(y-s)/2)*(
                quad(lambda z:f(z)**2*np.exp(-a*(s+y-2*z)/2),0,s)[0]+
                quad(lambda z:f(s)*f(z)*np.exp(-(b*(z-s)+a*(y-z))/2),s,y)[0]+
                f(s)*f(y)*np.exp(-b*(y-s)/2)/b))<1e-10
        return weight[:,None]*rho*weight[None,:]
    D,F=reduced(0,.25),reduced(1,-.25)
    if n==160:
        assert min(np.linalg.eigvalsh(D).min(),np.linalg.eigvalsh(F).min())>-1e-11
    return .5+np.sum(abs(np.linalg.eigvalsh(D-F)))/4

if __name__=='__main__':
    for B in (False,True):
        for n in (80,160,320,480):
            p=report(n,B)
            print('first line of',('B' if B else 'A'),n,'optimal discrimination',p)
            if n==480: assert abs(prev-p)<.00005
            prev=p
