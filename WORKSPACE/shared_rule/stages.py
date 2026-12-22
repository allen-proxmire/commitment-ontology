"""Reuse the same row transitions for every pulse setting."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'competing_claims'))
from paths import run,feed,TA,np,to_site
from setup_pair import S,U,embed
from carry import marker,share
from fractions import Fraction
from itertools import combinations
from functools import lru_cache

pairs=[()]+list(combinations(range(1,13),2))
I=np.eye(2)
@lru_cache(None)
def network(n):
    rows=[('',Fraction(),(),None)]
    layers=[]
    for t in range(1,n+1):
        out={}
        arrows=[[],[]]
        for i,(h,x,req,_) in enumerate(rows):
            for j in (0,1):
                w=h+'LR'[j]
                y=run(w,feed,detail=True)
                sampled=any(r[1]=='beat-A' and abs(r[0]-t*TA)<1e-9 for r in y['log'])
                a=x+(share(y['samples'][-1][0][j]) if sampled else 0)
                nr=req+((t,) if a>=1 else ())
                z=a-int(a>=1)
                assert abs(float(z)+len(nr)-y['count'][0]-y['carry'][0])<1e-9
                k=marker(y,z,nr)
                if k not in out:
                    out[k]=(len(out),(w,z,nr,y))
                arrows[j].append(out[k][0])
        rows=[r for _,r in out.values()]
        assert all(len(set(a))==len(a) for a in arrows)
        layers.append((len(rows),arrows))
    return rows,layers

def propagate(n,settings,strength=np.pi/2):
    rows,layers=network(n)
    V=np.broadcast_to(embed,(len(settings),1,6,2)).copy().astype(complex)
    for t,(size,arrows) in enumerate(layers,1):
        pulse=np.cos(strength)*np.eye(6)-1j*np.sin(strength)*S
        if strength==np.pi/2:
            pulse=-1j*S
        F=np.array([((pulse if t==p[0] else pulse.conj().T)@U if t in p else U) for p in settings])
        M=to_site@(F[:,None]@V)
        pos=np.zeros((len(settings),size,6,2),complex)
        for j,a in enumerate(arrows):
            pos[:,a,3*j:3*j+3]=M[:,:,3*j:3*j+3]
        V=to_site.conj().T@pos
    G=V.conj().swapaxes(-1,-2)@V
    assert np.max(abs(G.sum(axis=1)-I))<1e-11
    return V,G,rows

def cases(settings=None,strength=np.pi/2):
    V,G,rows=propagate(12,pairs if settings is None else settings,strength)
    pending=[j for j,r in enumerate(rows) if r[-1]['waiting'][0] is not None]
    bank=[j for j,r in enumerate(rows) if r[-1]['bank'] is not None]
    assert len(pending)==165 and len(bank)==21
    return V[:,pending],G[:,bank].sum(axis=1),[rows[i] for i in pending]

def flat(V):
    return V.reshape(len(V),-1,2)

if __name__=='__main__':
    from witness import isometry
    V,G,rows=propagate(12,pairs)
    for p in [(),(1,4),(1,12),(4,7),(11,12)]:
        ref=isometry(p or (20,21))
        assert len(ref)==len(rows)
        assert max(np.linalg.norm(m-v) for m,(_,v) in zip(V[pairs.index(p)],ref))<1e-12
        print('both columns agree with original walk, schedule',p)
    W,B,r=cases()
    A=flat(W).conj().transpose(0,2,1)@flat(W)
    print('bank upper, bank plus pending lower',np.linalg.eigvalsh(B).max(),np.linalg.eigvalsh(A+B).min())
