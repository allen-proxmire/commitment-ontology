"""All outputs are classical pairs (sharp position result, later reply)."""
from math import comb
from itertools import product
import numpy as np

def transcript(p,K,case):
    # matrix rows R,L and columns no,yes, for a particle with P(L)=p
    y=np.zeros((2,2))
    for k in range(K+1):
        w=comb(K,k)*p**k*(1-p)**(K-k)
        x=k/K
        if case=='fresh':
            prob=x
            reply=(x,x)
        elif case=='independent':
            prob=p
            reply=(x,x)
        elif case=='allleft':
            prob=x
            reply=(float(k==K),)*2
        elif case=='packet':
            prob=x
            reply=(float(6*np.log(4/(4-x))>=1),)*2
        elif case=='cached':
            prob=x
            reply=(0.,1.)
        elif case=='noisy_cached':
            prob=x
            reply=(.2,.8)
        else:
            raise ValueError(case)
        for j,s in enumerate([1-prob,prob]):
            y[j]+=w*s*np.array([1-reply[j],reply[j]])
    return y

def case_check(K,case):
    r=transcript(0.,K,case)
    l=transcript(1.,K,case)
    mix=(r+l)/2
    coherent=transcript(.5,K,case)
    delta=mix-coherent
    for p in np.linspace(0,1,21):
        y=transcript(p,K,case)
        assert np.allclose(y.sum(axis=1),[1-p,p],rtol=0,atol=1e-12)
        if 'cached' in case:
            assert np.max(abs(y-((1-p)*r+p*l)))<1e-12
    if case=='fresh':
        assert abs(.5*np.abs(delta).sum()-(K-1)/(2*K))<1e-12
    print(K,case,*(f'{x:.8f}' for x in (abs(delta.sum(axis=0)[1]),.5*abs(delta).sum(),
                                       np.trace(mix),np.trace(coherent))))

def enumerate_tests(K):
    # Uniform index for the resolution. Given its value, the K-1 unused
    # outcomes remain independent. Exhaust deterministic symmetric probes.
    count=0
    passed=0
    for f in product((0,1),repeat=2*K):
        count+=1
        # For each result the conditional reply on unused count j
        # is a Bernstein polynomial. Test using exact integer arithmetic.
        good=True
        for i in range(2):
            row=f[i*K:(i+1)*K]
            if sum(comb(K-1,j)*a for j,a in enumerate(row))!=row[0]*2**(K-1):
                good=False
        if good:
            assert len(set(f[:K]))==len(set(f[K:]))==1
            passed+=1
    print('deterministic probes',K,count,passed)
    assert passed==4

if __name__=='__main__':
    print('K policy | TV reply alone, TV joint, agreement localized and superposed')
    for K in (2,4,16,64):
        for case in ('independent','fresh','packet','allleft','cached','noisy_cached'):
            case_check(K,case)
    for K in (2,3,4,6,8):
        enumerate_tests(K)
