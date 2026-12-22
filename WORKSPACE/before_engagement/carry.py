"""Coherent addition of local shares. Retain request and payment times, not sites."""
from setup_pair import np,Q,TA,run,feed,rho,S,U,embed,to_site,times
from collections import defaultdict
from functools import lru_cache

@lru_cache(None)
def share(x):
    q=Q(str(round(x,8)))
    assert abs(float(q)-x)<1e-12
    return q/(q+1)

def step(t):
    return ((-1j*S if t==1 else 1j*S)@U if t in (1,4) else U)

def marker(y,x,requests):
    # With the given input schedule, request and payment dates fix supply.
    # A's unfinished progress stays a fraction even when awaiting funds.
    return (requests,y['seq'],x)

def reduced(rows,psi):
    out=np.zeros((6,6),complex)
    for word,x,req,V in rows:
        v=V@psi
        out+=np.outer(v,v.conj())
    return out

def contrast(r):
    z=r.reshape(2,3,2,3).trace(axis1=1,axis2=3)
    return 2*abs(z[0,1])

def label(y):
    a=times(y)
    b=times(y,'B')
    return (a[3:5],tuple(t for t in b if t<=round(85/11,10)))

def totals(rows):
    return sum(V.conj().T@V for _,_,_,V in rows)

def walk(n=15,verbose=True):
    # At each layer, rows store the two columns of the state map per label.
    rows=[('',Q(0),(),embed.copy())]
    bare=np.eye(6,dtype=complex)
    if verbose:
        print('beat, labels, probability paid A4, A5, contrast for real plus input in lab and inverse free frame, purity of site + store')
    psi=np.array([1.,1.])/np.sqrt(2)
    for t in range(1,n+1):
        F=step(t)
        bare=F@bare
        out={}
        targets=set()
        paid=np.zeros(2)
        for h,x,req,V in rows:
            pos=to_site@F@V
            for site in (0,1):
                word=h+'LR'[site]
                y=run(word,feed,detail=True)
                sampled=any(r[1]=='beat-A' and abs(r[0]-t*TA)<1e-9 for r in y['log'])
                g=share(y['samples'][-1][0][site]) if sampled else Q(0)
                prev=len(req)
                new_req=req+(t,) if x+g>=1 else req
                assert len(new_req)-y['count'][0] in (0,1)
                carry=x+g-(len(new_req)-prev)
                assert 0<=carry<1
                assert abs(float(carry)+len(new_req)-y['count'][0]-y['carry'][0])<1e-9
                key=marker(y,carry,new_req)
                # At a fixed outgoing site, different incoming labels must
                # never collide. Both site components can share a label.
                assert (key,site) not in targets
                targets.add((key,site))
                part=slice(3*site,3*site+3)
                block=to_site.conj().T[:,part]@pos[part]
                if key not in out:
                    out[key]=(word,carry,new_req,np.zeros_like(V,dtype=complex))
                out[key][-1][:]+=block
                paid+=np.array([y['count'][0]>=4,y['count'][0]>=5])*np.linalg.norm(block@psi)**2
        rows=list(out.values())
        assert np.linalg.norm(totals(rows)-np.eye(2))<1e-11
        r=reduced(rows,psi)
        assert abs(np.trace(r)-1)<1e-11
        lab=to_site@r@to_site.conj().T
        ref=to_site@bare.conj().T@r@bare@to_site.conj().T
        if verbose:
            print(t,len(rows),*[round(float(v),9) for v in (*paid,contrast(lab),contrast(ref),np.trace(r@r).real)])
    return rows

def stats(rows):
    J=defaultdict(lambda:np.zeros((2,2),complex))
    joint=defaultdict(lambda:np.zeros((2,2),complex))
    differences=[]
    for h,x,req,V in rows:
        y=run(h,feed)
        a,b=label(y)
        assert len(a)==2
        eff=V.conj().T@V
        J[a,len(b)]+=eff
        joint[a,b,x]+=eff
        if y['count'][0]==5 and not y['waiting'][0]:
            assert abs(float(x)-y['carry'][0])<1e-10
        differences.append((req[3],req[4],a))
    assert np.linalg.norm(sum(J.values())-np.eye(2))<1e-11
    def probs(d,M):
        return np.array([np.trace(rho(d)@e).real for e in M.values()])
    print('A4 and A5 payment times, B count by B5, probabilities at 81 and 82 degrees')
    for (a,b),e in sorted(J.items()):
        print(a,b,*[round(float(np.trace(rho(d)@e).real),10) for d in (81,82)])
    for M in (J,joint):
        p,q,u,v=[probs(d,M) for d in [81,82,171,172]]
        assert min(p)>-1e-11 and abs(sum(p)-1)<1e-11
        error=sum(abs(p+u-q-v))/4
        tv=sum(abs(p-q))/2
        assert error<1e-11 and tv<=np.sin(np.pi/180)+1e-12
        print(len(M),'outcomes; mixture TV < 1e-11; input TV',round(float(tv),10))
    B=sum(e for (a,b),e in J.items() if b==2)
    print('B second payment effect eigenvalues',np.linalg.eigvalsh(B).round(9).tolist())
    print('B paid twice at 81,82,171,172 degrees',
          *[round(float(np.trace(rho(d)@B).real),10) for d in (81,82,171,172)])
    assert all((b==2)==(a[0]<68/11 or a[0]>85/11) for a,b in J)
    early=sum(e for (a,b),e in J.items() if a[0]<68/11)
    for d in (81,82):
        p,q=[np.trace(rho(d)@e).real for e in (early,B)]
        assert 0<p<q<1
        print('input, P(early), P(early given B2), P(A4 after B5 given B2)',
              d,*[round(float(x),8) for x in (p,p/q,1-p/q)])
    print('request and payment combinations',len(set(differences)))

if __name__=='__main__':
    stats(walk())
