"""Coherent recovery at fixed horizon. No claim of a local online device."""
import live
from setup_pair import np,feed,run,rho,TA
from carry import walk,contrast,reduced,to_site
from collections import defaultdict

I=np.eye(2)
def root(M):
    val,v=np.linalg.eigh(M)
    assert val.min()>-1e-12
    return (v*np.sqrt(np.maximum(val,0)))@v.conj().T

def blocks(rows,key):
    groups=defaultdict(list)
    for h,x,req,V in rows:
        y=run(h,feed)
        groups[key(y,x,req)].append(V)
    return {k:np.vstack(v) for k,v in groups.items()}

def recovered(groups):
    operators={}
    for k,M in groups.items():
        # U^* sends each range vector to a distinct coordinate. Rotating
        # those two coordinates by V produces the positive square root.
        u,s,vh=np.linalg.svd(M,full_matrices=False)
        K=vh.conj().T@u.conj().T@M
        assert np.linalg.norm(M-u@vh@K)<1e-12
        assert np.linalg.norm(K-root(M.conj().T@M))<1e-10
        operators[k]=K
    assert np.linalg.norm(sum(K.conj().T@K for K in operators.values())-I)<1e-11
    return operators

def metrics(ops):
    def channel(z):
        return sum(K@z@K.conj().T for K in ops.values())
    r=channel(np.ones((2,2))*.5)
    # Minimum pure state fidelity from symmetric Bloch transfer matrix.
    paulis=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
    assert np.linalg.norm(channel(I)-I)<1e-11
    T=np.array([[np.trace(a@channel(b)).real/2 for a in paulis] for b in paulis])
    lo=(1+np.linalg.eigvalsh((T+T.T)/2)[0])/2
    return [round(float(q),9) for q in (2*abs(r[0,1]),lo)]

def prefix_test(ops,rows):
    # Construct a sequential instrument for the same fixed schedule law.
    prev={():I}
    for i in range(1,16):
        new=defaultdict(lambda:0*I)
        cut=round(i*TA,10)
        for k,V in ops.items():
            prefix=tuple(e for e in k if e[0]<=cut)
            new[prefix]=new[prefix]+V.conj().T@V
        actual=blocks(rows[i],lambda y,x,r:y['seq'])
        assert actual.keys()==new.keys()
        for q,A in actual.items():
            assert np.linalg.norm(A.conj().T@A-new[q])<1e-11
        now={}
        for parent,K in prev.items():
            children=[q for q in new if q[:len(parent)]==parent and
                      tuple(e for e in q if e[0]<=round((i-1)*TA,10))==parent]
            assert children
            assert np.min(np.linalg.eigvalsh(K))>1e-8
            steps=[]
            for q in children:
                F=root(new[q])@np.linalg.inv(K)
                steps.append(F)
                now[q]=F@K
            assert np.linalg.norm(sum(F.conj().T@F for F in steps)-I)<1e-8
        prev=now
    assert all(np.linalg.norm(v-ops[k])<1e-10 for k,v in prev.items())

if __name__=='__main__':
    rows={i:walk(i,verbose=False) for i in range(1,16)}
    final=rows[15]
    psi=np.ones(2)/np.sqrt(2)
    base=to_site@reduced(final,psi)@to_site.conj().T
    print('previous contrast',round(float(contrast(base)),9))
    def b2(y):
        return sum(r[1]=='B' and r[0]<=round(85/11,10) for r in y['seq'])==2
    for name,key in [('none',lambda y,x,r:0),
                     ('B2 only',lambda y,x,r:b2(y)),
                     ('all payments',lambda y,x,r:y['seq']),
                     ('all payments and requests',lambda y,x,r:(y['seq'],r)),
                     ('full original label',lambda y,x,r:(y['seq'],r,x))]:
        gs=blocks(final,key)
        ops=recovered(gs)
        print(name,'outcomes, recovered contrast and worst pure input fidelity',len(ops),*metrics(ops))
        if name=='all payments':
            prefix_test(ops,rows)
            print('all payment prefixes checked at 15 layers for both input columns')
            for d in (81,82):
                print('angle, probability B2 before and after',d,
                      *[round(float(sum(np.trace(v.conj().T@v@rho(d)).real for k,v in g.items()
                        if sum(e[1]=='B' and e[0]<=round(85/11,10) for e in k)==2)),10) for g in (gs,ops)])
