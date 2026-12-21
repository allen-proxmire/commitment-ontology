"""Sensitivity to calibration, conductances, and strictly additive growth."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import laplacian
from finite import measure,scales,build

def report(L,x):
    s,rows=measure(L,np.arange(9))
    if s is None:
        return np.nan,np.nan,np.nan,np.nan
    d=rows[scales.index(s)][1]
    y=np.linalg.norm(x[1:9],axis=1)
    rel=d/y
    rms=lambda z:np.sqrt(np.mean((z-1)**2))
    return s,rms(rel[1:]/rel[0]),rms(rel*rel.sum()/(rel@rel)),max(L.diagonal())

def additive(seed):
    old=None
    for r in (5,8,12):
        x,L=build('cloud',r,seed)
        adj=-L
        adj.setdiag(0)
        adj.eliminate_zeros()
        if old is not None:
            # Restore all prior relations under the new labels.
            current={tuple(pt):i for i,pt in enumerate(x)}
            ids=np.array([current[tuple(pt)] for pt in ox])
            saved=coo_matrix((old.data,(ids[old.row],ids[old.col])),shape=L.shape).tocsr()
            adj=adj.maximum(saved)
            assert (adj.minimum(saved)!=saved).nnz==0
        old=adj.tocoo()
        ox=x
        if r==12:
            return report(laplacian(adj).tocsr(),x)

if __name__=='__main__':
    print('seed, model, selected scale, one-length rms, best-fit shape rms, max weighted degree')
    for seed in range(1,6):
        x,L=build('cloud',12,seed)
        m=L.tocoo()
        use=m.row!=m.col
        i,j=m.row[use],m.col[use]
        lens=np.linalg.norm(x[i]-x[j],axis=1)
        for power in (0,1,2):
            w=lens**(-power)
            w/=w.mean()
            lap=laplacian(coo_matrix((w,(i,j)),shape=L.shape)).tocsr()
            print(seed,'p'+str(power),*np.round(report(lap,x),5),flush=True)
        print(seed,'kept',*np.round(additive(seed),5),flush=True)
