"""Compare probability-weighted, independent and configuration-conditioned costs."""
from pair import Model,paths,experiment,due
import numpy as np

def probability(p,m):
    return sum(r['prob'] for r in paths(p,m) if due(r))

def distinguish(m):
    left,right=probability(1.,m),probability(0.,m)
    # Scalar observables ignoring relative phase have diagonal effects.
    errors=[]
    for p in np.linspace(0,1,101):
        val=probability(p,m)
        errors.append(val-(p*left+(1-p)*right))
    return probability(.5,m),max(abs(x) for x in errors)

def coherent(p,phi,L,R):
    # Branch stock is counted within each normalized alternative, never
    # as two separate usable copies. Y is B's first-payment flag.
    psi=np.array([np.sqrt(p),np.sqrt(1-p)*np.exp(1j*phi)])
    pointer=np.eye(2)[:,[int(L),int(R)]]
    U=np.column_stack([np.kron(np.eye(2)[:,j],pointer[:,j]) for j in range(2)])
    assert np.allclose(U.conj().T@U,np.eye(2))
    state=U@psi
    rho=np.outer(state,state.conj())
    reduced=state.reshape(2,2)@state.reshape(2,2).conj().T
    assert abs(np.trace(reduced)-1)<1e-12
    return rho,2*abs(reduced[0,1])

if __name__=='__main__':
    print('k | localized payment, fresh and mean (payment for p=.5 and largest residual on p-grid), configuration payment')
    for k in (1.,2.,3.,3.5,5.,8.):
        m=Model(k=k,stop=2.95)
        z,x=experiment(m)
        F=distinguish(m)
        G=distinguish(Model(k=k,stop=2.95,policy='mean'))
        L,R=probability(1.,m),probability(0.,m)
        zstate=(coherent(1.,0,L,R)[0]+coherent(0.,0,L,R)[0])/2
        xstate=(coherent(.5,0,L,R)[0]+coherent(.5,np.pi,L,R)[0])/2
        assert np.linalg.norm(zstate-xstate)<1e-14
        print(k,z[0],*np.round(F,7),*np.round(G,7),(L+R)/2)
    print('k=3 deadline 2.95, underlying branch stock at deadline')
    m=Model(k=3,stop=2.95)
    for p in (1.,0.,.5):
        for r in paths(p,m):
            print(p,r['hist'],r['prob'],r['F'],r['record'],r['n'],r['flight'],due(r),round(r['credit'],6))
    print('phase-averaged position result and later payment, p=.5')
    # Fresh-site comparator that selects a random one of the two sites as
    # the eventual sharp result. It has the correct marginal here.
    for p in (1.,0.,.5):
        joint=np.zeros((2,2))
        for r in paths(p,m):
            assert r['n'][0]==2 and len(r['hist'])==2
            f=r['hist'].count('L')/2
            joint[:,int(due(r))]+=r['prob']*np.array([f,1-f])
        print('p L-miss L-pay R-miss R-pay',p,*joint.ravel())
    print('coherent branch pointer L fails and R pays, contrast',coherent(.5,0,0,1)[1])
    print('identical pointers, contrast',coherent(.5,0,1,1)[1])
    # Non-orthogonal probe states with probabilities of yes q and 1-q.
    # Real aligned amplitudes saturate the maximum overlap allowed by this test.
    print('probability difference and maximum contrast')
    for D in (0.,.25,.5,.8,1.):
        q=(1+D)/2
        x=np.sqrt([q,1-q])
        y=x[::-1]
        c=x@y
        assert abs(c*c+D*D-1)<1e-13
        print(D,round(c,8))
    print('live benchmark, independent renewals vs fully linked sites')
    for j in range(101):
        p=j/100
        rows=list(paths(p,m))
        assert all(r['n'][0]==len(r['hist'])==2 and due(r)==(r['hist']!='LL') for r in rows)
        assert abs(probability(p,m)-(1-p*p))<1e-12
        # With the same p at each draw, LR and RL have equal probability b.
        # At spacing .01, enumerate all couplings that preserve both marginals.
        valid=[b for b in range(min(j,100-j)+1) if (100-j+b)==100-j]
        assert valid==[0]
        if j%25==0:
            print('p, fresh paid, linear target, required switch probability',p,probability(p,m),1-p,0.)
    print('weight landing by instantaneous branch rates, k=3')
    m=Model(k=3,stop=2.95,weight_by_rate=True)
    for r in paths(.5,m,True):
        print(r['hist'],r['prob'],due(r),[x for x in r['trace'] if x[1]=='due-A'][-1])
    z,x=experiment(m)
    print('localized and superposition mixtures, paid',z[0],x[0])
    assert .5<x[0]<.75
    print("force both sites equal but keep the global p clock")
    for p in (1.,0.,.5):
        for r in paths(p,Model(k=3,stop=3.25)):
            if r['hist'] in ('LL','RR'):
                print(p,r['hist'],r['paid'],due(r,3.15))
