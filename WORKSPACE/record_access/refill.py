"""A reversible test of how local information moves during whole-packet refill."""
import numpy as np
from math import comb,log

def ensemble(K):
    z=np.zeros(K+1)
    z[[0,-1]]=.5
    x=np.array([comb(K,k)/2**K for k in range(K+1)])
    return z,x

def tv(a,b):
    return .5*np.abs(a-b).sum()

def run(K=64,T=32,scale=1.,offsets=True,forget=False,trace=None):
    # Free stock before K debits: (4+u,5-u), with k/K debited
    # on the left and 1-k/K on the right. Held amounts are equal.
    # Units of 1/(2K) make all balances and transfers exact.
    B=4
    unit=2*K
    u=np.arange(1,unit,2) if offsets else np.array([K])
    k=np.arange(K+1)[:,None]
    L=B*unit+u-2*k
    R=(B+1)*unit-u-2*(K-k)
    assert np.all(L+R+unit==9*unit)
    pre=L.copy()
    z,x=ensemble(K)
    credit=np.zeros_like(L,float)
    count=np.zeros_like(L)
    seen=np.zeros_like(L,bool)
    # Integrated P1 law with immediate settlement at the step boundary.
    # A positive packet travels L to R. Both ends have two fixed holdings.
    gain=scale/(T*log((B+.5)/(B-.5)))
    stats={}
    def dist(A):
        hist=np.array([np.bincount(row,minlength=12*unit) for row in A])/u.size
        return tv(z@hist,x@hist)
    def rates(out):
        a=out.mean(axis=1)
        return np.array([z@a,x@a])
    for t in range(1,4*T+1):
        assert np.all(L+R==2*B*unit) and min(L.min(),R.min())>unit
        inc=gain*np.log(L/R)
        assert np.max(abs(inc))<1
        credit+=inc
        move=np.trunc(credit).astype(int)
        # The first dispatch in the calibrated window follows the gradient.
        if t<=T and scale==1. and offsets:
            assert np.all((L-R)*move>=0)
        credit-=move
        assert np.max(abs(credit))<1
        L-=unit*move
        R+=unit*move
        assert np.all(L+R+unit==9*unit)
        assert np.array_equal((L-pre)%unit,np.zeros_like(L))
        count+=abs(move)
        if trace is not None and t>=T//2 and t%max(1,T//32)==0:
            trace.append([t/T,dist(L)])
        if t==T:
            if offsets and scale==1.:
                assert np.max(count)<=1
                assert np.array_equal(count,(abs(pre-B*unit)>unit//2).astype(int))
                goal=B*unit+np.arange(-K+1,K,2)
                assert np.all(np.sort(L,axis=1)==goal)
                assert np.array_equal((B*unit+u-L) % unit,np.broadcast_to(2*k%unit,L.shape))
            stats['packets']=rates(count>0)
            stats['snapshot']=dist(L)
            stats['credit']=rates(abs(credit)>.5)
            if forget:
                credit.fill(0)
        elif t>T:
            seen|=(move!=0)
        if t in (T+T//2,2*T,4*T):
            stats[t/T]=(dist(L),*rates(seen))
    return stats

if __name__=='__main__':
    for k in (2,4,16,64,128):
        s=run(k)
        print('K',k,'first packet by T (loc,super), snapshot TV, credit test',s['packets'],s['snapshot'],s['credit'])
        assert s['snapshot']<1e-12 and abs(s['packets'][0]-.5)<1e-12
        assert abs(s['packets'][1]-comb(k,k//2)/2**(k+1))<1e-12
    for T in (16,32,64):
        for forget in (False,True):
            s=run(T=T,forget=forget)
            print('T',T,'reset credit',forget,'time/T: snapshot TV and packet after T (loc,super)')
            for t in (1.5,2.,4.):
                print(t,*np.round(s[t],9))
                if forget:
                    assert max(s[t][0],abs(s[t][1]-s[t][2]))<1e-12
    for a in (.8,.95,1.,1.05,1.2):
        print('gain multiplier, snapshot TV',a,run(scale=a)['snapshot'])
    print('known identical starts TV',run(offsets=False)['snapshot'])
