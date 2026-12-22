"""A route and its mirror sample each balance once per pair of beats."""
from itertools import product
from beat import flip,Setup,checks,run,freeze
from dataclasses import replace
import numpy as np
from math import pi
from prefix import m,route

case=Setup(1.65,2.35,2.,first=0)
h='LRLRLR'

def verify(config):
    x,y,c,d=checks(h,config)
    assert c and d and x['seq']==y['seq'] and x['count']==(3,1)
    # Outside A's internal carry, compare entire funding and supply traces.
    for a,b in zip(x['log'],y['log'],strict=True):
        assert a[:-2]==b[:-2] and abs(a[-1]-b[-1])<1e-12
    assert len(x['samples'])==len(y['samples'])==6
    z=config.offset
    margins=[]
    for j in range(0,6,2):
        f,u=x['samples'][j]
        g,v=x['samples'][j+1]
        assert f==g and (u,v)==(y['samples'][j+1][1],y['samples'][j][1])
        margins.extend([1-z-max(u,v),z+u+v-1,2-z-u-v])
        z=z+u+v-1
    assert min(margins)>0 and abs(z-x['carry'][0])<1e-12
    return min(margins),len([e for e in x['log'] if e[1].startswith('arrive')])

def coherent(g,cm,order=False):
    # Isometry on the two prescribed input routes. A route-controlled
    # permutation at each step transports the non-route state label.
    # Only the forward columns are physical histories. Intermediate copies
    # of visits persist only if order=True.
    arms=[run(a,cm,detail=True) for a in [g,flip(g)]]
    tracks=[]
    for arm in arms:
        labels=['start']
        for entry in arm['log']:
            t,kind,*rest=entry
            # Monitor the current physical state, excluding audit tags.
            labels.append((t,*rest[:-2],round(rest[-2],10),round(rest[-1],10)))
        labels.append(('end',freeze(arm)))
        tracks.append(labels)
    assert len(tracks[0])==len(tracks[1])
    labels=list(dict.fromkeys(tracks[0]+tracks[1]))
    n=len(labels)
    V=np.zeros((2,n,2,2))
    for i in range(2):
        V[i,0,0,i]=1
    for j in range(1,len(tracks[0])):
        for i,track in enumerate(tracks):
            a,b=map(labels.index,track[j-1:j+1])
            V[i,[a,b]]=V[i,[b,a]]
            if order and i and j==1:
                V[i]=V[i,:,::-1,:].copy()
        assert np.allclose(V.reshape(-1,2).T@V.reshape(-1,2),np.eye(2))
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    prob=[]
    for a in np.linspace(0,2*pi,361):
        w=(V@np.array([1,np.exp(1j*a)])/np.sqrt(2)).reshape(2,-1)
        p=np.sum(abs(H@w)**2,axis=1)
        assert abs(sum(p)-1)<1e-12
        prob.append(p[0])
    return np.round([prob[0],prob[90],prob[180],max(prob)-min(prob)],9)

if __name__=='__main__':
    a,b=checks(h,case)[:2]
    print('samples, cumulative left-first and right-first progress, count')
    u=v=0.
    for (f,x),(g,y) in zip(a['samples'],b['samples']):
        u+=x
        v+=y
        print(*f,x,y,round(u,9),round(v,9),int(u))
    print('events',a['seq'],'state',freeze(a))
    print('dispatches/arrivals',[(e[0],e[1]) for e in a['log'] if e[1].startswith(('send','arrive'))])
    for i in range(101):
        q=run(h,case,i/100)
        assert q['seq']==a['seq'] and freeze(q)==freeze(a)
    print('all 101 route weights agree at the end')
    for k in (.5,2.,2.5,3.):
        results=[]
        for l,r,flow,d,c,ta,tb in product((.99,1.,1.01),repeat=7):
            cm=Setup(1.65*l,2.35*r,k*flow,.15*d,.5*c,7*ta/11,17*tb/11,first=0)
            results.append(verify(cm))
        print(k,len(results),'matches, minimum margin, shipment counts',
              min(s for s,_ in results),sorted(set(n for _,n in results)))
    print('funding rules and initial sponsors, same A schedule, same state, counts')
    for rule,first in product(('advance','local','direct'),(0,1)):
        a,b,c,d=checks(h,replace(case,rule=rule,first=first))
        print(rule,first,c,d,a['count'],b['count'])
    print('all eight within-pair orderings expanded')
    for pairs in product(('LR','RL'),repeat=3):
        q=run(''.join(pairs),case)
        assert freeze(q)==freeze(run(h,case)) and q['seq']==run(h,case)['seq']
        print(''.join(pairs),q['count'],round(q['carry'][0],10))
    for g,cm in ((h,case),(route[:6],m),('LRLLRR',m)):
        for copy in (False,True):
            print(g,'permanent route copy',copy,'phase 0,90,180,visibility',coherent(g,cm,copy))
    print('same clock extended to twelve beats',freeze(run(h*2,case)))
