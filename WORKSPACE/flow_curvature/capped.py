"""Check that large web errors do not require overfed hubs."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,laplacian
from finite import build
from growth import report

def cap(x,L,limit):
    a=L.tocoo()
    mask=a.row<a.col
    i,j=a.row[mask],a.col[mask]
    # Shorter existing relations first. Externally supplied distances only
    # construct this control. The distance diagnostic sees the final graph.
    order=np.argsort(np.linalg.norm(x[i]-x[j],axis=1))
    degree=np.zeros(len(x),int)
    keep=[]
    for ix in order:
        u,v=i[ix],j[ix]
        if max(degree[u],degree[v])<limit:
            degree[u]+=1
            degree[v]+=1
            keep.append(ix)
    a=coo_matrix((np.ones(len(keep)),(i[keep],j[keep])),shape=L.shape).tocsr()
    a=a+a.T
    assert connected_components(a)[0]==1 and degree.max()<=limit
    return laplacian(a).tocsr()

if __name__=='__main__':
    print('seed, scale, one-length rms, best-fit rms, maximum degree')
    for seed in range(1,6):
        x,L=build('cloud',12,seed)
        print(seed,*np.round(report(cap(x,L,8),x),5))
