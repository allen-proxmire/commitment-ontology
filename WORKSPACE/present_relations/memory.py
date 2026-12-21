"""Exact discrimination by common continuations. No count is assigned to a real contact."""
from itertools import product
from math import comb, ceil
import numpy as np


def check(n, r):
    counts = np.array(list(product(range(n), repeat=r)))
    queries = [(i, length) for i in range(r) for length in range(1, n + 1)]
    signatures = np.array([counts[:, i] + length >= n for i, length in queries]).T
    assert len(np.unique(signatures, axis=0)) == n**r
    # A reversible cyclic register for a *stipulated* fresh receipt.
    # For the first crossing flag, copy the pre-wrap predicate, THEN rotate.
    k = np.arange(n)
    fourier = np.exp(2j*np.pi*np.outer(k,k)/n)/np.sqrt(n)
    step = np.exp(2j*np.pi*k/n)
    assert np.allclose(fourier.conj().T @ fourier, np.eye(n))
    assert np.allclose(step[:,None]*fourier, np.roll(fourier,-1,axis=1))
    print(f'N={n:2} openings={r} distinguishable pending inputs={len(counts):5} queries={len(queries):3} wrap verified')


def sharp(k, n):
    return (-1)**(k-n)*comb(k-1,n-1) if k>=n else 0


if __name__ == '__main__':
    for n in (2, 7, 49, 50, 51):
        for r in (1, 2):
            check(n,r)
        for m in range(81):
            assert sum(sharp(k,n)*comb(m,k) for k in range(m+1)) == int(m>=n)
    print('Exact binomial threshold expansion checked through m=80.')
    for size in (50, 2500):
        for e in (0, .0001, .01):
            bound = size/(1+(size-1)*4*e*(1-e))
            print(f'pure states={size} error<={e:g} dimension>={ceil(bound)}')
