"""Identical local send probabilities on the fully funded square."""
from math import log
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'closed_pair'))
from pair import Rule,choices,stock,drain

Cmax=1-log(800/105)/30

def f(x,c=.5,floor=105):
    return c+log(x/floor)/30

def kernel(s,c,opts):
    if len(opts)==1:return {next(iter(opts)):1.}
    x,y,h=s
    j=log(x/y)/30
    if 3 in opts:
        a,b=f(x,c),f(y,c)
        p={1:1-b,2:1-a,3:a+b-1}
        assert abs(2-(p[1]+p[2])-(a+b))<1e-12
        assert abs(sum(p[k]*sum(Rule().fees(k)) for k in p)-(2+4*(a+b)))<1e-12
    else:
        p={1:(1+j)/2,2:(1-j)/2}
    assert abs(p[1]-p[2]-j)<1e-12 and min(p.values())>=-1e-12
    return p

def service(start,c):
    rule=Rule()
    @lru_cache(None)
    def solve(s):
        opts=choices(rule,s)
        if not opts:return np.array([0.,0.,0.,0.,stock(s)/100,0.])
        p=kernel(s,c,opts);v=np.zeros(6)
        for a,weight in p.items():
            z=solve(opts[a])
            v[:5]+=weight*z[:5]
            if 3 in opts:v[5]+=weight*(1+z[5])
        v[:4]+=[1,1+p.get(3,0),3 in opts,len(opts)==1]
        assert abs(stock(s)/100-(.02*v[0]+.04*v[1]+v[4]))<1e-10
        return v
    ans=solve(start)
    solve.cache_clear()
    return ans

def square():
    grid=np.arange(105,801)
    j=np.log(grid[:,None]/grid)/30
    for c in (.5,.6,.75,Cmax):
        a=c+np.log(grid/105)/30
        b=a[:,None]+a-1
        assert b.min()>=0 and b.max()<=1
        assert np.max(abs(a[:,None]-a-j))<1e-14
        assert abs((a[0]+a[0]-1)-(2*c-1))<1e-12
        # A shared draw covers both thresholds. Test every finite label.
        g=(np.arange(256)+.5)/256
        rounded=(g[:,None]<a).mean(axis=0)
        error=np.max(abs(rounded[:,None]-rounded-j))
        assert error<=1/256
        print('square',len(grid)**2,'c',round(c,9),'max_error_8bits',round(error,9))
        for x,y in [(105,105),(250,250),(400,200),(800,105)]:
            l,r=f(x,c),f(y,c)
            print('one_tick',x,y,*np.round([l-r,l+r,l+r-1,(1-l)*(1-r),.02+.04*(l+r)],9))

if __name__=='__main__':
    print('one_tick readyL readyR current crossings double private_gap expected_record')
    square()
    print('life x y c duration crossings all_options_ticks forced_ticks remaining initial_uninterrupted_full_options_ticks')
    for x,y in [(200,200),(250,250),(300,300),(400,200),(400,400)]:
        for c in [.5,.51,.55,.6,.7,.75,.8,.9,Cmax]:
            print('life',x,y,round(c,9),*np.round(service((x,y,0),c),8))
    print('same signed movement and final record despite a different history')
    # Two opposed departures then a wait, or first a wait then two
    # opposed departures. Begin with an available prior hold.
    rule=Rule(grace=True)
    finals=[]
    for word in [(3,0),(0,3)]:
        s=(250,250,1)
        for a in word:s=rule.step(s,a)
        print(word,s,stock(s),drain(s));finals.append(drain(s))
    assert finals[0]==finals[1]
