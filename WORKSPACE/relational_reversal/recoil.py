"""Shared versus independent motional records in the short-pulse limit."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import roots_hermitenorm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'count_echo'))
from echo import model,overlap

def shared(k,sigma,n):
    x,w=roots_hermitenorm(n)
    # Equal probabilities for the two guide directions. Photon phases removed.
    return (w@np.prod(np.cos(sigma*x[:,None]*k),axis=1))/np.sqrt(2*np.pi)

if __name__=='__main__':
    gaps,*_=model(60)
    for m in (8,49,50,60):
        k=gaps[:m]
        for sigma in (2.,8.,15.):
            independent=np.exp(-.5*sigma**2*(k@k))
            common=shared(k,sigma,144)
            assert abs(shared(k,sigma,180)-common)<1e-11
            if m==8:
                signs=1.-2*((np.arange(2**m)[:,None]>>np.arange(m))%2)
                assert abs(np.exp(-.5*sigma**2*(signs@k)**2).mean()-common)<1e-12
            parallel=np.exp(-.5*(sigma*sum(k))**2)
            print('m, sigma, fresh, common random, common aligned',m,sigma,independent,common,parallel)
    k=gaps[:50]
    for residual in (1.,.1,.01,0.):
        print('fraction of known displacement left, aligned contrast at sigma=2',
              residual,np.exp(-.5*(2*residual*sum(k))**2))
