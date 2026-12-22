"""Insert a local two-slot lottery at the first refill of the earlier walk."""
from paths import np,run,feed,walk,rho,TA
from collections import defaultdict, Counter
from itertools import combinations
from math import sin, radians
from lottery import branches

I=np.eye(2)
def pr(E,d):
    return float(np.trace(E@rho(d)).real)
def norm(H):
    return np.linalg.norm(H)
def spectrum(E):
    return np.linalg.eigvalsh(E)
def check(E):
    assert norm(E-E.conj().T)<1e-12 and spectrum(E)[0]>-1e-12
    assert spectrum(E)[-1]<1+1e-12

def effects():
    groups=defaultdict(lambda: np.zeros((2,2),complex))
    events=defaultdict(lambda: np.zeros((2,2),complex))
    counts=Counter()
    for word,x,req,V in walk(12,False):
        y=run(word,feed)
        h=y['seq']
        pending=y['waiting'][0] is not None
        assert pending==(len(req)>y['count'][0])
        assert not y['flights'] and y['waiting'][1] is None
        assert y['credit']==-1 and y['f'][1]<1
        bank=y['bank'] is not None
        assert bank==(y['count'][0]==3)
        assert not (bank and pending)
        # Replace 2-unit refill with 1 unit, pause priority, admit D and P.
        # Old sponsor rule resumes only outside this intervention.
        f=y['f'][0]+1
        pool='ADP' if pending else 'DP'
        cap=1 if bank else 2
        assert abs(f-(1.15 if bank else 1.65))<1e-10
        assert f-.5*(cap-1)>=1 and f-.5*cap<1
        assert abs(f-.5*cap-.65)<1e-10
        assert abs(f-.5*cap+y['f'][1]+bank+sum(y['rec'])+.5*cap-5)<1e-10
        key=(h,pending)
        V2=V.conj().T@V
        groups[key]+=V2
        counts[key]+=1
        labels=list(combinations(pool,cap))
        # Keep the row label. Add a coherent equal-amplitude subset register.
        W=np.vstack([V/np.sqrt(len(labels)) for _ in labels])
        assert norm(W.conj().T@W-V2)<1e-12
        for pair in labels:
            events[h,pair]+=V2/len(labels)
    assert norm(sum(groups.values())-I)<1e-11
    assert norm(sum(events.values())-I)<1e-11
    for H in list(groups.values())+list(events.values()):
        check(H)
    return groups,events,counts

def main():
    a,b=[branches((.875,.375,x,.875),2,3.4) for x in (.625,.875)]
    assert a[1]==b[1] and a[0]==1 and float(b[0])==2/3
    g,m,c=effects()
    print('prefix last A date, pending, row count, chance at 81 and 82 degrees')
    for (h,w),E in sorted(g.items()):
        print(h[-1][0],int(w),c[h,w],*[round(pr(E,d),10) for d in (81,82)])
    H=next(h for h,w in g if (h,not w) in g)
    assert abs(H[-1][0]-10*TA)<1e-9
    T=g[H,True]+g[H,False]
    W=g[H,True]
    PH=sum(E for (h,s),E in m.items() if h==H and 'P' in s)
    assert norm(PH-(T-W/3))<1e-12
    P=sum(E for (h,s),E in m.items() if 'P' in s)
    A=sum(E for (h,w),E in g.items() if w)
    B=sum(E for (h,w),E in g.items() if len(h)==4)
    assert norm(P-(I-A/3-B/2))<1e-12
    # Without A, D and P share either one slot or two.
    control=I-B/2
    print('angle, prefix, pending | prefix, P | prefix, P overall, P without A')
    for d in (81,82,171,172):
        t=pr(T,d)
        print(d,*[round(x,10) for x in (t,pr(W,d)/t,pr(PH,d)/t,pr(P,d),pr(control,d))])
    u,v=np.linalg.eigh(T)
    inv=(v/np.sqrt(u))@v.conj().T
    print('prefix P probability range over all inputs',spectrum(inv@PH@inv).round(10).tolist())
    for label,E in [('P',P),('without A',control),('any pending A',A)]:
        print(label,'eigenvalues',spectrum(E).round(10).tolist())
    def tv(d,e):
        return sum(abs(pr(F,d)-pr(F,e)) for F in m.values())/2
    gap=sum(abs(pr(F,81)+pr(F,171)-pr(F,82)-pr(F,172)) for F in m.values())/4
    print('joint outcomes, equal mixture gap, 81 vs 82 total variation, P gap',len(m),round(gap,13),round(tv(81,82),10),round(abs(pr(P,81)-pr(P,82)),10))
    assert gap<1e-12 and tv(81,82)<=sin(radians(1))+1e-12
    assert abs(pr(P,81)-pr(P,82))<=tv(81,82)+1e-12
    # Equal reduced states of an entangled reference, even with the receipt ignored.
    bell=np.eye(2).reshape(-1)/np.sqrt(2)
    reduced=np.zeros((2,2),complex)
    for E in m.values():
        d,q=np.linalg.eigh(E)
        K=(q*np.sqrt(np.maximum(0,d)))@q.conj().T
        out=(np.kron(K,I)@bell).reshape(2,2)
        reduced+=out.T@out.conj()
    assert norm(reduced-I/2)<1e-12
    print('reference marginal error < 1e-12')
    print('1-degree separation, arbitrary event gap ceiling, zero false positive ceiling',
          round(sin(radians(1)),10),round(sin(radians(1))**2,10))
    # A repeatable coherent lottery using the same readiness control.
    for n in (1,2,4,8,16,32):
        gain=1-(2/3)**n
        print('frozen flag trials, at least one wait | ready, unconditional gap at 81 vs 82',
              n,round(gain,10),round(abs(pr(A,81)-pr(A,82))*gain,10))
if __name__=='__main__':
    main()
