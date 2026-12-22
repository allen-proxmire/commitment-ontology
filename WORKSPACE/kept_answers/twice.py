"""Two or more provisional answers on the same control, before any payment."""
from sector_maps import *
from scipy.stats import binom
from answers import span

def moments(V,B,rule,n):
    k=np.arange(n+1)
    W=flat(V)
    base=I-B-adj(W)@W
    result=B[:,None]*binom.pmf(k,n,.5)[None,:,None,None]
    result[:,-1]+=base
    for idx,Q,X in rule:
        e,U=np.linalg.eigh(X)
        e+=.5
        # P gets a slot unless A displaces a newcomer and D wins the split.
        # Retain all earlier proposals. This is one unchanged control basis.
        odds=binom.pmf(k[:,None],n,(1-e/2)[None,:])
        if isinstance(Q,str):
            assert Q=='store'
            mats=[flat(V[:,idx,3*i:3*i+3]) for i in range(2)]
        else:
            mats=[adj(Q)@flat(V[:,idx])]
        for M in mats:
            Z=adj(U)@M
            result+=np.einsum('skj,ski,ak->saij',Z,Z.conj(),odds,optimize=True)
    assert np.max(abs(result.sum(axis=1)-I))<1e-10
    assert np.min(np.linalg.eigvalsh(result))>-1e-10
    return result

if __name__=='__main__':
    V,B,r=cases()
    for a,k,g in [('store','payments','input'),('joint','all',.45)]:
        print(a)
        rule=fit(V,B,r,k,a,g)
        p=moments(V,B,rule,1)[:,1]
        assert np.max(abs(p-(I-evaluate(V,B,rule)/2)))<1e-10
        assert max(span(p))<1e-9
        T=moments(V,B,rule,2)
        assert np.max(abs(T[:,1]+2*T[:,2]-2*p))<1e-10
        j=np.argmax(span(T[:,2]))
        d,q=np.linalg.eigh(T[j,2])
        print('schedule, individual P win, P wins twice range',pairs[j],
              round(p[j,0,0].real,10),d.round(10).tolist())
        print('same control: requests, count TV, best equal prior guess')
        for n in (1,2,4,8,16,32):
            R=moments(V[j:j+1],B[j:j+1],rule,n)[0]
            f=adj(q)@R@q
            tv=np.abs(f[:,0,0]-f[:,1,1]).sum()/2
            # Equal mixtures of basis and conjugate superpositions still agree.
            mix=q@np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
            assert np.max(abs(np.trace(f,axis1=1,axis2=2)-np.trace(adj(mix)@R@mix,axis1=1,axis2=2)))<1e-10
            if n==2:
                assert abs(tv-2*np.ptp(d))<1e-10
            # Reuse one displacement flag (one or both), only redo
            # the fair split. The first decision is now persistent.
            J=2*(I-p[j])
            reused=binom.pmf(np.arange(n+1),n,.5)[:,None,None]*J
            reused[-1]+=I-J
            assert np.max(span(reused))<1e-10
            assert np.max(abs(reused.sum(axis=0)-I))<1e-11
            print(n,round(tv,10),round(.5+tv/2,10))
        print('retained one-or-both flag, all tested count effects scalar within 1e-10')
