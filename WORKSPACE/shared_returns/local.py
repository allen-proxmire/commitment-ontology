"""Blind pulse on a three-level store, and bounds for site-preserving recovery."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'anonymous_returns'))
from recovery import np,run,feed,root,to_site,defaultdict
import carry
from dataclasses import replace

psi=np.ones(2)/np.sqrt(2)
def data(n,m):
    old=carry.feed
    try:
        carry.feed=m
        rows=carry.walk(n,verbose=False)
    finally:
        carry.feed=old
    maps=np.array([(to_site@V).reshape(2,3,2) for _,_,_,V in rows])
    keys=[run(w,m)['seq'] for w,_,_,_ in rows]
    return maps,keys

def cross(maps,s=psi):
    L,R=(maps@s).transpose(1,0,2)
    # trace(W times C) = sum <R|W|L>
    return L.T@R.conj()

def best(C):
    u,s,vh=np.linalg.svd(C)
    W=vh.conj().T@u.conj().T
    assert np.linalg.norm(W.conj().T@W-np.eye(len(W)))<1e-12
    assert abs(np.trace(W@C)-s.sum())<1e-12
    return W

def bounds(maps,keys):
    g=defaultdict(list)
    for k,m in zip(keys,maps):
        g[k].append(m)
    point=0
    polar=0j
    for ms in g.values():
        l,r=[x.reshape(-1,2) for x in np.array(ms).transpose(1,0,2,3)]
        point+=np.linalg.norm(l@psi)*np.linalg.norm(r@psi)
        polar+=np.vdot(root(r.conj().T@r)@psi,root(l.conj().T@l)@psi)
    return 2*point,2*abs(polar)

def report(name,maps,keys,W):
    C=cross(maps)
    raw,pulse,opt=[2*abs(np.trace(w@C)) for w in (np.eye(3),W,best(C))]
    full,_=bounds(maps,range(len(keys)))
    sched,polar=bounds(maps,keys)
    assert max(raw,pulse)<=opt+1e-11 and opt<=full+1e-11 and full<=sched+1e-11 and sched<=1+1e-11
    assert polar<=sched+1e-11
    print(name,len(keys),len(set(keys)),*[round(float(x),9) for x in (raw,pulse,opt,full,polar,sched)])

if __name__=='__main__':
    a,b=data(15,feed)
    W=best(cross(a))
    print('pulse calibrated once on baseline, applied at L')
    print(W.round(6))
    print('case, labels, schedules, raw, fixed pulse, best uniform pulse, label bound, schedule polar, schedule bound')
    report('baseline',a,b,W)
    for n in (12,13,14,16):
        report('beat'+str(n),*data(n,feed),W)
    for t,q in [(7.7,1),(7.7,3),(7.4,2),(8.,2),(9.,2)]:
        report(f'{q}at{t}',*data(15,replace(feed,feed=((t,0,1.),)*q)),W)
