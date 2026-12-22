"""Mapping the event order, with independent and symmetric perturbations."""
from itertools import product
from dataclasses import replace
from prefix import m,route
from beat import run,checks,flip

def outcomes(config):
    a,b,c,d=checks(route[:6],config)
    full=c and d and a['count']==(4,1) and len([e for e in a['log'] if e[1].startswith('arrive')])==2
    x=run(route,config)
    y=run(flip(route),config)
    z=run(route,config,.5)
    label=lambda w:int(w['count'][1]>=2)
    leak=.5*(label(x)+label(y))-label(z)
    return c,full,leak

def show(rows):
    rows=list(rows)
    print(len(rows),'equal schedules',sum(r[0] for r in rows),'full',sum(r[1] for r in rows),
          'B discrepancy',sum(r[2]!=0 for r in rows),'both full and discrepancy',sum(r[1] and r[2]!=0 for r in rows))

if __name__=='__main__':
    print('fixed k=2, delay=.15, same 6 and 8 visits. F=3.51 through 3.99, step .01')
    grid=[i/100 for i in range(351,400)]
    data={F:outcomes(replace(m,left=F,right=F)) for F in grid}
    show(data.values())
    print('F with full match',[f for f,r in data.items() if r[1]])
    common=(.99,1,1.01)
    for mode in ('same starting balance','independent balances','vary record fraction'):
        print('joint one percent perturbations',mode)
        vals=[]
        for l,r,k,d,a,b,c in product(common,common if mode.startswith('independent') else [1],
                                     common,common,common,common,common if mode.startswith('vary') else [1]):
            if not mode.startswith('independent'):
                r=l
            vals.append(outcomes(replace(m,left=m.left*l,right=m.right*r,k=m.k*k,
                                         delay=m.delay*d,ta=m.ta*a,tb=m.tb*b,loss=m.loss*c)))
        show(vals)
    print('loss and left-only sensitivity, carry gap, matching schedules')
    for mm in [replace(m,loss=.499),replace(m,left=3.751),replace(m,offset=.025)]:
        a,b,c,d=checks(route[:6],mm)
        print(mm.loss,mm.left,mm.offset,a['carry'][0]-b['carry'][0],c)
    print('sponsor and local controls at F=3.75, schedule match, full state match, counts')
    for first,rule in product((0,1),('advance','direct','local')):
        a,b,c,d=checks(route[:6],replace(m,first=first,rule=rule))
        print(first,rule,c,d,a['count'],b['count'])
