"""Two identical regions, each with a local pair of renewing clients. Stress test only."""
import numpy as np
from dissolution import torus
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def run(rate,priority,delta=.01,links=1,seed=0):
    a,b,_=torus(4)
    # 0..63 are a cube. 64--65 is a pair of clients attached through site 42.
    a=np.r_[a,42,64]
    b=np.r_[b,64,65]
    rng=np.random.default_rng(seed)
    bridge_sites=rng.permutation(64)[:links] if seed else np.arange(links)
    u=np.r_[a,a+66,bridge_sites]
    v=np.r_[b,b+66,bridge_sites+66]
    L=len(u)
    # The final block contains all connections between regions.
    clients=np.array([64,65,130,131])
    occupied=np.zeros(132)
    occupied[clients]=1
    P=np.full(132,5.)
    R=np.zeros(132)
    phase=np.zeros(4)
    counts=np.zeros(4,dtype=int)
    live=np.ones(L,bool)
    weight=np.r_[np.arange(len(a)),np.arange(len(a)),np.repeat(priority,links)]
    if seed:
        weight=rng.permutation(L)
    priority_order=np.argsort(weight,kind='stable')
    def degree():
        return np.bincount(np.r_[u[live],v[live]],minlength=len(P))
    cut=None
    cause=None
    for t in range(1,501):
        # Atomic swap on completion. Each client's unit comes from its partner.
        F=P-occupied
        assert np.min(F-degree()/2)>-1e-9
        # Subcycle guarded P1 relaxation using unreserved export only.
        for _ in range(int(round(10*rate))):
            F=P-occupied
            i,j=u[live],v[live]
            J=.1*np.log(F[i]/F[j])
            source=np.where(J>0,i,j)
            total=np.bincount(source,weights=abs(J),minlength=len(P))
            factor=np.minimum(1,np.maximum(F-degree()/2,0)/np.maximum(total,1.e-14))
            J*=factor[source]
            np.add.at(P,i,-J)
            np.add.at(P,j,J)
        phase+=1-1/P[clients]
        done=np.floor(phase).astype(int)
        phase-=done
        donor=clients[[1,0,3,2]]
        draw=np.zeros(len(P))
        draw[donor]=delta*done
        budget=np.floor((P-occupied-draw+1e-10)/.505).astype(int)
        if np.any(budget<0):
            break
        if (degree()>budget).any():
            # Endpoints choose independently from the original live set.
            nominations=np.zeros(len(P),int)
            for e in priority_order:
                if live[e]:
                    i,j=u[e],v[e]
                    nominations[i]+=1
                    nominations[j]+=1
                    if nominations[i]>budget[i] or nominations[j]>budget[j]:
                        live[e]=False
        if not (live[len(a)-1] and live[2*len(a)-1]):
            break
        bill=draw+.005*degree()
        P-=bill
        R+=bill
        counts+=done
        assert abs((P+R).sum()-660)<1e-7
        assert np.min(P-occupied-degree()/2)>-1e-9
        graph=csr_matrix((np.ones(live.sum()),(u[live],v[live])),shape=(132,132))
        _,lab=connected_components(graph,directed=False)
        if lab[64]!=lab[130] and cut is None:
            cause="within" if live[-links:].any() else "bridge"
            cut=t
            baseline=counts.copy()
            stock=P.mean()
        if cut and t==cut+40:
            assert min(counts-baseline)>0
            return cut,stock,baseline,counts-baseline,cause,40
    if cut:
        return cut,stock,baseline,counts-baseline,cause,t-1-cut
    return None

if __name__=='__main__':
    print('transport priority cut cause mean_P counts_at_cut rounds_observed additional_counts')
    for speed in (0,.1,1):
        for pref in (999,-1):
            result=run(speed,pref)
            if result is None:
                print(speed,pref,'no cut before pair failure')
            else:
                t,p,b,gain,cause,r=result
                print(speed,pref,t,cause,round(p,6),*b,r,*gain)

    print('random priorities, full relaxation, 12 seeds each')
    print('links separated survived40 cut_min_median_max min_extra_per_clock remaining_cross_links_cases')
    for links in (1,4,16,64):
        trials=[run(1,0,links=links,seed=k) for k in range(1,13)]
        valid=[z for z in trials if z is not None]
        long=[z for z in valid if z[5]==40]
        print(links,len(valid),len(long),
              *np.quantile([z[0] for z in valid],[0,.5,1]) if valid else ['NA']*3,
              min([min(z[3]) for z in long],default='NA'),sum(z[4]=='within' for z in valid))
