"""One finite signed remainder per end on the earlier, discrete paid pair."""
from pathlib import Path
import sys
from math import log
from functools import lru_cache
from collections import Counter
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engagement'))
from coordination import step,stock,mark,index,row
from pair import Rule

@lru_cache(None)
def target(x,y):
    return log(x/y)/30,row(x,y)[2],index(x,y)

def choose(mode,x,y,r,n,Q):
    j,p,_=target(x,y)
    z=r+round(Q*j)
    if mode=='count':
        a,b,_=row(x,y)
        u=mark(n)
        return 1 if u<a else 2 if u>=1-b else 3
    if mode=='nearest':
        return 3 if abs(z)<Q/2 else 1 if z>0 else 2
    if mode=='limited' and mark(n)<p and abs(z)<=Q:
        return 3
    return 1 if z>=0 else 2

def path(a,b,mode,fee,Q,draw,policy,table):
    s=step(step((a,b,0),1,1,1),2,1,1)
    rule=Rule(repeat=1+fee)
    floor=105+fee
    n=7
    left=right=0
    hidden=0
    stats=Counter()
    err=maximum=0.
    while min(s[:2])>=floor:
        x,y,h=s
        # A can reconstruct B. B has a stale estimate of A until told.
        jl,p,k=target(x,y)
        jr=target(x+hidden,y)[0]
        l=choose(mode,x,y,left,n,Q)
        r=choose(mode,x+hidden,y,right,n,Q)
        stats['disagree']+=int(l!=r)
        act=(l&1)+(r&2)
        if not act:
            stats['gap']=1
            break
        net=(act&1)-(act>>1)
        s=rule.step(s,act)
        assert s is not None
        stats['trips']+=act.bit_count()
        stats['ticks']+=1
        stats['double']+=int(act==3)
        table[k]+=[1,jl,net,p,int(act==3)]
        err+=jl-net
        maximum=max(maximum,abs(err))
        def advance(v,j):
            z=v+round(Q*j)-net*Q
            if abs(z)>Q:stats['clip']+=1
            return min(Q,max(-Q,z))
        if mode!='count':
            left,right=advance(left,jl),advance(right,jr)
        n+=1+fee+2*act.bit_count()
        # The surprise is after selection, on the first eligible A trip.
        # Enough cash is left for a report in each matched branch.
        event=draw and not stats['hit'] and (act&1) and x>=floor+draw+1
        if event:
            hidden=draw
            stats['hit']=1
            s=(s[0]-hidden,*s[1:])
        if hidden and (act&1) and ((policy=='now' and event) or
                                    (policy=='later' and not event)) and x>=floor+1:
            # A transmits its balance and finite remainder in one paid packet.
            # Exclude this separately itemized price from the shared count.
            s=(s[0]-1,*s[1:])
            right=left
            hidden=0
            stats['reports']+=1
        assert min(s[:2])>=0
        assert stock(s)+2*n+stats['hit']*draw+stats['reports']==a+b
        if not hidden:assert left==right
        if mode!='count' and not draw:
            bound=.5 if mode=='nearest' else 1.
            assert maximum<=bound+stats['ticks']/(2*Q)+1e-9
            assert stats['clip']==0
    stats['peak']=maximum
    stats['enderr']=abs(err)
    stats['remaining']=stock(s)
    return stats

def group(mode,fee=0,Q=1024,draw=0,policy='silent',dump=False):
    table=np.zeros((12,5))
    rows=[path(x,y,mode,fee,Q,draw,policy,table)
          for x in range(115,791,25) for y in range(115,791,25)]
    total=lambda key:sum(r[key] for r in rows)
    nt=total('ticks')
    assert nt==table[:,0].sum()
    metrics=[nt/len(rows),total('double')/nt,
             sum(abs(table[:,1]-table[:,2]))/nt,
             sum(abs(table[:,3]-table[:,4]))/nt,
             total('enderr')/nt,max(r['peak'] for r in rows)]
    print(mode,fee,Q,draw,policy,*[round(x,7) for x in metrics],
          *[total(key) for key in ['hit','reports','disagree','gap','clip']])
    if dump:
        for j,(n,goal,net,p,d) in enumerate(table):
            if n:print('bin',j,int(n),*np.round([goal/n,net/n,p/n,d/n],7))
    return rows

if __name__=='__main__':
    print('rule cost scale debit response mean_ticks double_share binned_current_error binned_double_error final_abs_error_per_tick peak_abs_error shocks reports different_plans gaps clipped_registers')
    for m in ['count','nearest','singles','limited']:
        group(m,dump=m=='limited')
        group(m,fee=1)
    for q in [8,32,128]:group('limited',1,q)
    for draw in [20,50,100]:
        ref=group('limited',1,1024,draw)
        for pol in ['now','later']:
            rows=group('limited',1,1024,draw,pol)
            assert [r['hit'] for r in rows]==[r['hit'] for r in ref]
            dif=[r['ticks']-s['ticks'] for r,s in zip(rows,ref) if r['hit']]
            print('versus silent',draw,pol,sum(x>0 for x in dif),sum(x==0 for x in dif),sum(x<0 for x in dif))
