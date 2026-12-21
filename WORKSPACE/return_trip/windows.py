"""Matched free amounts, reversed openings, and a boundary identity for flow."""
from replies import FRESH  # sibling dependencies
from choices import Account, menu, witness, net, duplicate
from math import log
from random import Random
from statistics import mean
from itertools import product
from collections import Counter


def adjusted(bank):
    # A departure toward B is positive. Each outstanding delivery has
    # one clearance and, if still moving, also a landing in the queue.
    assert bank.held==[10000,10000]
    air=pending=0
    for _,kind,receiver in bank.events:
        sign=1 if receiver else -1
        if kind:
            air+=sign
        else:
            pending+=sign
    return bank.x[0]-bank.x[1]+100*air-9900*pending


def begin(x,y,rev):
    start,actions=witness(x,y,rev)
    b=Account(0,0)
    b.start=sum(start)
    b.x=list(start)
    for j,t in enumerate((0,70,104,174)):
        assert b.advance(t) and b.send((j+rev)%2,j<2)
    assert b.advance(244) and b.x==[x,y]
    assert sorted(menu(b,2,0))==actions
    return b


def run(x,y,rev,policy,H):
    bank=begin(x,y,rev)
    rng=Random(100000*x+y)
    initial=adjusted(bank)
    out=[]
    signed=compulsory=0
    target=0.
    for i in range(H):
        if not bank.advance(244+70*i):
            break
        assert initial-adjusted(bank)==20000*signed
        actions=menu(bank,2,0)
        if not actions:
            break
        assert 3 not in actions
        a,b=bank.x
        j=log(a/b)/30
        target+=j
        u=rng.random()
        if len(actions)==1:
            action=next(iter(actions))
            compulsory+=1
        elif policy=='fair' or a==b:
            action=1 if u<.5 else 2
        elif policy=='rich':
            action=1 if a>b else 2
        elif policy=='poor':
            action=1 if a<b else 2
        else:
            raise ValueError(policy)
        signed+=net[action]
        bank=actions[action]
        assert initial-adjusted(bank)==20000*signed
        out.append((signed/(i+1),target/(i+1),compulsory))
    end=duplicate(bank)
    if end.settle():
        assert initial-adjusted(end)==20000*signed
    return out


def report(pairs,policy,H):
    paths=[[run(x,y,r,policy,H) for r in (0,1)] for x,y in pairs]
    for n in (1,4,8,16,32,44,45):
        if n>H:
            continue
        valid=[(p[n-1],q[n-1]) for p,q in paths if min(len(p),len(q))>=n]
        if not valid:
            print(policy,n,0)
            continue
        rows=[r for pair in valid for r in pair]
        def rnd(x):
            return round(mean(x),7)
        print(policy,n,len(valid),rnd(abs(a[0]-b[0]) for a,b in valid),
              rnd(abs(f-j) for f,j,_ in rows),rnd(abs(f) for f,_,_ in rows),
              rnd(c/n for _,_,c in rows),rnd(abs(j) for _,j,_ in rows),flush=True)
    return paths


if __name__=='__main__':
    fine=[(x,y) for x in range(10340,10370) for y in range(10340,x)]
    durations=Counter()
    for x,y in fine:
        a,b=[run(x,y,r,'fair',45) for r in (0,1)]
        durations[len(a),len(b)]+=1
        assert a[0][0]==-1 and b[0][0]==1
    print('original matched pairs, lengths',sorted(durations.items()))
    print('policy n surviving_pairs mean_paired_flow_gap log_MAE zero_MAE forced_fraction mean_abs_log')
    # Same 0.70 gap, two slots, one paid opening header per end.
    grid=list(product(range(10500,50501,2500),repeat=2))
    print('larger grid',len(grid))
    for rule in ('fair','rich','poor'):
        paths=report(grid,rule,45)
        assert all(len(p)>0 for pair in paths for p in pair)
    # Common survivors to distinguish changes with time from cohort changes.
    common=[(x,y) for x,y in grid if all(len(run(x,y,r,mode,45))==45
            for mode in ('fair','rich','poor') for r in (0,1))]
    print('common survivors',len(common))
    if common:
        for rule in ('fair','rich','poor'):
            report(common,rule,45)
