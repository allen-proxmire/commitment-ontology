"""What a smooth transition or a miscalibrated counter would do."""
import numpy as np
from scipy.special import expit
from compare import settings,levels,Ngrid
from counter import data,base

def kl(p,q):
    return p*np.log(p/q)+(1-p)*np.log((1-p)/(1-q))

def law(d,t,cfg,scale=0.):
    P,H=data(d,t,settings=cfg)
    z=P[levels].sum(axis=1)
    delta=Ngrid[None,:]-.5-np.arange(61)[:,None]
    f=(delta>0).astype(float) if scale==0 else expit(delta/scale)
    return z,.5+(H[levels]@f)/z[:,None]/4

if __name__=='__main__':
    n=np.where(Ngrid==50)[0][0]
    shots=20000
    fixed=[law(*x,base) for x in settings]
    for s in (.1,.2,.5,1.,2.):
        div=0.
        for x,(z,p) in zip(settings,fixed):
            _,q=law(*x,base,s)
            div+=shots*z@kl(p[:,n],q[:,n])
        print('logistic width, joint KL, upper bound on equal-prior success',s,div,
              min(1.,.5*(1+np.sqrt(div/2))))
    print('generating N=50, fit with base calibration: actual skip dark, best N, minimum KL')
    for a,b in ((.005,.003),(.015,.01),(.02,.015),(.04,.02)):
        div=np.zeros(len(Ngrid))
        for x,(_,q) in zip(settings,fixed):
            z,p=law(*x,dict(base,skip=a,dark=b))
            div+=shots*z@kl(p[:,n,None],q)
        print(a,b,Ngrid[div.argmin()],min(div))
