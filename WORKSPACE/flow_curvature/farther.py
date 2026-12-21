"""Post-hoc test on the same clouds, with longer separations."""
from scipy.spatial import cKDTree
import numpy as np
from finite import build,measure,probes,scales

if __name__=='__main__':
    print('seed, median length, selected scale, one-length rms, best-fit rms')
    for seed in range(1,6):
        x,L=build('cloud',12,seed)
        ids=cKDTree(x).query(2*probes)[1]
        assert len(set(ids))==9 and ids[0]==0
        choice,rows=measure(L,ids)
        lengths=np.linalg.norm(x[ids[1:]],axis=1)
        if choice is None:
            print(seed,round(np.median(lengths),3),'NA')
        else:
            d=rows[scales.index(choice)][1]
            r=d/lengths
            err=lambda z: np.sqrt(np.mean((z-1)**2))
            print(seed,*np.round([np.median(lengths),choice,err(r[1:]/r[0]),err(r*r.sum()/(r@r))],5))
