"""Minimum deterministic labels, given beat, frozen program and prior payments."""
from live import feed,TA
from setup_pair import run
from itertools import product
from collections import defaultdict
from math import ceil,log2

def minimize(n=15):
    table={}
    leaves={}
    for path in product('LR',repeat=n):
        word=''.join(path)
        seq=run(word,feed)['seq']
        leaves[word]=seq
        for i in range(n+1):
            past=tuple(r for r in seq if r[0]<=round(i*TA,10))
            key=word[:i]
            assert table.setdefault(key,past)==past
    levels={w:0 for w in leaves}
    widths=[]
    for i in reversed(range(n+1)):
        # Labels can be reused among different already known payment records.
        groups=defaultdict(dict)
        states={}
        for h in product('LR',repeat=i):
            prefix=''.join(h)
            past=table[prefix]
            rule=tuple((table[prefix+s][len(past):],levels[prefix+s]) for s in 'LR') if i<n else ()
            g=groups[past]
            states[prefix]=g.setdefault(rule,len(g))
        levels=states
        widths.append((i,len(groups),sum(map(len,groups.values())),max(map(len,groups.values()))))
        if i in (6,8,10,12,14):
            # Independent partition by complete future payment schedules.
            forward={}
            reverse={}
            for w in states:
                signature=tuple(leaves[w+''.join(t)][len(table[w]):] for t in product('LR',repeat=n-i))
                k=(table[w],states[w])
                assert forward.setdefault(k,signature)==signature
                assert reverse.setdefault((table[w],signature),k)==k
    return widths[::-1]

if __name__=='__main__':
    print('beat, past schedules, total distinct (past, prediction) pairs, maximum extra labels with past supplied')
    widths=minimize()
    for row in widths:
        print(*row)
    n=max(r[3] for r in widths)
    print('peak extra labels and bits',n,ceil(log2(n)))
