"""Graph-only heat comparison, then analytic infinite-volume controls."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import diags, kron, eye
from scipy.sparse.csgraph import laplacian
from scipy.sparse.linalg import expm_multiply
from scipy.special import ive
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'p4_matter'))
from bridge import G

def measure(L,s,p,q):
    # L and node identifiers only. s is a smoothing parameter.
    rhs=np.zeros((L.shape[0],2))
    rhs[p,0]=rhs[q,1]=1
    pair=expm_multiply(-s*L,rhs)[[p,q]]
    return np.sqrt(-4*s*np.log(pair[0,1]/np.sqrt(pair[0,0]*pair[1,1])))

def grid(n):
    x=diags([1,1,1,1],[1,-1,n-1,1-n],shape=(n,n),dtype=float)
    return kron(x,eye(n*n))+kron(eye(n),kron(x,eye(n)))+kron(eye(n*n),x)

def limit_test(p,s,g=(1.,1.,1.)):
    z=2*s*np.array(g)
    return np.sqrt(-4*s*np.log(ive(np.abs(p),z)/ive(0,z)).sum())

if __name__=='__main__':
    n=17
    graph=grid(n).tocsr()
    L=laplacian(graph).tocsr()
    p,q=0,np.ravel_multi_index((2,2,2),(n,n,n))
    ids=np.random.default_rng(12).permutation(n**3)
    reverse=np.argsort(ids)
    for s in (1.,4.,16.,64.,256.):
        d=measure(L,s,p,q)
        if s==4:
            alt=measure(L[ids][:,ids],s,reverse[p],reverse[q])
            assert abs(d-alt)<1e-11
            print('scrambled labels difference %.2g'%abs(d-alt))
        print('finite torus s, comparison',s,round(d,6))
    print('infinite graph: displacement, hops, s=4,64,4096, limit, 4pi*distance*Green')
    for a in ((8,0,0),(8,8,0),(8,8,8),(12,4,4),(32,0,0)):
        vals=[limit_test(a,s) for s in (4,64,4096)]
        target=np.linalg.norm(a)
        assert abs(vals[-1]/target-1)<.0001
        print(a,sum(a),*np.round([*vals,target,4*np.pi*target*G(a)],6))
    g=(1.,.5,2.)
    p=(8,8,8)
    check=limit_test(p,4096,g)
    expected=np.sqrt(np.sum(np.square(p)/g))
    assert abs(check/expected-1)<.0001
    print('unequal g',g,'comparison, limit',*np.round([check,expected],6))
