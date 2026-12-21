"""Fixed physical tests on periodic, irregular webs. Coordinates never enter the heat estimator."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix, eye
from scipy.sparse.csgraph import connected_components, laplacian
from scipy.stats import poisson

probes = np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,1,1),(2,0,0)])
truth = np.linalg.norm(probes[1:], axis=1)

def kernels(a, ids, m):
    # H(t) on the probe set is the Gram matrix of H(t/2) applied to impulses.
    # Uniformize the semigroup with a stochastic matrix and truncate its Poisson sum.
    L = laplacian(a).tocsr()
    bound = L.diagonal().max()
    step = eye(a.shape[0],format='csr') - L/bound
    t = .25*m*m
    mu = t*bound/2
    k = np.arange(int(poisson.isf(1e-14,mu))+1)
    weights = poisson.pmf(k,mu)
    assert abs(weights.sum()-1)<1e-12
    x = np.zeros((a.shape[0],len(ids)))
    x[ids,np.arange(len(ids))] = 1
    b = weights[0]*x
    for p in weights[1:]:
        x = step@x
        b += p*x
    H = b.T@b
    overlap = H[0,1:]/np.sqrt(H[0,0]*H.diagonal()[1:])
    assert ((overlap>0)&(overlap<1)).all()
    return np.sqrt(-4*t*np.log(overlap))/m

def graphs(m, seed, cloud=False):
    side = 8*m
    x = np.indices((side,)*3).reshape(3,-1).T.astype(float)
    ids = np.ravel_multi_index((probes*m).T,(side,)*3)
    if seed and cloud:
        rng = np.random.default_rng(100000+10000*m+seed)
        trial = np.vstack((probes*m,rng.uniform(0,side,(round(1.23*side**3),3))))
        pairs = cKDTree(trial,boxsize=side).query_pairs(.72,output_type='ndarray')
        keep = np.ones(len(trial),bool)
        keep[pairs[:,1]] = False
        x = trial[keep]
        ids = np.arange(len(probes))
    elif seed:
        x += np.random.default_rng(10000*m+seed).uniform(-.48,.48,x.shape)
        x[ids] = probes*m
    nbr = cKDTree(x%side,boxsize=side).query(x%side,k=9)[1][:,1:]
    for d in ([6,8] if seed else [6]):
        i = np.repeat(np.arange(len(x)),d)
        a = csr_matrix((np.ones(len(i)),(i,nbr[:,:d].ravel())),shape=(len(x),)*2)
        a = a.maximum(a.T) if d==6 else a.minimum(a.T)
        yield d,a,ids

def rms(r):
    return np.sqrt(np.mean((r-1)**2,axis=-1))

def run(cloud=False):
    print("thinned" if cloud else "jittered")
    print('m seed rule components max_degree raw ratios to reference distances')
    for m in (2,4,6):
        data = {6:[],8:[]}
        for seed in range(int(cloud),17):
            for d,a,ids in graphs(m,seed,cloud):
                n = connected_components(a)[0]
                row = kernels(a,ids,m)/truth if n==1 else np.full(6,np.nan)
                print(m,seed,d,n,int(a.sum(axis=1).max()),*np.round(row,6))
                if seed:
                    data[d].append(row)
                else:
                    print('cubic',m,'RMS',round(rms(row),6))
        for d,rows in data.items():
            ratios = np.array(rows)
            train, test = ratios[:4], ratios[4:]
            scale = np.nansum(train)/np.nansum(train**2)
            error = rms(test*scale)
            print('summary',m,d,'valid calibration/test',np.isfinite(train[:,0]).sum(),
                  np.isfinite(error).sum(),'scale',round(scale,6),'min median max',
                  *np.round(np.nanquantile(error,[0,.5,1]),6))
if __name__=='__main__':
    run()
    run(True)
