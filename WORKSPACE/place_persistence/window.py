"""Delay the first new place, then attempt to replace both old places, one at a time."""
from relay import move,U,RULES,HALF

def replacement(amount,rule,q,cap,policy='direct'):
    x=move((amount,amount),cap,q,rule,True,policy)
    if x.status!='done': return None
    y=move(x.balances[1:],cap,q,rule,True,policy)
    if y.status!='done': return None
    assert sum(y.balances)+x.record+y.record==2*amount
    return (x.steps+y.steps,sum(y.balances)/U,y.balances[1]/U,
            y.balances[2]/U,x.uphill+y.uphill)

def main():
    print("rule rate single-link rounds affordable; earliest/latest successful start; success count")
    print("  start round; P at each; two transfer durations combined; final total; endpoints; non-downhill sends")
    for rule,(site,end) in RULES.items():
        for rate in (U,U//2):
            affordable=(5*U-HALF)//(site+end)
            trials={}
            for t in range(affordable+1):
                p=5*U-t*(site+end)
                out=replacement(p,rule,rate,5*U)
                if out: trials[t]=(p/U,*out)
            print(rule,rate/U,affordable,min(trials),max(trials),len(trials))
            assert list(trials)==list(range(max(trials)+1))
            for t in [0,max(trials)]:
                print(' ',t,*trials[t])
    print('successive direct replacements until no further move: rule rate count, first failed status, final balances')
    for rule in RULES:
        for rate in (U,U//2):
            vals=(5*U,5*U)
            history=[]
            while True:
                r=move(vals,5*U,rate,rule)
                if r.status!='done': break
                history.append(r.record)
                vals=r.balances[1:]
            assert sum(vals)+sum(history)==10*U
            print(rule,rate/U,len(history),r.status,*[x/U for x in vals])
if __name__=='__main__':
    main()
