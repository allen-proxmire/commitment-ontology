"""A one-time private expense. Compare reports on the same second trip."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engagement'))
from shocks import pick,play,terms,rates
fee=.01

def finish(cash,b,last,t,expense):
    # With silence only the private account differs. Follow the public
    # plan until it fails or stops. With a report, cash is already updated.
    actual=cash-expense
    debit=4-actual.sum()-b-1
    step=0
    while True:
        move=pick(cash,b,fee,1-last,True)
        if move is None:return t,0
        (g,i),q,plan,U,_=move
        step+=1
        early,need,end,bridge=terms(actual,1-last,(g,i))
        if early>1e-8 or need>q+1e-8:return t,step
        assert q<=.1*U+1e-8
        debit+=sum(rates)*g+.03+bridge+(b-bridge)*fee
        cash=plan+q/2
        actual=end+q/2
        b=U-q
        t+=g
        last=i
        assert min(actual)>-1e-8 and b>=-1e-8
        assert max(abs(cash-actual-expense))<1e-8
        assert abs(actual.sum()+1+b+debit-4)<1e-7

def case(j,first,draw,price):
    R=j/10000
    x=np.full(2,2.-R/2)-.01-rates
    x[first]-=1.01
    (g,i),q,plan,U,_=pick(x,R,fee,1-first,True)
    b=U-q
    cash=plan+q/2
    pre=x[i]-rates[i]+q/2-1.02+(g==2 and i==1-first)
    assert min(pre,cash[i])>=draw+price-1e-9
    expense=np.zeros(2)
    expense[i]=draw
    silent,fail=finish(cash,b,i,1+g,expense)
    expense[i]+=price
    updated,refusal=finish(cash-expense,b,i,1+g,np.zeros(2))
    assert not refusal
    if price==.01 and j%50==0:
        for key,value in [('paid',updated),('stale',silent)]:
            check=play(R,first,True,key,fee,fee,draw)
            assert abs(value-check[0])<1e-7
            if key=='stale':assert bool(fail)==(check[1]=='endpoint')
    return silent,updated,fail

def summarize(first,draw,price):
    s,u,f=np.array([case(j,first,draw,price) for j in range(601)]).T
    better=u>s+1e-8
    worse=s>u+1e-8
    for name,warn in [('silent',f<0),('always',f>=0),('next',f==1),
                      ('next_two',(f>0)&(f<=2)),('any_failure',f>0),
                      ('forecast_gain',better)]:
        t=np.where(warn,u,s)
        print('LR'[first],draw,price,name,int(sum(warn)),round(price*sum(warn),4),
              int(sum(~warn&(f>0))),int(sum(~warn&better)),int(sum(warn&better)),
              int(sum(warn&worse)),round(t.mean(),7),flush=True)
    for label,mask in [('helps',better),('hurts',worse),('late_help',better&(f>1))]:
        if any(mask):
            j=int(np.argmax(mask))
            print(label,'LR'[first],draw,price,j/10000,s[j],u[j],int(f[j]))

if __name__=='__main__':
    print('first draw price rule reports total_report_cost refusals missed_gains longer shorter mean_lifetime')
    for draw,price in [(.05,.01),(.20,.01),(.12,.01),(.10,.05),(.20,.10),(.05,.15)]:
        for first in [0,1]:
            summarize(first,draw,price)
