"""C3 deposits with the independent renewal-site draws of MATTER.

These are hidden stock accounts, not an added interaction or detector.
"""
import numpy as np
from binding import mesh,solve

def projector(dx=.01):
    x=mesh(dx)
    _,u=solve(x,mid=False)
    # Proper radius 2 in flat Bohr units. Mid-cell split for the boundary.
    weights=np.where(x==2,.5,(x<2).astype(float))
    P=u.T@(weights[:,None]*u)
    return np.trace(P)/2,P[0,1]

def distribution(q):
    # Exact convolution, no sampling error.
    v=np.array([1.])
    for p in q:
        v=np.convolve(v,[1-p,p])
    return v

def probs(K,phase,p,b):
    return p+b*np.cos(phase+2*np.pi*np.arange(K)/K)

def var_check(q,d):
    v=distribution(q)
    y=d*np.arange(len(v))
    assert abs(sum(v)-1)<2e-13
    avg=v@y
    return avg,np.sqrt(v@((y-avg)**2)),v

if __name__=='__main__':
    p,b=projector()
    C=p*(1-p)-b*b/2
    assert min(p-abs(b),1-p-abs(b))>0
    print('p b C',p,b,C)
    print('dx half',*projector(.005))
    print('K d | total mean-inside sd-inside inferred-d max orientation change in mean,sd')
    for K in (16,32,64,128,256):
        d=1/K
        means=[]
        for phase in np.linspace(0,2*np.pi,17):
            avg,sd,v=var_check(probs(K,phase,p,b),d)
            means.append([avg,sd])
            assert abs(avg-p)<1e-12 and abs(sd**2-C/K)<1e-12
        print(K,d,1.,*np.round([avg,sd,sd**2/C],9),f'{np.max(np.ptp(means,axis=0)):.2g}')
    # The histogram is invariant to order for a fixed set of probabilities.
    q=probs(64,.19,p,b)
    print('max reversal error',max(abs(distribution(q)-distribution(q[::-1]))))
    # Two exact rivals. Distinct opportunities sampled in perfectly copied
    # pairs, or two different schedules with independent positions.
    # Copying one position twice at half charge exactly reproduces the record.
    v=distribution(q)
    copied=np.zeros(129)
    copied[::2]=v
    assert np.array_equal(copied[::2],v) and not np.any(copied[1::2])
    print('sd original, independent twice, copied twice',
          np.sqrt(C/64),np.sqrt(C/128),var_check(q,1/64)[1])
    # The sum over a full period is special. Check irregular cadence.
    a=np.arange(64)
    for label,t in [('uniform',a/64),('bunched',(a/64)**2)]:
        m=[]
        for ph in np.linspace(0,2*np.pi,129):
            qq=p+b*np.cos(ph+2*np.pi*t)
            m.append([qq.mean(),sum(qq*(1-qq))/64**2])
        print(label,'mean range, variance range',np.min(m,axis=0),np.max(m,axis=0))
    # Complete periods with incomplete fractional carry, independent unknown
    # event phase. Average conditionally and include fluctuations in count.
    print('events per period, duration, mean and sd normalized by expected total')
    for rate in (32.4,64.8,129.6):
        for periods in (1,10):
            lam=rate*periods
            mean=[]
            var=[]
            for start in (np.arange(2048)+.5)/2048:
                t=(np.arange(int(np.ceil(lam)))+start)/rate
                q=p+b*np.cos(2*np.pi*t[t<periods])
                mean.append(sum(q)/lam)
                var.append(sum(q*(1-q))/lam**2)
            print(rate,periods,round(np.mean(mean),8),round(np.sqrt(np.mean(var)+np.var(mean)),8))
