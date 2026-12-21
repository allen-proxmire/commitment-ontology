"""One in transit. Count ordered source records, then binary distinctions."""
from itertools import product
from math import comb,log,log2
from fractions import Fraction as F
from collections import Counter
import numpy as np

def words(m,j):
    return comb(m,j)
def bits(m,j,b):
    # Largest exact binary codebook that fits in b independent histories.
    return (words(m,j)**b).bit_length()-1
def difference(A,B,b):
    m=A+B-1
    return F(bits(m,A-1,b)-bits(m,A,b),b)

def count():
    # Explicit strings, no named units. A forward and backward visit to the
    # same split boundary have exactly the same residual word inventory.
    for m in range(2,13):
        c=Counter(sum(z) for z in product((0,1),repeat=m))
        assert all(c[j]==words(m,j) for j in range(m+1))
    for M in range(3,65):
        for a in range(1,M):
            b=M-a
            assert F(words(M-1,a-1),words(M-1,a))==F(a,b)
    print('ordered boundaries for M=6', [words(5,j) for j in range(6)])
    print('block size, 2:1, 4:2, 8:4, 5:1, max error in bits totals 3..64')
    for b in (1,2,4,8,16,64,256,1024):
        diffs=[float(difference(a,c,b)) for a,c in [(2,1),(4,2),(8,4),(5,1)]]
        errs=[abs(float(difference(j,M-j,b))-log2(j/(M-j))) for M in range(3,65) for j in range(1,M)]
        assert max(errs)<1/b and diffs[:3]==[1,1,1]
        print(b,*diffs,max(errs))
    print('A B, raw word difference, bit-rate limit, serial per-symbol rate')
    for a,b in [(2,1),(4,2),(8,4),(5,1),(8,2),(8,1),(4,1)]:
        m=a+b-1
        print(a,b,words(m,a-1)-words(m,a),log2(a/b),log2(a/b)/m)
    print('serial subdivision, fixed endpoints 8/2, intermediate 4, per-symbol rates',1/11,1/5)
    # Three equal-ratio tests with clock held fixed for all inputs.
    # Reuse the previous reversible gate with a single denominator capped at 64.
    for b in (1,4,32,128):
        err=0.
        for M in range(3,65):
            m=M-1
            p=np.array([bits(m,j,b)/(128*b) for j in range(m+1)])
            assert max(p)<.5
            v=np.arange(1,M)
            err=max(err,max(abs(128*(p[:-1]-p[1:])-np.log2(v/(M-v)))))
        print('fixed slots b, worst scaled error',b,err)
    # Distinct stock weights: equilibrium per fixed split vs resolving all its words
    print('time spent at balance, M, uniform, ordered full M-2 mobile allocations')
    for M in (4,6,10):
        m=M-2
        print(M,1/(M-1),comb(m,m//2)/2**m)
    # Full stock labels reweight rates. The edge conductance stays fixed.
    print('drift ratio 5:1 / 4:2, uniform vs mobile multiplicity per split',
          log2(5),4*log2(5))

def series():
    # Simpler counterexample: concatenate two equal-composition windows.
    print('window length, joint bits, separate bits, added information if only pooled counts fixed')
    for m in (2,4,8,16,32,64):
        together=words(2*m,m)
        separate=words(m,m//2)**2
        assert sum(words(m,j)*words(m,m-j) for j in range(m+1))==together
        print(m,log2(together),log2(separate),log2(together/separate))

def gate_check():
    # Compute the transition matrices from complex amplitudes, using only
    # finite code capacities. Fix one clock budget across totals through 17.
    theta=.7
    C0=np.array([[np.cos(theta/2),1j*np.sin(theta/2)],
                 [1j*np.sin(theta/2),np.cos(theta/2)]])
    for b in (1,16,256):
        error=0.
        for M in range(3,18):
            m=M-1
            C=np.kron(np.eye(m),C0)
            S=np.eye(2*m,dtype=complex)
            for j in range(1,m):
                t=bits(m,j,b)/(16*b)
                block=slice(2*j-1,2*j+1)
                S[block,block]=[[np.sqrt(1-t),1j*np.sqrt(t)],
                                [1j*np.sqrt(t),np.sqrt(1-t)]]
            U=C@S@C
            assert np.allclose(U.conj().T@U,np.eye(2*m)) and np.allclose(U.T,U)
            prob=(abs(U.T)**2).reshape(m,2,m,2).sum(axis=(1,3))/2
            assert np.allclose(prob,prob.T)
            k=np.arange(1,M)
            got=32*(k-prob@k)
            predicted=np.array([float(difference(j,M-j,b)) for j in range(1,M)])
            error=max(error,max(abs(got-predicted)))
        print('unitary check b, worst discrepancy in scaled drift',b,error)
        assert error<1.e-11

if __name__=='__main__':
    count()
    series()
    gate_check()
