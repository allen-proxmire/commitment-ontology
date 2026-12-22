"""Does a later supply response distinguish different ways of preparing I/2?"""
from math import comb,log
import numpy as np

def flow(k,K):
    # After the K draws, open a fresh test link to a reservoir at 4.
    # Both ends also hold 2, separate from free units. Sample until the
    # first incoming packet, with unit conductance and no initial credit.
    F=4-k/K
    assert F>=3 and 2/(F+2)>=2/6
    return log(4/F)

def packet(k,K,deadline):
    credit=0.
    for t in range(1,deadline+1):
        credit+=flow(k,K)
        if credit>=1:
            return t
    return None

def expectation(p,y):
    K=len(y)-1
    return sum(v*comb(K,k)*p**k*(1-p)**(K-k) for k,v in enumerate(y))

def compare(K,deadline):
    k=np.arange(K+1)
    threshold=np.array([packet(i,K,deadline) is not None for i in k],float)
    assert np.array_equal(threshold,[deadline*flow(i,K)>=1 for i in k])
    # Ensemble Z: all deposits at one site, with the site random.
    # Ensemble X: each deposit placed independently, p=1/2.
    a=(threshold[0]+threshold[-1])/2
    b=expectation(.5,threshold)
    return [a,b,abs(a-b)]

if __name__=='__main__':
    print('K, first packet by time, localized mixture, coherent mixture, absolute difference')
    for K in (1,2,4,16,64,256):
        for t in (4,6,8):
            print(K,t,*(f'{x:.10g}' for x in compare(K,t)))
    print('controls K | probability before refill (t=6), after paired refill, affine, common-noise control')
    for K in (4,16,64):
        # Joint independent draws, two complementary stocks. Restore both
        # from an external account with no surviving probe or credit.
        assert all((4-k/K)+k/K==4 and 4-(K-k)/K+(K-k)/K==4 for k in range(K+1))
        restored=np.zeros(K+1)
        affine=np.arange(K+1)/K
        for p in (.1,.4,.5,.8):
            assert abs(expectation(p,affine)-p)<1e-12
        print(K,compare(K,6)[1],expectation(.5,restored),expectation(.5,affine),.5)
    print('K max non-affine deviation from endpoint line over p on 101-point mesh')
    for K in (1,2,4,16,64):
        y=np.array([float(packet(j,K,6) is not None) for j in range(K+1)])
        print(K,max(abs(expectation(p,y)-p) for p in np.linspace(0,1,101)))
    # If a single output is a Bernoulli draw with chance k/K it passes
    # the mixture test. Two fresh draws on that same stored k generally fail.
    print('K, both positive: localized, coherent fresh reads, coherent cached read')
    for K in (1,2,4,16,64,256):
        q=np.arange(K+1)/K
        fresh=expectation(.5,q*q)
        assert abs(fresh-(.25+.25/K))<1.e-13
        print(K,.5,fresh,expectation(.5,q))
