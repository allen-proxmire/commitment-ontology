"""Check lattice rescaling and the broad-state limit of the point binding."""
import numpy as np
from clock import mode,A,B,compare

def limit(spec,N,p):
    factor,*gg=spec
    # Energies divided by mass. Widths multiplied by the common mass scale.
    W=1/N
    t=2/(np.array(gg)*W**(1-p))-1
    assert min(t)>1
    x=(t*t-1)/(t*t+1)
    length=np.sqrt(np.mean(.5/(1-x*x)))/factor
    return np.array([N*factor*abs(x[1]-x[0]),length])

def ratios(N,p):
    a,x=limit(A,N,p)/limit(A,1.,p)
    b,y=limit(B,N,p)/limit(B,1.,p)
    return np.array([a,b,a/b,x,y,x/y,a*x/N,b*y/N])

if __name__=='__main__':
    err=0.
    for m in (.005,.02,.05):
        for g in (.35,.5,.7):
            for N in (.75,.9,.99):
                for p in (0,1):
                    W=1/N
                    E,psi,L=mode(m,g,N,p,16384)
                    ep,phi,l=mode(m*W,g*W**(1-p),1.,p,16384)
                    err=max(err,abs(E/(N/W*ep)-1),abs(L/(W*l)-1),np.linalg.norm(psi-phi))
    print('max rescaling error',format(err,'.3g'))
    assert err<1e-10
    for p in (1,0):
        target=ratios(.90,p)
        print('p N limit rateA rateB ratio widthA widthB ratio lightA lightB')
        print(p,.9,*(f'{x:.9f}' for x in target))
        print('scale | max distance from limit | local A/B rate deviation from limit')
        for s in (.01,.005,.0025,.00125,.000625):
            # Use energies and widths directly for very long periods here.
            vals=[]
            for factor,g1,g2 in (A,B):
                def pair(N):
                    n=round(160/s)
                    a,_,x=mode(factor*s,g1,N,p,n)
                    b,_,y=mode(factor*s,g2,N,p,n)
                    return np.array([abs(a-b),np.hypot(x,y)/np.sqrt(2)])
                vals.extend(pair(.90)/pair(1.))
            a,x,b,y=vals
            v=np.array([a,b,a/b,x,y,x/y,a*x/.9,b*y/.9])
            if s==.01:
                assert max(abs(v-compare(s,.9,p)))<1e-8
            print(s,*(f'{u:.9g}' for u in (max(abs(v-target)),v[2]-target[2])))
        assert max(abs(v-target))<.0006
