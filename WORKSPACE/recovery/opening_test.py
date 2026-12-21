"""Can first arrivals break a tie without an endpoint label?"""
from timing import simulate,assess,gaps,ledger,coverage,peaks,T
from collections import Counter
from itertools import product

def run(a,b,r=0.,rates=(1.,1.),rule='threshold',mode='measure'):
    p,_,_=simulate(offset=0,start=rule,first=(1+a,1+b),rate=rates,reaction=r,mode=mode)
    n=assess(p)
    if n==18:
        assert ledger(p,lane=1)[0]>=0
        assert peaks(p)[0]==2
    return n,p

def grid(e,r=0.,drift=0.,rule='threshold'):
    # Midpoints exclude the zero-offset tie. Vary the first two flights only.
    z=[e*(2*i-19)/20 for i in range(20)]
    rates=list(product([1-drift,1+drift],repeat=2)) if drift else [(1.,1.)]
    pairs=list(product(z,z))
    results=Counter()
    margins=[]
    for rate in rates:
        for a,b in pairs:
            n,p=run(a,b,r,rate,rule)
            results[n]+=1
            if n==18:
                margins.append(max(w.land for w in p[:2])-p[2].start)
    print('grid',rule,e,r,drift,sum(results.values()),sorted(results.items()),
          min(margins)/T if margins else '-')
    return results

if __name__=='__main__':
    print('identical first clocks, first flights, later durations fixed')
    for f in [-.005,0,.005]:
        for g in [-.005,0,.005]:
            n,p=run(f,g)
            print('pair',f,g,n,'second launches',*(v.start/T for v in p[2:4]))
            if f==g:assert n<18
    print('policy, radius, reaction, drift, runs, (served, count), smallest successful opening overlap')
    for e in [.0002,.001,.005,.01]:
        assert grid(e)[18]==200
    for r in [.001,.002,.004,.005,.006]:
        counts=grid(.005,r)
        assert counts[18]==max(0,round(200*(1-r/.005)))
    for z in [.001,.003,.005,.01]:grid(.005,drift=z)
    grid(.005,rule='symmetric')
    for kind in ['same','opposite']:
        outcomes=Counter()
        for i in range(20):
            x=(2*i-19)*.005/20
            outcomes[run(x,x if kind=='same' else -x)[0]]+=1
        print(kind,sorted(outcomes.items()))
    for mode in ['immediate','measure']:
        n,p=run(-.005,.005,mode=mode)
        print(mode,n,ledger(p),peaks(p),gaps(p))
        assert n==18
    print('near starts, exact flights: offset, ordinary, threshold, minimum overlap')
    for d in [0,.0001,.005,.02,.05,.10,.11,.20,.39,.4,.70]:
        p=simulate(offset=d,start='threshold')[0]
        length=assess(p)
        overlap=min(v.land-w.start for v,w in zip(p[:length],p[1:length]))/T
        assert length==assess(simulate(offset=-d,start='threshold')[0])
        print(d,assess(simulate(offset=d)[0]),length,overlap)
