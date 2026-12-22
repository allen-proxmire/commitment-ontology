"""Compare supplier choices and exhaust the eager, route-blind binary choices."""
from dataclasses import replace
from collections import Counter
from pathlib import Path
import sys
from counts import base,strings
from supply import run
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'common_count'))
import beat

def first_split(m):
    rows=[run(g,m) for g in strings(8)]
    for j in range(1,9):
        # A count alone, no need to read a sponsor or B.
        values={sum(t<=j*m.ta+1.e-9 and z=='A' for t,z,i in w['seq']) for w in rows}
        if len(values)>1:
            assert max(values)<=4
            return j,values
    return None,None

def compare():
    n=0
    for left,right,first in [(1.65,2.35,0),(3.75,3.75,1)]:
        old=beat.Setup(left,right,2,first=first)
        new=replace(base,left=left,right=right,first=first,policy='alternate')
        for g in strings(8):
            assert run(g,new,detail=True)==dict(beat.run(g,old,detail=True),received=0.)
            n+=1
    print("prior runs reproduced",n)

if __name__=='__main__':
    compare()
    for policy in ('alternate','fallback','poor','rich'):
        m=replace(base,policy=policy)
        print(policy,'first count split by beat 8',first_split(m))
        for h in ('LL','RR','LR','RL'):
            out=run(h*30,m,detail=True)
            assert max(out['f'])<1 and not out['flights'] and out['bank'] is None
            print(h,'repeated, final A B',*out['count'],'A donors',
                  ''.join('LR'[j] for _,z,j in out['seq'] if z=='A'),
                  'free',*out['f'],'first 4 reservation choices',
                  ''.join(e[1][-1] for e in out['log'] if e[1].startswith('reserve'))[:4])
    print('preference, first split, differing A counts')
    tally=Counter()
    for pref in strings(4):
        j,v=first_split(replace(base,policy='fallback',preferences=pref))
        m=replace(base,policy='fallback',preferences=pref)
        snapshots=run('L'*j,m)['samples']
        assert len(snapshots)==j and all(f[0]!=f[1] for f,u in snapshots)
        lo=''.join("LR"[int(f[1]<f[0])] for f,_ in snapshots)
        hi=''.join("LR"[int(f[1]>f[0])] for f,_ in snapshots)
        a,b=(run(q,m) for q in (lo,hi))
        assert [s[0] for s in a['samples']]==[s[0] for s in b['samples']]
        assert {a['count'][0],b['count'][0]}==v
        print(pref,j,sorted(v),lo,hi)
        tally[j]+=1
    assert tally=={5:10,7:2,8:4}
    print('first split histogram',sorted(tally.items()))
    print('poor rule on first six beats, available amounts immediately before reservation')
    for e in run('L'*6,base,detail=True)['log']:
        if e[1].startswith('reserve'):
            i=int(e[1][-1]=='R')
            f=[e[2],e[3]]
            f[i]+=1
            assert f[i]>=1 and (f[1-i]<1 or f[i]<f[1-i])
            print(e[0],*f,e[1])
