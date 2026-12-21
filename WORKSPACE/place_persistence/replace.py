"""Serial replacement of one place in a periodic cubic neighborhood. Units 1/2000.
All other sites pay upkeep but exchange no net stock. This is a proposed
contact-transfer operation, not ordinary P1 motion or a birth in expansion."""
from relay import U,HALF,FEE,RULES

def cube(n):
    nodes=[(x,y,z) for x in range(n) for y in range(n) for z in range(n)]
    return {i:{tuple((a+sign*(k==j))%n for k,a in enumerate(i))
               for j in range(3) for sign in (1,-1)} for i in nodes}

def replace(g0,p0,q,rule,orderly=True,save=False,delay=0):
    # A makes C on a new A--C link. Its six neighbors then switch one at a time.
    a=(0,0,0)
    c=(-1,-1,-1)
    if p0<4*U+FEE: return 'birth blocked',0,None,[]
    g={k:v.copy() for k,v in g0.items()}
    nbrs=sorted(g[a])
    p=dict.fromkeys(g,p0)
    p[a]-=HALF+FEE
    p[c]=HALF
    g[c]={a}
    g[a].add(c)
    site,end=RULES[rule]
    r=FEE
    total=p0*len(g0)
    log=[]
    for step in range(1,51):
        bill={k:site+len(g[k])*end for k in g}
        switch=bool(nbrs) and step>delay
        closing=not nbrs and p[a]-bill[a]-FEE<=q
        if closing:
            send=p[a]-bill[a]-FEE
        else:
            # One existing contact transfers its endorsement to C at the end of
            # the step. With orderly=False both contacts must be covered at
            # the instant of switching, without an extra round of charges.
            release=int(switch and orderly)*HALF
            send=min(q,p[a]-bill[a]-len(g[a])*HALF+release)
        if not 0<=send<=q: return 'A could not pay',step,None,log
        if switch and not orderly and p[nbrs[0]]-bill[nbrs[0]]<7*HALF:
            return 'neighbor reserve',step,None,log
        gradient=p[a]-p[c]
        for k in p: p[k]-=bill[k]
        p[a]-=send
        p[c]+=send
        r+=sum(bill.values())
        if closing:
            assert p[a]==FEE
            r+=p.pop(a)
            g[c].remove(a)
            del g[a]
        elif switch:
            j=nbrs.pop(0)
            g[a].remove(j)
            g[j].remove(a)
            g[c].add(j)
            g[j].add(c)
        if any(v<HALF*len(g[k]) or v>5*U for k,v in p.items()):
            return 'floor or cap',step,None,log
        assert sum(p.values())+r==total
        assert all(i in g[j] for i in g for j in g[i])
        if save:
            log.append((step,p.get(a,0)/U,p[c]/U,len(g.get(a,[])),len(g[c]),send/U,gradient/U))
        if closing:
            target={k if k!=a else c:{j if j!=a else c for j in v} for k,v in g0.items()}
            assert g==target
            return 'done',step,p[c]/U,log
    raise AssertionError

if __name__=='__main__':
    for n in (4,8):
        g=cube(n)
        for rule,(site,end) in RULES.items():
            for rate in (U,U//2):
                for swap in (True,False):
                    delay=int(rate==U//2)
                    good=[]
                    for t in range(67):
                        outcome=replace(g,5*U-t*(site+6*end),rate,rule,swap,delay=delay)
                        if outcome[0]=='done': good.append(t)
                    if good: assert good==list(range(max(good)+1))
                    print('side rule rate transfer-at-switch last-start',n,rule,rate/U,swap,max(good,default=None))
                    for t in [0,max(good,default=0),66]:
                        print(' ',t,*replace(g,5*U-t*(site+6*end),rate,rule,swap,delay=delay)[:3])
    for rule in RULES:
        for d in (0,1,2):
            print('half-rate initial delay test',rule,d,*replace(g,5*U,U//2,rule,delay=d)[:3])
    print('trace at 5: step A C degrees A,C transfer initial A-C')
    for row in replace(g,5*U,U,'links',True,True)[3]: print(*row)
