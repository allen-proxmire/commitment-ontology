"""Exact linear summaries of a finite chain's mean, and truncated predictions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'two_places'))
from exchange import law,models
from math import comb
import numpy as np
from scipy.linalg import eigh_tridiagonal,expm
from mpmath import iv
iv.dps=180

def rank(M,model):
    # Interval arithmetic on the first d coordinates of x, Qx,... Q^(d-1)x.
    # Only the drift values enter the construction of the two balanced chains.
    I=iv.mpf
    log=[iv.ln(I(k)) for k in range(1,M)]
    if model=='sender':
        left,right=log,log[::-1]
    else:
        w=[1 if model=='uniform' else comb(M-2,i) for i in range(M-1)]
        c=[I(0)]
        for i in range(M-2):
            c.append(c[-1]+w[i]*(log[-1-i]-log[i]))
        c.append(I(0))
        left=[c[i]/w[i] for i in range(M-1)]
        right=[c[i+1]/w[i] for i in range(M-1)]
    x=[I(2*k-M)/2 for k in range(1,M)]
    d=(M-1)//2
    rows=[]
    for _ in range(d):
        rows.append(x[:d])
        x=[left[i]*(x[i-1]-x[i])+right[i]*(x[(i+1)%(M-1)]-x[i]) for i in range(M-1)]
    for k in range(d):
        j=max(range(k,d),key=lambda i:abs(float(rows[i][k].mid)))
        rows[k],rows[j]=rows[j],rows[k]
        pivot=rows[k][k]
        assert 0 not in pivot, (M,model,k)
        for i in range(k+1,d):
            z=rows[i][k]/pivot
            for j in range(k+1,d):
                rows[i][j]-=z*rows[k][j]
    return d

def practical(M,model):
    # Spectral basis orthonormal in stationary probabilities. Weighted RMS
    # errors are relative to the equilibrium RMS of the INITIAL imbalance.
    k,p,Q=law(M,model)
    x=k-M/2
    s=np.sqrt(p)
    vals,V=eigh_tridiagonal(-Q.diagonal(),-np.sqrt(np.diag(Q,1)*np.diag(Q,-1)))
    coeff=V.T@(s*x)
    w=coeff**2/(p@(x*x))
    assert abs(sum(w)-1)<1.e-12 and max(w[::2])<1.e-20
    assert np.allclose(expm(Q)@x,(V@(np.exp(-vals)*coeff))/s,atol=1e-8)
    def err(r):
        return 100*np.sqrt(w[1+2*r::2].sum())
    best=next(r for r in range(1,M//2+1) if err(r)<=1)
    # Size of omitted component at a rare boundary as a fraction of max split.
    edge=100*abs((V[0,1]*coeff[1]/s[0]-x[0])/x[0])
    edge2=100*abs((V[0,1:4:2]@coeff[1:4:2]/s[0]-x[0])/x[0])
    return [err(1),err(2),best,edge,edge2]

def main():
    print('M, verified linear dimensions in order sender uniform mobile')
    for M in range(3,33):
        print(M,*[rank(M,m) for m in models])
        x=np.arange(1,M)-M/2
        assert np.allclose((M-2*np.arange(1,M)),-2*x)
    print('M model, worst stationary-weighted RMS percent 1 and 2 slow odd modes, modes for 1%, 1- and 2-mode initial boundary error percent')
    for M in range(4,33):
        for m in models:
            print(M,m,*np.round(practical(M,m),7))
if __name__=='__main__': main()
