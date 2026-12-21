"""Transport the previous threshold to a detector with two radiative ladders."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'channel_test'))
from compare import grid,labels,Ngrid,train
from counter import base,overlap
from echo import coupling

def make(k):
    a=k//2
    return (.021,np.linspace(.020,.015,a-1),np.linspace(.0185,.0135,k-a))

def rail(gaps,d,opts,weighted=True,lam=0.):
    # First line of each daughter is mandatory. Terminal counts by energy recursion.
    a,b=opts['skip'],opts['dark']
    M=len(gaps)
    table=np.zeros((M+1,M+1))
    table[0,0]=1.
    def weights(k):
        if not weighted: return np.ones_like(k)
        s=overlap(k,d)
        return ((opts['eta']+(1-opts['eta'])*s)*np.exp(-.5*(opts['recoil']*k)**2)*s**lam)
    f=weights(gaps)
    two=weights(gaps[1:]+gaps[:-1])
    for j in range(M):
        skip,dark=(a if 0<j<M-1 else 0.),(b if j else 0.)
        advance=np.roll(table[j],1)
        table[j+1]+=(1.-skip-dark)*advance*f[j]
        table[j+1]+=dark*(opts['dark_overlap'] if weighted else 1.)*table[j]
        if skip: table[j+2]+=skip*advance*two[j]
    if not weighted: assert abs(table[-1].sum()-1)<1e-12
    return table[-1]

def arms(k,d=6.,opts=base,weighted=True,lam=0.):
    e,a,b=make(k)
    assert max(coupling/(.05*e**3),coupling/(.05*b[0]**3))<.25
    root=rail(np.array([e]),d,opts,weighted,lam)
    left=np.convolve(root,rail(a,d,opts,weighted,lam))
    right=rail(b,d,opts,weighted,lam)
    return np.outer(left,right)

def threshold(h,N,pooled):
    i,j=np.indices(h.shape)
    m=i+j if pooled else np.maximum(i,j)
    return h[m<N].sum()

def calibration(shots=20000,truth=50):
    # Synthetic calibration A only. No B observations enter the fit.
    rng=np.random.default_rng(20261221)
    candidates=[labels.index('N=%d'%n) for n in Ngrid]
    scores=np.zeros((400,len(Ngrid)))
    for d,t in train:
        p,c=grid(d,t)
        n=rng.multinomial(shots,np.r_[p,1-p.sum()],size=len(scores))[:,:-1]
        probs=.5+c[candidates]/4
        plus=rng.binomial(n,probs[list(Ngrid).index(truth)])
        scores+=plus@np.log(probs.T)+(n-plus)@np.log1p(-probs.T)
    return Ngrid[scores.argmax(axis=1)]

def contrast(k,d=6,N=50):
    h=arms(k,d)
    p=arms(k,d,weighted=False)
    return np.array([1-threshold(p,N,True),h.sum(),threshold(h,N,True),
                     threshold(h,N,False),arms(k,d,lam=1.).sum()])

def test():
    print('opening V/Gamma single and independent second opening',
          *[coupling/(.05*g**3) for g in (.021,.0185)])
    for shots in (2000,20000):
        fit=calibration(shots)
        print('A training shots/setting, N estimates for 400 simulated threshold inputs',
              shots,dict(zip(*[a.tolist() for a in np.unique(fit,return_counts=True)])))
    N=fit[0]
    print('locked N in first full training trial',N)
    print('B: d K, probability reached at single root, ordinary C, single C, separate C, gradual directional C')
    for d in (6,18):
        for k in (46,49,50,51,52,54,60):
            row=contrast(k,d,N)
            print(d,k,*['%.8f'%a for a in row])
            assert abs(row[1]-row[3])<1e-12 and 0<=row[2]<=row[1]+1e-12
    # A separate ordinary counter, independent of ancestry, dephases after N
    # total photons. At equal feed this predicts identical results in both arms.
    z=dict(base,skip=0.,dark=0.,recoil=0.,eta=1.)
    assert threshold(arms(49,opts=z),50,True)==1.
    assert threshold(arms(50,opts=z),50,True)==0.
    # Use the same readout in both arrangements. Contrast estimator is four
    # times the binary positive fraction minus two, per the previous protocol.
    print('sensitivity at K=54 d=6: N, single, separate')
    h=arms(54)
    for n in (48,49,50,51,52,54,55,60):
        print(n,threshold(h,n,True),threshold(h,n,False))
    c=contrast(54,6,N)
    for shots in (2000,20000):
        probs=.5+c[2:4]/4
        se=4*np.sqrt(np.sum(probs*(1-probs))/shots)
        print('illustrative per-topology trials, predicted difference, binomial SE',shots,c[3]-c[2],se)

if __name__=='__main__': test()
