"""Hypothetical repeat consultations before a single allocation is committed."""
from claims import effects, np, pr, I
from scipy.stats import binom

def delta(p):
    return float(np.abs(p[0]+p[2]-p[1]-p[3]).sum()/4)
def main():
    g,events,_=effects()
    A=sum(E for (h,w),E in g.items() if w)
    B=sum(E for (h,w),E in g.items() if len(h)==4)
    C=I-A-B
    P=I-A/3-B/2
    theta=[81,82,171,172]
    weights=np.array([[pr(F,d) for F in (B,A,C)] for d in theta])
    assert np.min(weights)>0
    print('n, correct mixture gap, wrong mixture gap, 81 vs 82 TV for retained mode, fresh independent reweighting')
    for n in (1,2,4,16,64,256,1024,4096,16384):
        k=np.arange(n+1)
        pmf=binom.pmf(k[None,:],n,np.array([.5,2/3,1.])[:,None])
        kept=weights@pmf
        rebuilt=binom.pmf(k[None,:],n,np.array([pr(P,d) for d in theta])[:,None])
        assert np.max(np.abs(kept.sum(axis=1)-1))<1e-12
        assert delta(kept)<1e-12
        if n==2:
            p,q=[pr(P,d) for d in theta[:2]]
            mean=np.trace(P).real/2
            assert abs(delta(rebuilt)-2*abs((p-mean)**2-(q-mean)**2))<1e-12
        print(n,*[round(x,12) for x in (delta(kept),delta(rebuilt),
              np.abs(kept[0]-kept[1]).sum()/2,np.abs(rebuilt[0]-rebuilt[1]).sum()/2)])
    # Across eigenbasis and a mutually unbiased basis the mean probability
    # stays the same but independent reweighting changes the spread.
    v=np.linalg.eigvalsh(P)
    q=v.mean()
    for n in (2,100,10000,100000):
        k=np.arange(n+1)
        p=(binom.pmf(k,n,v[0])+binom.pmf(k,n,v[1]))/2
        r=binom.pmf(k,n,q)
        gap=np.abs(p-r).sum()/2
        print('wrong rule, eigenbasis vs equal superpositions, proposals, TV',n,round(gap,10))
        if n==2:
            assert abs(gap-np.ptp(v)**2/2)<1e-12
if __name__=='__main__':
    main()
