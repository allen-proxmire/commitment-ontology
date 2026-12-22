"""Compare equal-sample passive probes, static inference and paired demand."""
import sys
from pathlib import Path
from math import log,pi,expm1
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'moving_clue'))
from crowd import green,rates

origin=(0,0,0)
def hole(p,n):
    return float(green(p,n)/green(origin,n))
if __name__=='__main__':
    a=log(3)
    print('asymptotic r m, passive/static slowdown, paired/static slowdown',
          *(round(x,9) for x in (1/(4*pi*green(origin,64)),(2/3)/a,1/a)))
    print('offset, m, r*m, static slowdown, passive slowdown, paired slowdown, passive/static')
    for p in [(0,0,j) for j in (1,2,4,5,8,16,32)]+[(0,3,4)]:
        m=hole(p,96)
        assert abs(m-hole(p,72))<1e-9
        r=sum(i*i for i in p)**.5
        stat=-expm1(-a*m)
        passive=(2/3)*m
        paired=m/(1+m)
        assert 0<passive<stat
        for L in [11,36]:
            observed=rates([origin,p],72,L)[0]/rates([origin],72,L)[0]
            assert abs(observed-(1-paired))<1e-9
        print(p,*[round(v,9) for v in (m,r*m,stat,passive,paired,passive/stat)])
    for stock in (1.5,2,5,10,100,1000):
        print('high stock, asymptotic passive/static for unit jumps',
              stock,round(1/(stock*log(stock/(stock-1))),8))
