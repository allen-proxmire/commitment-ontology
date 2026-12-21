"""Flow-based distance on finite graphs. The selector never sees coordinates."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import laplacian,connected_components
from scipy.spatial import cKDTree
from scipy.sparse.linalg import expm_multiply

scales=(.5,1.,2.,4.,8.,16.)
probes=np.array([(0,0,0),(2,0,0),(0,2,0),(2,2,0),(0,0,3),(2,2,2),
                 (4,0,0),(3,3,0),(0,4,0)])
def graph(x,cloud):
    tree=cKDTree(x)
    if cloud:
        j=tree.query(x,k=7)[1][:,1:].ravel()
        i=np.repeat(np.arange(len(x)),6)
    else:
        i,j=tree.query_pairs(1.01,output_type='ndarray').T
    a=coo_matrix((np.ones(len(i)),(i,j)),shape=(len(x),)*2).tocsr()
    a=a.maximum(a.T)
    assert connected_components(a)[0]==1
    return laplacian(a).tocsr()

def measure(L,ids):
    b=np.zeros((L.shape[0],len(ids)))
    b[ids,np.arange(len(ids))]=1
    last=0.
    trace=[]
    previous=None
    choice=None
    for s in scales:
        b=expm_multiply(-(s-last)*L,b)
        last=s
        kernel=b[ids]
        beta=2*s*(L@b[:,0])[ids[0]]/kernel[0,0]
        overlap=kernel[0,1:]/np.sqrt(kernel[0,0]*kernel.diagonal()[1:])
        assert np.all((overlap>0)&(overlap<1))
        ds=np.sqrt(-4*s*np.log(overlap))
        change=np.nan if previous is None else np.sqrt(np.mean((ds/previous-1)**2))
        if (choice is None and trace and abs(beta-3)<.4
            and abs(trace[-1][0]-3)<.4 and change<.1):
            choice=s
        trace.append((beta,ds,change))
        previous=ds
    return choice,trace

def clouds(seed):
    # Dilute random points with a minimum separation. Nested truncations
    # use identical points in the shared interior.
    rng=np.random.default_rng(seed)
    x=np.vstack([probes,rng.uniform(-12,12,(17000,3))])
    near=cKDTree(x).query_ball_point(x,.72)
    take=np.array([i==min(ns) for i,ns in enumerate(near)])
    return x[take]

def build(case,r,seed=1):
    if case=='cloud':
        x=clouds(seed)
        x=x[abs(x).max(1)<=r]
    else:
        d=2 if case=='plane' else 3
        p=probes if d==3 else np.array([(0,0),(2,0),(0,2),(2,2),(0,3),(2,3),(4,0),(3,3),(0,4)])
        mesh=np.indices((2*r+1,)*d).reshape(d,-1).T-r
        x=np.vstack([p,mesh[cKDTree(p).query(mesh)[0]>0]])
    return x,graph(x,case=='cloud')

def run(case,r,seed):
    x,L=build(case,r,seed)
    ids=np.arange(9)
    choice,trace=measure(L,ids)
    target=np.linalg.norm(x[1:9]-x[0],axis=1)
    rows=[]
    for s,(beta,d,change) in zip(scales,trace):
        normalized=d*target[0]/d[0]
        error=np.sqrt(np.mean((normalized[1:]/target[1:]-1)**2))
        rows.append([s,beta,change,error,d[0],d[4]])
    if case=='cloud' and seed==1 and r==8:
        perm=np.random.default_rng(8).permutation(len(x))
        second,check=measure(L[perm][:,perm],np.argsort(perm)[ids])
        assert choice==second
        assert np.max(abs(np.array([z[1] for z in check])-np.array([z[1] for z in trace])))<1.e-8
    return choice,np.array(rows),len(x),int(L.diagonal().max())

if __name__=='__main__':
    print('scale, local slope, distance change, shape error, raw first and fifth distances')
    for case,seeds,radii in [('cube',[0],[5,8,12]),('plane',[0],[12]),('cloud',[1,2,3,4,5],[5,8,12])]:
        for seed in seeds:
            for r in radii:
                s,rows,n,degree=run(case,r,seed)
                print(case,seed,'radius',r,'nodes',n,'max degree',degree,'selected',s,
                      'error',round(rows[scales.index(s),3],5) if s else 'NA')
                for row in rows:
                    print(' ',*(f'{z:.5f}' for z in row))
