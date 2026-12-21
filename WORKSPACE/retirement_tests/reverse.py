"""Check the finite-dimensional balance identity for reversible passing.
Matrices are controls, not postulates about network evolution."""
import numpy as np
from itertools import permutations

def main():
    print('permutations and partitions checked; one-way transitions with a closed destination')
    tests=fail=0
    for n in range(2,8):
        for perm in permutations(range(n)):
            for m in range(1,n):
                forward=sum(k>=m for k in perm[:m])
                back=sum(k<m for k in perm[m:])
                assert forward==back
                tests+=1
                fail+=bool(forward and not back)
    print(tests,fail)
    rng=np.random.default_rng(402)
    error=0.
    tests=0
    for size in (2,3,5,8,16):
        for run in range(20):
            z=rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
            U,_=np.linalg.qr(z)
            for m in range(1,size):
                # Columns are initial states. Compare sums, not probabilities per basis state.
                forward=np.sum(abs(U[m:,:m])**2)
                back=np.sum(abs(U[:m,m:])**2)
                error=max(error,abs(forward-back))
                tests+=1
    assert error<1.e-12
    print('unitary block checks, maximum error',tests,f'{error:.2g}')
    # Infinite-space caveat: n -> n+1 on all integers is invertible yet
    # maps -1 into the forward-invariant nonnegative half-line.
    print('integer shift: last negative maps to',-1+1,'inverse at zero',0-1)
if __name__=='__main__':
    main()
