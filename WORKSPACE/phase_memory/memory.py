"""Exact predictive states for remaining funded payments in the closed pair."""
from model import *

def machine(n=8):
    # state after j extra beats = equivalence class of unpaid prefixes
    # for all words of remaining length n-j. Emitting the fourth payment
    # goes to an implicit terminal state already identified by the count.
    layer=[set(levels)]
    for _ in range(n):
        layer.append({x+d for x in layer[-1] for d in (a,b) if x+d<1})
    ids=[{} for _ in layer]
    table=[{} for _ in layer]
    for j in reversed(range(n)):
        unique={}
        for x in sorted(layer[j]):
            outputs=tuple(-1 if x+d>=1 else ids[j+1][x+d] for d in (a,b))
            code=unique.setdefault(outputs,len(unique))
            table[j][code]=outputs
            ids[j][x]=code
    return layer,ids,table

def emulate(state,word,table):
    for j,c in enumerate(word):
        state=table[j][state][int(c=='R')]
        if state==-1:
            return 7+j
    raise AssertionError('unpaid')

if __name__=='__main__':
    print('future beats, required labels, fixed bits, numbers of remainders per label')
    for n in range(9):
        groups=classes(n)
        print(n,len(groups),ceil(log2(len(groups))),list(map(len,groups)))
    layer,ids,table=machine()
    print('unpaid raw levels and labels per layer',[(len(xs),len(ix)) for xs,ix in zip(layer,table)])
    print('label, number, low and high inclusive on the reachable set')
    groups=classes(8)
    for j,g in enumerate(groups):
        assert all(ids[0][x]==j for x in g)
        print(j,len(g),float(min(g)),float(max(g)))
    for side in 'LR':
        pts=sorted({x for w,x in paths.items() if w[-1]==side})
        print('current site known',side,len(pts),len(classes(8,pts)))
    print('witness continuations for neighboring categories')
    for g,h in zip(groups,groups[1:]):
        x,y=g[-1],h[0]
        t=next(w for n in range(1,9) for w in strings(n) if next_time(x,w)!=next_time(y,w))
        print(t,next_time(x,t),next_time(y,t))
    checked=0
    for h,x in paths.items():
        for w in strings(8):
            j=emulate(ids[0][x],w,table)
            assert j==next_time(x,w)
            test=run(h+w,base)
            assert test['count']==(4,1) and abs(times(test)[3]/base.ta-j)<1e-8
            assert max(test['f'])<1 and test['bank'] is None and not test['flights']
            checked+=1
    print('closed histories checked against supply',checked)
    # How many unlabeled original site histories would have to be
    # distinguished by a permanent record? Only the funded schedule is targeted.
    print('state transitions at each layer, -1 means pay')
    for j,t in enumerate(table):
        print(j,t)
    print('distinct remainders',len(levels),'denominator for first six',lcm(*(x.denominator for x in levels)))
    root={h:ids[0][x] for h,x in paths.items()}
    sizes=[len(set(root.values()))]
    for k in reversed(range(6)):
        groups={}
        root={h:groups.setdefault((root[h+'L'],root[h+'R']),len(groups)) for h in strings(k)}
        sizes.append(len(groups))
    print('widths starting at 0, with clock index available and fourth payment terminal',sizes[::-1]+[len(t) for t in table[1:]])
