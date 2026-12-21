"""P4 stress tests with an imposed static rest fraction and no sinks."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

def evolve(F,N,edges,times):
    B=np.zeros((len(F),len(edges)))
    for k,(i,j) in enumerate(edges):
        B[i,k]=1
        B[j,k]=-1
    def rhs(t,p):
        return -B@(B.T@np.log(N*p))
    sol=solve_ivp(rhs,[0,times[-1]],F/N,t_eval=times,rtol=1e-11,atol=1e-13,method='DOP853')
    assert sol.success
    stocks=sol.y
    free=N[:,None]*stocks
    j=B.T@np.log(free)
    entropy=(stocks*(np.log(free)-1)).sum(axis=0)
    assert abs(stocks.sum(axis=0)-stocks[:,0].sum()).max()<1e-10
    assert free.min()>0 and np.diff(entropy).max()<1e-10
    return free,j,B

def margin(F,B):
    # Minimize the worst deficit under arbitrary division of each unit
    # link between its two endpoints. Zero allows a feasible allocation.
    n,e=B.shape
    return linprog(np.r_[np.zeros(e),1.],A_ub=np.c_[B,-np.ones(n)],
                   b_ub=F-(B<0).sum(axis=1),
                   bounds=[(0,1)]*e+[(0,None)]).fun

def test():
    t=[0,.25,1,2,5,10,40]
    N=np.array([.99,.98,.97])
    f,j,B=evolve(np.array([4.,3.99,3.6]),N,[(0,1),(0,2)],t)
    print('fork: time, two outward flows, free stocks')
    for i,z in enumerate(t):
        print(z,*np.round(np.r_[j[:,i],f[:,i]],8))
        assert np.all(f[:,i]>=abs(B).sum(axis=1)/2)
    assert (j[:,0]>0).all() and j[0,2]<0
    # Complete seven-node core, with one private leaf per core node.
    links=[(i,k) for i in range(7) for k in range(i)]+[(i,i+7) for i in range(7)]
    t=[0,.25,1,2,5,10]
    F=np.repeat([3.6,2.],7)
    for values in [[.98,.99],[.99,.98],[.72,.40]]:
        a=np.repeat(values,7)
        f,j,B=evolve(F,a,links,t)
        assert np.all(f[:,0]>=abs(B).sum(axis=1)/2)
        assert np.all(j[-7:,:]>0)
        if values==[.72,.40]:
            assert np.allclose(F/a,5.)
        print('N core/leaf',values,'time, core F, leaf F, max deficit optimized')
        for i,z in enumerate(t):
            shortage=margin(f[:,i],B)
            print(z,*np.round([f[0,i],f[7,i],shortage],7))
        assert f[:7,-1].sum()<21 and shortage>0

if __name__=='__main__':
    test()
