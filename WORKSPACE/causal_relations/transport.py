"""Test static, causal and wave requirements on one local graph law."""
import numpy as np
from scipy.sparse.csgraph import shortest_path
from scipy.sparse import csr_matrix
from geometry import G

def graph_test():
    rng=np.random.default_rng(721)
    g=np.diag([1.,.7,1.1,1.2,1.5,1.3,1.,.5],1)
    g[0,2]=.5
    g[4,6]=1.1
    g+=g.T.copy()
    degree=g.sum(axis=1)
    L=np.diag(degree)-g
    t0=shortest_path(csr_matrix(g),unweighted=True,indices=0)
    u=np.zeros(9)
    old=np.zeros(9)
    first=np.full(9,np.inf)
    for t in range(14):
        first[(u!=0)&(first==np.inf)]=t
        u,old=2*(g@u+(np.arange(9)==0)*(t==0))/degree-old,u
    assert np.array_equal(first,t0+1)
    print('first response with one-tick injection',first.astype(int))
    # Trapezoidal kinetic energy and cross-time spatial term in leapfrog.
    # Pinned ends remove the two marginal modes of the unpinned graph.
    M=degree[1:-1]/2
    A=L[1:-1,1:-1]
    d=np.eye(7)[3]
    static=np.linalg.solve(A,d)
    assert np.max(abs(static-(static+(d-A@static)/M)))<1e-12
    u,old=rng.normal(size=(2,7))
    energies=[]
    for t in range(1000):
        energies.append(.5*((M*(u-old))@(u-old)+u@A@old))
        u,old=2*u-old-(A@u)/M,u
    assert np.ptp(energies)<1e-11
    print('pinned graph field energy spread %.3g'%np.ptp(energies))

def tensor():
    # Unprojected symmetric spatial field, one complex mode. Identify free TT
    # initial data by the three transverse and single trace constraints.
    for k in [(.03,.02,.01),(.5,.6,1.2)]:
        q=2*np.sin(np.array(k)/2)
        e=np.array([np.eye(3)[i:i+1].T@np.eye(3)[j:j+1] for i in range(3) for j in range(i+1)])
        e=e+e.transpose(0,2,1)
        C=np.column_stack([np.r_[b@q,np.trace(b)] for b in e])
        assert np.linalg.matrix_rank(C)==4
        basis=np.linalg.svd(C)[2][-2:]@e.reshape(6,9)
        pol=basis.reshape(2,3,3)
        w=np.arccos(1-q@q/6)
        past=np.zeros_like(pol)
        current=pol.copy()
        err=0
        for t in range(1,401):
            err=max(err,abs(current@q).max(),abs(current.trace(axis1=1,axis2=2)).max(),
                    abs(current-pol*np.sin(w*t)/np.sin(w)).max())
            past,current=current,(2-q@q/3)*current-past
        assert err<1e-8
        print('TT input k, speed, 400-step error',k,f'{w/np.linalg.norm(k):.8f}',f'{err:.3g}')
    # Stationary response on the same infinite graph.
    for p in ((0,0,0),(2,1,0),(8,8,8)):
        lap=6*G(p)-sum(G(np.array(p)+s) for v in np.eye(3,dtype=int) for s in (v,-v))
        assert abs(lap-int(p==(0,0,0)))<1e-11
    print('unit inertia, checkerboard root magnitude',5+np.sqrt(24))

if __name__=='__main__':
    graph_test()
    tensor()
