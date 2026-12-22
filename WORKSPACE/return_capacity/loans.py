"""Borrow one unit per coordinated round. Read after round sixteen."""
from pathlib import Path
import sys
import numpy as np
from fractions import Fraction as F

root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'memory_and_survival'),str(root/'retained_information')]
from decision import prepare
from maintenance import policies
from bit import kernel

D=np.diff(prepare(),axis=0)[0]
K={(t,paid):kernel(t,paid) for t in (0,1) for paid in (0,1)}


def required(lag,loss,perfect=False):
    k=min(lag,17) if perfect else min((lag+1)//2,9)
    return k+loss*((17 if perfect else 9)-k)


def verify():
    cost,full,_=policies(1)
    # Exhaustive pre-read stock requirement for every schedule plus read.
    # Units in ten-thousandths. The final read is always requested.
    masks=np.arange(65536)
    loans=np.array([(masks>>t)&1 for t in range(16)]+[np.ones_like(masks)])
    cum=np.vstack((np.zeros_like(masks),loans.cumsum(axis=0)))
    assert np.all(cum[-1]==cost+1)
    for lag in range(1,19):
        released=cum[np.maximum(np.arange(1,18)-lag,0)]
        for loss in (0,1,100,2500,10000):
            need=(10000*cum[1:]-(10000-loss)*released).max(axis=0)
            for target in (.75,1):
                m=need[full>=target-1e-12].min()
                assert m==required(lag,F(loss,10000),target==1)*10000
    print('checked 65536 schedules at 18 delays, 5 loss fractions, 2 targets')


def trial(stock,lags=(2,3),policy='all',loss=0):
    # stock and loss in hundredths. Result is a signed observation law
    # for both initial histories, summed over unseen return histories.
    # key = scheduled release times and free balance at start of tick.
    pool={((),stock):(1.,D)}
    launched=0.
    for t in range(1,17):
        new={}
        for (due,free),(prob,delta) in pool.items():
            pay=free>=100 and (policy=='all' or t%2==1)
            launched+=pay*prob
            d=delta@K[(1-t%2,int(pay))]
            choices=lags if pay else (0,)
            for lag in choices:
                returns=sorted(due+((t+lag,) if pay else ()))
                future=tuple(x for x in returns if x>t+1)
                balance=free-100*pay+(100-loss)*(len(returns)-len(future))
                assert balance>=0
                key=(future,balance)
                a,b=new.get(key,(0.,0.))
                new[key]=(a+prob/len(choices),b+d/len(choices))
        pool=new
    assert abs(sum(p for p,d in pool.values())-1)<1e-10
    read=0.
    joint=np.zeros(28)
    for (due,free),(p,d) in pool.items():
        if free>=100:
            read+=p
            joint+=d
        if not loss:
            assert 100*len(due)+free==stock
    return launched,read,.5+np.abs(joint).sum()/4


def show(*xs):
    print(*[round(float(x),8) for x in xs])


if __name__=='__main__':
    verify()
    print('return delay, 75% and perfect stock at loss 0 then .01')
    for lag in (1,2,3,4,5,8,16,17):
        show(lag,*[required(lag,d,perfect) for d in (0,.01) for perfect in (False,True)])
    print('min and max delay, stock, mean loans before read, read funded, accuracy. All then odd')
    for lags in [(2,),(3,),(4,),(2,3),(2,3,4),(1,2,3,4,5)]:
        for stock in range(1,max(lags)+1):
            show(min(lags),max(lags),stock,*trial(stock*100,lags),
                 *trial(stock*100,lags,'odd'))
    print('delay 3, loss .01, stock then all and odd')
    for stock in (200,206,207,208,300,313,314):
        show(stock/100,*trial(stock,(3,),'all',1),*trial(stock,(3,),'odd',1))
    # Delay three, initial 2.07. One final read after 2m rounds.
    for loss in (F(1,100),F(1,1000),F(1,10000)):
        m=1+int(F(7,100)//loss)
        assert 2+loss*(m-1)<=F(207,100)<2+loss*m
        print('loss, max even rounds at 75% with 2.07 units and lag three',loss,2*m)
