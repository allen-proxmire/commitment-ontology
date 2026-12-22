"""Sensitivity tests for the live pair. No stochastic trajectory sampling."""
from dataclasses import replace
from itertools import product,permutations
from pair import Model,paths,experiment,due
import numpy as np

def show(m,T=2.95):
    print('p history | weight first-request funded transfers-arrived first-paid-by-7 B-count-by-7')
    for p in (1,0,.5):
        grouped={}
        for r in paths(p,m):
            t,ok,_,arrived=r['first']
            key=(r['hist'][:2],round(t,6),int(ok),arrived,round(r['paid'] or -1,6),r['n'][1])
            grouped[key]=grouped.get(key,0)+r['prob']
        for (hist,*data),w in grouped.items():
            print(p,hist,w,*data)

def cdf(m):
    r=[list(paths(p,m)) for p in (1.,0.,.5)]
    print('deadline | localized, coherent')
    for t in (2.5,2.6,2.62,2.63,2.65,2.8,2.95,3.1,3.25,3.5,4.,5.,7.):
        a,b,c=[sum(x['prob'] for x in z if due(x,t)) for z in r]
        print(t,.5*(a+b),c)

def sweep(clock,weighted=False):
    # Same initial condition for both ensembles at each point.
    runs=[]
    for k,delay,F,pa,pb in product((.5,1.,1.5,2.,2.5,3.,3.5,4.,5.,6.),
                                   (.05,.15,.25),(1.625,1.75,1.875),
                                   (0.,.125,.25),(0.,.05,.10)):
        m=Model(k=k,delay=delay,initial=F,pa=pa,pb=pb,clock=clock,weight_by_rate=weighted,stop=3.5)
        z,x=experiment(m)
        runs.append([x[0]-z[0],x[1]-z[1],float(min(x[2],z[2])>1-1e-10),x[3]-z[3]])
    y=np.array(runs)
    print('clock',clock,'grid',len(y))
    for subset in [y,y[y[:,2]==1]]:
        print('subset',len(subset),'columns pay 2.95, first funded, pay 3.5')
        for j in (0,1,3):
            d=subset[:,j].copy()
            d[abs(d)<1e-10]=0
            print(j,'negative same positive',sum(d<0),sum(d==0),sum(d>0),
                  'mean signed, absolute, min max',*np.round([np.mean(d),np.mean(abs(d)),min(d),max(d)],7))

if __name__=='__main__':
    m=Model(k=3)
    show(m)
    cdf(m)
    for clock in ('share','common','bare'):
        sweep(clock)
    print('benchmark tie priority, conductance and timing controls')
    for order in permutations('ABP'):
        z,x=experiment(replace(m,priority=''.join(order)))
        print(''.join(order),z,x)
        assert z[:4]==[.5,.5,1.,1.] and x[:4]==[.75,.75,1.,1.]
    print('conductance | credit | z and x for pay and first attempt')
    for k,c in product((2.9,3.0,3.1),(-.05,0.,.05)):
        z,x=experiment(replace(m,k=k,c0=c))
        print(k,c,*z[:2],*x[:2])
    print("instantaneous rate weighted landing")
    m=Model(k=3,weight_by_rate=True)
    show(m)
    cdf(m)
    sweep("share",True)
    print('release at previous site, A starts on R')
    print('initial k | paid by 2.95, immediate, arrival before B, paid by 3.5 (localized then superposition)')
    for f,k in product((1.75,2.25),(1.,2.,3.,4.,5.,6.,8.)):
        z,x=experiment(Model(initial=f,k=k,old_return=True,stop=3.5))
        print(f,k,*(v for pair in zip(z[:4],x[:4]) for v in pair))
