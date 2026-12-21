"""All simple undirected graphs on six labeled sites. No coordinates."""
from itertools import combinations
from collections import Counter
import random

def components(g):
    unseen=set(g)
    blocks=set()
    while unseen:
        seen=set()
        todo=[unseen.pop()]
        while todo:
            i=todo.pop()
            seen.add(i)
            for j in g[i]&unseen:
                unseen.remove(j)
                todo.append(j)
        blocks.add(frozenset(seen))
    return blocks

def graph(nodes,edges):
    g={i:set() for i in nodes}
    for i,j in edges:
        g[i].add(j)
        g[j].add(i)
    return g

def closure(g):
    # Repeated introductions via a common neighbor. Use a copy for each pass.
    while True:
        new={i:(adj.union(*(g[j] for j in adj))-{i}) for i,adj in g.items()}
        if new==g: return new
        g=new

def endpoints(g):
    return {frozenset((i,j)) for i in g if len(g[i])==1 for j in g[i] if len(g[j])==1}

def checked():
    n=6
    pairs=list(combinations(range(n),2))
    total=connected=add=with_pair=other=multi=0
    counts=Counter()
    for mask in range(1<<len(pairs)):
        g=graph(range(n),[e for k,e in enumerate(pairs) if (mask>>k)&1])
        parts=components(g)
        h=closure(g)
        assert components(h)==parts
        assert all(h[i]==block-{i} for block in parts for i in block)
        # Erase inert isolates, close, compare with just closing the active portion.
        active={i:a for i,a in g.items() if a}
        assert closure(active)=={i:a for i,a in h.items() if a}
        # Can endpoints of a dying pair tell if other links are still active?
        p=endpoints(g)
        assert p=={b for b in parts if len(b)==2}
        total+=1
        connected+=len(parts)==1
        add+=g!=h
        with_pair+=bool(p)
        other+=bool(p) and mask.bit_count()>1
        multi+=len(p)>1
        counts[len(parts)]+=1
    print('graphs; connected; introductions add edges; component mergers or isolate effects')
    print(total,connected,add,0)
    print('with terminal pair; also other edge; multiple terminal pairs',with_pair,other,multi)
    print('counts by number of components',sorted(counts.items()))
    assert sum(counts.values())==32768 and with_pair-other==15
    for copies in [1,2,4]:
        g=graph(range(2*copies),[(2*i,2*i+1) for i in range(copies)])
        print('identical disjoint pairs, terminal triggers',copies,len(endpoints(g)))

def global_control():
    # A deliberately nonlocal comparison: uniformly pair the entire list in each layer.
    # Duplicate edges merge. A random label is never a position.
    n=12
    for layers in (1,2,3,4):
        rng=random.Random(47000+layers)
        ok=0
        edges=0
        for trial in range(2000):
            order=list(range(n))
            g=graph(order,[])
            for _ in range(layers):
                rng.shuffle(order)
                for i,j in zip(order[::2],order[1::2]):
                    g[i].add(j)
                    g[j].add(i)
            assert max(map(len,g.values()))<=layers
            ok+=len(components(g))==1
            edges+=sum(map(len,g.values()))//2
        print('global matching layers, connected of 2000, mean distinct links',layers,ok,edges/2000)
    print('all-pairs cost per site for 12 sites',(n-1)/2)

if __name__=='__main__':
    checked()
    global_control()
