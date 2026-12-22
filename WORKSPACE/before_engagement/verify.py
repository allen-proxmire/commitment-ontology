"""Check the compressed walk independently by summing all 2^15 site words."""
from setup_pair import np,Q,run,feed,embed,to_site,TA,times
from carry import step, walk, share, marker
from itertools import product
from collections import defaultdict

def full():
    # No intermediate label compression. Use full logs to reconstruct carry.
    branches=[embed.astype(complex)]
    for t in range(1,16):
        V=to_site@step(t)@np.array(branches)
        w=np.zeros((len(V),2,6,2),complex)
        w[:,0,:3]=V[:,:3]
        w[:,1,3:]=V[:,3:]
        branches=to_site.conj().T@w.reshape(-1,6,2)
    rows=defaultdict(lambda:np.zeros((6,2),complex))
    rc=defaultdict(set)
    for chars,block in zip(product('LR',repeat=15),branches,strict=True):
        y=run(''.join(chars),feed,detail=True)
        req=[]
        x=Q(0)
        for e in y['log']:
            if e[1]=='beat-A':
                t=round(e[0]/TA)
                x+=share(e[2+(chars[t-1]=='R')])
                if x>=1:
                    req.append(t)
                    x-=1
        assert abs(float(x)+len(req)-y['count'][0]-y['carry'][0])<1e-9
        k=marker(y,x,tuple(req))
        rows[k]+=block
        rc[k].add((y['f'],y['rec'],y['bank'],y['credit'],y['flights'],y['carry'][1]))
    assert all(len(z)==1 for z in rc.values())
    return rows

if __name__=='__main__':
    exact=full()
    compressed={marker(run(h,feed),x,req):v for h,x,req,v in walk(verbose=False)}
    assert exact.keys()==compressed.keys()
    assert max(np.linalg.norm(v-compressed[k]) for k,v in exact.items())<1e-12
    print('32768 words,',len(exact),'labels, all supply states consistent, maximum matrix error < 1e-12')
