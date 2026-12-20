"""Count-resolved joint fringe estimator in one fixed detector."""
import numpy as np
from echo import model,count,overlap

def check():
    gaps=model(60)[0]
    p=count(60,150)
    print('same 60-stage apparatus at T=150, expected completed fraction',p[50:].sum())
    print('m, probability, radiated energy, angular success, raw contrast, corrected under ordinary, corrected with rail selection')
    for m in (47,48,49,50,51,52,53):
        g=gaps[:m]
        z=np.prod(overlap(g,6))
        print(m,*['%.10g'%v for v in (p[m],sum(g),(.5+.5*np.sqrt(1-z*z)),z,1.,float(m<50))])
    # Two equatorial phase settings. Sample mu from the dipole by rejection.
    rng=np.random.default_rng(1206)
    n=60000
    print('m, d, selection, empirical raw, expected raw, empirical corrected, standard error')
    for m in (49,50):
        for d in (6,30):
            phase=np.zeros(n)
            for u in gaps[:m]:
                x=rng.uniform(-1,1,n)
                reject=rng.random(n)>(1+x*x)/2
                while reject.any():
                    a=rng.uniform(-1,1,reject.sum())
                    x[reject]=a
                    reject[reject]=rng.random(len(a))>(1+a*a)/2
                phase+=d*u*x
            hv=rng.integers(0,2,n)
            basis=np.where(hv==0,np.cos(phase),np.sin(phase))
            for selection in (False,True):
                c=float(not selection or m<50)
                outcome=np.where(rng.random(n)<(1+c*basis)/2,1.,-1.)
                raw=outcome[hv==0].mean()
                weighted=2*basis*outcome
                value,se=weighted.mean(),weighted.std(ddof=1)/np.sqrt(n)
                expected=c*np.prod(overlap(gaps[:m],d))
                assert abs(raw-expected)<.03 and abs(value-c)<6*se
                print(m,d,int(selection),*['%.6f'%v for v in (raw,expected,value,se)])
    print('probability of 49 or 50',p[49]+p[50])
    # Infer contrast by observed count with independent photon misses.
    # Reaching N is a hypothesis on emitted photons, regardless of misses.
    from scipy.stats import binom
    for eta in (1.,.999,.99,.95):
        for m in (49,50):
            # Read the ladder level instead of counting detected photons.
            z=np.prod(eta+(1-eta)*overlap(gaps[:m],6))
            print('efficiency, level, corrected ordinary and selected contrasts',eta,m,z,z*(m<50))
        for j in (49,50):
            weights=p*binom.pmf(j,np.arange(len(p)),eta)
            # Missing angular phases remain uncorrected. Average product over
            # all equally likely subsets by coefficient extraction.
            corr=0.
            for m in range(j,50):
                coeff=np.array([1.])
                for a in overlap(gaps[:m],6):
                    coeff=np.convolve(coeff,[a*(1-eta),eta])
                corr+=p[m]*coeff[j]
            print('efficiency, seen, probability, actual selected share, corrected contrast with selection',
                  eta,j,weights.sum(),weights[50:].sum()/weights.sum(),corr/weights.sum())
if __name__=='__main__':
    check()
