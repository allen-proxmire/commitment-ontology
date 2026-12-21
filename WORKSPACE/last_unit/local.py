"""Information available to a sender, and closure under averaging."""
from itertools import product, combinations
import numpy as np
from scipy.linalg import expm
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'two_places'))
from exchange import law,models

def constraints(n,mode):
    # Each row relates two log rates plus possible additive corrections.
    pairs=list(product(range(1,n+1),repeat=2))
    keys=pairs if mode!='total' else [(a,a+b) for a,b in pairs]
    idx={x:i for i,x in enumerate(keys)}
    mat=[]; y=[]
    for key,i in idx.items():
        if key[0]==1:
            row=np.zeros(n*n); row[i]=1; mat.append(row); y.append(0.)
    for a,b in pairs:
        if mode=='stale': memories=pairs
        elif mode=='present': memories=[(b,a)]
        elif mode=='total': memories=[(a+b,a+b)]
        for x,z in memories:
            row=np.zeros(n*n)
            row[idx[a,x]]+=1; row[idx[b,z]]-=1
            mat.append(row); y.append(np.log(a/b))
    A=np.asarray(mat)
    baseline=np.log([x for x,_ in keys])
    candidate=baseline+np.array([np.log(min(a,(v-a if mode=='total' else v))) for a,v in keys])
    assert np.allclose(A@baseline,y)
    residual=np.max(abs(A@candidate-y))
    dim=n*n-np.linalg.matrix_rank(A)
    assert dim==(0 if mode=='stale' else n*(n-1)//2)
    assert (residual>1.e-8)==(mode=='stale')
    print(n,mode,'free directions',dim,'alternative max error',round(residual,7))

def closure(M):
    k=np.arange(1,M,dtype=float)
    j=np.log(k/(M-k))
    # Can all possible averages of this current depend only on the mean k?
    X=np.stack([k,np.ones_like(k)],axis=1)
    err=max(abs(j-X@np.linalg.lstsq(X,j,rcond=None)[0]))
    assert (err<1e-10)==(M<=4)
    return err

def main():
    for n in (2,4,6,8):
        for mode in ('stale','present','total'): constraints(n,mode)
    for M in range(2,33):
        err=closure(M)
        if M<8: print('M, affine residual for all stock mixtures',M,round(err,9))
    for s in (1,10,1000,1000000):
        a=np.array([1.,4.,4.])*s; b=6*s-a
        j=np.log(a/b).mean()
        assert np.isclose(j,np.log(.8)/3) and a.mean()==b.mean()
        print('scale, mean per side, mean outward current',s,a.mean(),round(j,9))
    # Small relative spread at large equal mean. Leading skew term is cubic.
    for n in (3,10,100,1000):
        a=n+np.array([-2.,1.,1.])
        j=np.log(a/(2*n-a)).mean()
        print('fixed spread, mean, current, n^3 times current',n,'%.10g'%j,round(n**3*j,6))
    for m in models:
        k,p,Q=law(6,m)
        mix=np.array([1,0,0,2,0])/3
        equal=np.array([0,0,1,0,0])
        assert np.allclose([mix@k,equal@k],3.)
        assert np.isclose(mix@Q@k,-np.log(.8)/3)
        print(m,'t, mean A from skew, mean A from balanced, difference')
        for t in (0,.05,.25,1,5):
            y=expm(Q*t)@k
            assert np.isclose(equal@y,3.)
            print(t,*np.round([mix@y,equal@y,(mix-equal)@y],9))
    # The extremes at fixed mean 3 occur on distributions with <= 2 support points.
    j=np.log(k/(6-k))
    for i,h in combinations(range(5),2):
        if k[i]<=3<=k[h]:
            p=(k[h]-3)/(k[h]-k[i])
            assert abs(p*j[i]+(1-p)*j[h])<=-np.log(.8)/3+1.e-12
    print('maximum absolute initial current at M=6, mean A=3',-np.log(.8)/3)


def summary():
    print('two-number test. model, M, d(current)/dt coeffs on imbalance and current, max error')
    for m in models:
        for M in (5,6,7,8):
            k,p,Q=law(M,m)
            x=k-M/2
            j=np.log(k/(M-k))
            X=np.stack([x,j],axis=1)
            coeff=np.linalg.lstsq(X,Q@j,rcond=None)[0]
            res=Q@j-X@coeff
            err=max(abs(res))
            print(m,M,*np.round(coeff,8),round(err,9))
            assert np.allclose(Q@x,-j)
            if M<=6:
                assert err<1e-11
                # For any initial law, exp(tQ) on either column can be replaced by exp(tB).
                B=np.array([[0.,coeff[0]],[-1.,coeff[1]]])
                for t in (.1,1.,5.):
                    assert np.allclose(expm(t*Q)@X,X@expm(t*B))
            else:
                assert err>1.e-6
                # Two valid laws with identical imbalance and current and different derivatives.
                v=res/max(abs(res))
                w=(1+.8*v)/len(k)
                z=(1-.8*v)/len(k)
                assert np.allclose([w.sum(),z.sum()],1.) and min(w)>0 and min(z)>0
                assert np.allclose(w@X,z@X) and abs((w-z)@Q@j)>1e-6
                if m=='sender' and M==7:
                    print('M=7 example, probabilities, mean A, initial current, mean A after t=1')
                    for u in (w,z):
                        print(np.round(u,8),*np.round([u@k,u@j,u@expm(Q)@k],9))

if __name__=='__main__':
    main()
    summary()
