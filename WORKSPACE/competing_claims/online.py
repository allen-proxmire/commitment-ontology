"""Causal schedule emulator. The calculator uses both sites and present input rules."""
from paths import np,TA,run,feed,walk
from dataclasses import replace
from collections import defaultdict
from recovery import root,metrics
import carry

I=np.eye(2,dtype=complex)
def current(t,m):
    # No later feed is passed to the walk, even for initial calibration.
    assert all(e[0]<=t*TA for e in m.feed)
    old=carry.feed
    try:
        carry.feed=m
        rows=walk(t,False)
    finally:
        carry.feed=old
    groups=defaultdict(lambda:0*I)
    for h,x,req,V in rows:
        groups[run(h,m)['seq']]+=V.conj().T@V
    assert np.linalg.norm(sum(groups.values())-I)<1e-11
    return groups,len(rows)

def next_layer(t,parent,raw):
    now={}
    blocks=defaultdict(list)
    for label,E in raw.items():
        prev=tuple(x for x in label if x[0]<=round((t-1)*TA,10))
        K=parent[prev]
        assert np.linalg.svd(K,compute_uv=False).min()>1e-7
        step=root(E)@np.linalg.inv(K)
        blocks[prev].append(step)
        now[label]=step@K
        assert np.linalg.norm(now[label].conj().T@now[label]-E)<1e-11
    assert set(parent)==set(blocks)
    err=max(np.linalg.norm(sum(F.conj().T@F for F in choices)-I) for choices in blocks.values())
    assert err<1e-8
    return now,err

def main():
    unknown=replace(feed,feed=())
    p={():I}
    peak=0.
    for t in range(1,13):
        raw,count=current(t,unknown)
        p,err=next_layer(t,p,raw)
        peak=max(peak,err)
    print('beat 12 before any refill, labels, payment histories, contrast, worst pure fidelity',count,len(p),*metrics(p))
    print('refill, beat, labels, histories, contrast, worst pure fidelity')
    variants={}
    for q in (1,2,3):
        # The choice arrives after layer 12. Identical controller state so far.
        m=replace(feed,feed=((7.7,0,1.),)*q)
        z=p
        for t in (13,14,15):
            raw,count=current(t,m)
            z,err=next_layer(t,z,raw)
            peak=max(peak,err)
            print(q,t,count,len(z),*metrics(z))
            if q==2 and t==15:
                assert abs(metrics(z)[0]-.965787071)<1e-9
        variants[q]=z
    # Independent local supply setting at each prefix, controlled by
    # whether four A renewals have occurred at the time of the decision.
    adaptive={}
    for q,z in variants.items():
        for label,K in z.items():
            paid=sum(e[1]=='A' and e[0]<=round(12*TA,10) for e in label)
            if q==(1 if paid==4 else 3):
                adaptive[label]=K
    assert np.linalg.norm(sum(K.conj().T@K for K in adaptive.values())-I)<1e-11
    print('conditional choice 1 after A4 or 3 otherwise, histories, contrast, worst pure fidelity',len(adaptive),*metrics(adaptive))
    print('largest layer completeness error',format(peak,'.3g'))
if __name__=='__main__':
    main()
