"""Synthetic train/held-out comparison with calibrated apparatus parameters."""
from counter import data, readout, histories,base
import numpy as np
levels=np.arange(43,58)
train=[(6,150),(18,150)]
test=[(12,105),(24,210)]
settings=train+test
Ngrid=np.arange(44,57)
ll=[0.,.125,.25,.5,1.,2.,4.,8.,16.]
aa=[0.,.001,.0025,.005,.01,.02,.04,.08,.16]
labels=['ordinary']+['N=%d'%k for k in Ngrid]+['a=%g l=%g'%(a,l) for l in ll for a in aa if a+l>0]
fams=np.r_[0,np.ones(len(Ngrid),int),np.full(len(labels)-len(Ngrid)-1,2)]
models=['ordinary','threshold','gradual']

def grid(d,t,opts=base):
    R=readout(opts['resolution'])
    p,h=data(d,t,settings=opts)
    z=p.sum(axis=1)
    numbers=np.arange(len(p))
    raw=[h.sum(axis=1)]+[h[:,:k].sum(axis=1) for k in Ngrid]
    for l in ll:
        w=h if l==0 else R@histories(d,t,l,opts)
        raw.extend(w@np.exp(-a*numbers) for a in aa if a+l>0)
    means=np.array(raw)[:,levels]/z[levels]
    assert means.min()>-1.e-12 and means.max()<1+1e-12
    return z[levels],means

def simulate(z,C,truth,shots,trials,seed):
    # Binary saved result from random X/Y basis and signed angular weighting.
    # A fair sign is returned at zero contrast. No assumption of Gaussian errors.
    rng=np.random.default_rng(seed)
    accum=np.zeros((2,trials,len(labels)))
    for j,(prob,mu) in enumerate(zip(z,C)):
        n=rng.multinomial(shots,np.r_[prob,1-prob.sum()],size=trials)[:,:-1]
        p=.5+mu/4
        hits=rng.binomial(n,p[truth])
        accum[int(j>=len(train))]+=hits@np.log(p.T)+(n-hits)@np.log1p(-p.T)
    fit,held=accum
    picks=np.array([np.argmax(np.where(fams==f,fit,-np.inf),axis=1) for f in range(3)]).T
    scores=np.take_along_axis(held,picks,axis=1)
    winner=np.argmax(scores,axis=1)
    # Label ties go to the first model in the declared order.
    share=np.bincount(winner,minlength=3)/trials
    match=(picks[:,1]==truth).mean() if fams[truth]==1 else np.nan
    delta=scores[:,fams[truth]]-np.max(np.delete(scores,fams[truth],axis=1),axis=1)
    return share,match,np.quantile(delta,[.1,.5,.9])

if __name__=='__main__':
    Z,C=map(np.array,zip(*(grid(*s) for s in settings)))
    print('training then held-out settings, retained probability per setting')
    print(settings,Z.sum(axis=1))
    print('shots/setting, injected, fraction won by ordinary threshold gradual, N fit exact if relevant, held log score advantage q10 median q90')
    for shots in (2000,20000):
        for l in ['ordinary','N=50','a=0 l=1','a=0.01 l=0','a=0.001 l=0']:
            i=labels.index(l)
            s,m,q=simulate(Z,C,i,shots,400,20261220+shots+i)
            print(shots,l,s,m,q,flush=True)
    print('level, predicted corrected contrasts at 6 and 18, each ordinary N50 gradual lambda=1')
    for n in range(47,54):
        print(n,*['%.6f'%t for t in C[:2,[0,labels.index('N=50'),labels.index('a=0 l=1')],n-43].ravel()])
