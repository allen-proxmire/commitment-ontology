"""Test the possible signed means at paid, timed decision states."""
import contact
from physical import Account
from collections import Counter
from math import log
from statistics import mean
from random import Random
from copy import copy

net = {1:1, 2:-1, 3:0}


def duplicate(b):
    c=copy(b)
    c.x=b.x.copy()
    c.held=b.held.copy()
    c.events=b.events.copy()
    return c


def menu(b,slots,fee):
    result={}
    for move in (1,2,3):
        if b.busy+move.bit_count()>slots:
            continue
        c=duplicate(b)
        c.x=[v-fee for v in c.x]
        c.record+=2*fee
        if min(c.x)<0:
            continue
        if all(c.send(i) for i in (0,1) if (1<<i)&move) and duplicate(c).settle():
            result[move]=c
    assert not (3 in result and len(result)<3)
    return result


def path(a,b,gap,slots,fee,counts,rows):
    bank=Account(a,b)
    rng=Random(1000*a+b)
    for j,t in enumerate((0,70,104,174)):
        if not bank.advance(t) or not bank.send(j%2,j<2):
            counts['opening']+=1
            return
        assert bank.busy<=slots
    if not duplicate(bank).settle():
        counts['opening']+=1
        return
    counts['opened']+=1
    for n in range(1,3200//gap+1):
        if not bank.advance(174+n*gap):
            counts['expired']+=1
            return
        options=menu(bank,slots,fee)
        if not options:
            counts['stop']+=1
            return
        x,y=bank.x
        assert min(x,y)>0
        target=log(x/y)/30
        moves=[net[action] for action in options]
        low,high=min(moves),max(moves)
        if len(options)==1:
            counts['forced']+=1
            counts['aligned' if low*target>0 else 'wrong_or_equal']+=1
            counts['forced_outside']+=int(abs(low-target)>1e-12)
        else:
            assert (low,high)==(-1,1)
            counts['choice']+=1
            counts['three']+=int(len(options)==3)
            rows.append((target,tuple(moves)))
        bank=rng.choice(list(options.values()))
    counts['horizon']+=1


def grid(starts,gap,slots,fee):
    counts=Counter()
    rows=[]
    for a,b in starts:
        path(a,b,gap,slots,fee,counts,rows)
    assert counts['opened']+counts['opening']==len(starts)
    assert counts['opened']==sum(counts[k] for k in ('expired','stop','horizon'))
    print('grid',len(starts),gap,slots,fee,sorted(counts.items()))
    if rows:
        # Expected signed flow per opportunity. Scores on the identical
        # list of choice states, including repeated visits.
        print('mean absolute deviation on choices, max |target|',
              round(max(abs(j) for j,_ in rows),7))
        for name in ('uniform','richer','poorer','half_log','log','twice_log'):
            errors=[]
            for j,moves in rows:
                sign=(j>0)-(j<0)
                wanted=dict(uniform=mean(moves),richer=sign,poorer=-sign,
                            half_log=j/2,log=j,twice_log=2*j)[name]
                assert min(moves)<=wanted<=max(moves)
                # A mix with probability (1+wanted)/2 on A, remainder B.
                errors.append(abs(wanted-j))
            print(name,round(mean(errors),7))


if __name__=='__main__':
    five=[(a,500-a) for a in range(501)]
    larger=[(a,b) for a in range(115,801,25) for b in range(115,801,25)]
    for starts in (five,larger):
        for gap,slots in ((70,2),(70,4),(100,2)):
            for fee in (0,100):
                grid(starts,gap,slots,fee)


def witness(x,y,reverse,gap=70):
    # Finer starts, still exact in 1/10000 units. Invert the four-flight
    # balance changes and replay from scratch, including opening headers.
    cost=20600+174+gap+100*int(gap==100)
    credit=9900-100*int(gap==70)
    bank=Account(0,0)
    bank.x=[x+cost-credit*reverse,y+cost-credit*(1-reverse)]
    bank.start=sum(bank.x)
    start=tuple(bank.x)
    for j,t in enumerate((0,70,104,174)):
        assert bank.advance(t) and bank.send((j+reverse)%2,j<2)
    assert bank.advance(174+gap) and bank.x==[x,y]
    options=menu(bank,2,0)
    return start,sorted(options)


if __name__=='__main__':
    for gap,x,y in [(70,10360,10350),(100,10260,10310)]:
        for rev in (0,1):
            start,moves=witness(x,y,rev,gap)
            print('fine grid',gap,start,'BABA' if rev else 'ABAB',
                  x,y,'funded',moves)
            assert moves==[2-rev if gap==70 else 1+rev]
    pairs=0
    for x in range(10340,10370):
        for y in range(10340,x):
            assert witness(x,y,0)[1]==[2] and witness(x,y,1)[1]==[1]
            pairs+=1
    print('strictly unequal pairs with opposite compulsory moves',pairs)
