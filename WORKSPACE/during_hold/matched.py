"""Revisit exactly the same funded state through distinct paid histories."""
from collections import defaultdict
from pathlib import Path
import sys
from math import log
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engagement'))
from coordination import mark, step, options, f, direction, row, stock

def action(x,y,n):
    u=mark(n)
    return int(u<f(x))+2*int(u>=1-f(y))

def histories(a,b,op):
    state=(a,b,0)
    for side in op:
        state=step(state,side,1,1)
    r=6 if len(op)==1 else 7
    while True:
        x,y,h=state
        choices=options(state,1,0)
        if not choices:return
        assert stock(state)+2*r==a+b
        if 3 in choices:
            k=action(x,y,r)
            yield state,r,k
        elif len(choices)==2:k=direction(mark(r),x,y)
        else:k=next(iter(choices))
        state=choices[k]
        r+=5 if k==3 else 3

def compare(states):
    trials=neterr=doubleerr=wrong=distinct=0
    for (x,y,h),counts in states:
        target=log(x/y)/30
        d=row(x,y)[2]
        actions=[action(x,y,n) for n in counts]
        distinct+=len(set(actions))>1
        net=actions.count(1)-actions.count(2)
        trials+=len(counts)
        neterr+=abs(net-target*len(counts))
        doubleerr+=abs(actions.count(3)-d*len(counts))
        wrong+=target*net<0
    if trials:
        print(len(states),trials,distinct,wrong,round(neterr/trials,7),round(doubleerr/trials,7))

def matched(spacing):
    data=defaultdict(set)
    openings=0
    for a in range(115,791,spacing):
        for b in range(115,791,spacing):
            for op in ((1,2),(2,1),(3,)):
                openings+=1
                for state,n,k in histories(a,b,op):
                    data[state].add(n)
    print('spacing starts states',spacing,openings,len(data))
    print('minimum_distinct_counts states observations mixed_actions wrong_sign abs_net_error abs_double_error')
    for m in (2,4,8,16,32,64,128):
        selected=[(s,counts) for s,counts in data.items() if len(counts)>=m]
        if selected:
            print(m,end=' ')
            compare(selected)
    s=max(data,key=lambda s:len(data[s]))
    ns=sorted(data[s])
    print('most repeated',s,len(ns),'first counts and actions',[(n,action(*s[:2],n)) for n in ns[:15]])
    return data

def replay(data):
    # Analytical control. Clamp the balances. Carry a separate memory
    # for each state across independent preparations, or erase it.
    selected=sorted((key,sorted(ns)) for key,ns in data.items() if len(ns)>=8)
    if not selected:return
    print('fixed states',len(selected),'trials rule abs_net_error abs_double_error')
    for t in (8,32,128,512):
        for name in ['repeat_history','fresh_count','carry','reset']:
            errors=double=0.
            for (x,y,h),ns in selected:
                p=row(x,y)
                slack=[0.,0.,0.]
                totals=[0,0,0]
                for j in range(t):
                    if name=='repeat_history':k=action(x,y,ns[j%8])-1
                    elif name=='fresh_count':k=action(x,y,ns[0]+j)-1
                    else:
                        if name=='reset':slack=[0.,0.,0.]
                        for i in range(3):slack[i]+=p[i]
                        k=max(range(3),key=slack.__getitem__)
                        slack[k]-=1
                        assert min(slack)>=-2/3-1e-9 and max(slack)<=4/3+1e-9
                    totals[k]+=1
                errors+=abs((totals[0]-totals[1])/t-log(x/y)/30)
                double+=abs(totals[2]/t-p[2])
            print(t,name,round(errors/len(selected),8),round(double/len(selected),8))

if __name__=='__main__':
    matched(25)
    data=matched(5)
    replay(data)
