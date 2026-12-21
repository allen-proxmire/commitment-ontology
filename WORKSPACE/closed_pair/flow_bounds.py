"""Impose the mean flow wherever feasible and bound expected service life."""
from math import log,isclose
from functools import lru_cache
from pair import Rule,choices

def solve(start):
    rule=Rule()
    @lru_cache(None)
    def value(s):
        c=choices(rule,s)
        if not c:return (0.,)*8
        child={a:value(v) for a,v in c.items()}
        if len(c)==1:
            v=next(iter(child.values()))
            return tuple(v[i]+(0 if i in (5,6,7) else 1) for i in range(8))
        assert 1 in c and 2 in c
        x,y=s[:2]
        # Exact independent product-test offer probabilities on the one real port.
        assert 100<x<=1600 and 100<y<=1600
        l=log(x/100)/30;r=log(y/100)/30;j=l-r
        top=1-abs(j) if 3 in c else 0.
        match=l*r+(1-l)*(1-r) if 3 in c else 0.
        def E(i,d):
            # Probability d of a joint launch. The other two probabilities
            # add to 1-d and their difference must equal j.
            probs={1:(1-d+j)/2,2:(1-d-j)/2,3:d}
            assert 0<=d<=top+1e-12 and min(probs.values())>=-1e-12
            assert isclose(sum(probs.values()),1.)
            return sum(probs[a]*v[i] for a,v in child.items())
        low=1+min(E(0,0),E(0,top))
        high=1+max(E(1,0),E(1,top))
        single=1+E(2,0)
        joint=1+E(3,top)
        product=1+E(4,match)
        # Count decisions where the mean can be honored, under product control.
        eligible=1+E(5,match)
        # Separately bound the expected number of decision points
        # with both message branches available.
        h=int(3 in c)
        caplow=h+min(E(6,0),E(6,top))
        caphigh=h+max(E(7,0),E(7,top))
        assert low-1e-9<=min(single,joint,product)<=max(single,joint,product)<=high+1e-9
        return low,high,single,joint,product,eligible,caplow,caphigh
    ans=value(start)
    value.cache_clear()
    return ans

if __name__=='__main__':
    print('L R minimum_expected maximum_expected fair_tie most_joint independent_with_fair_fallback eligible_independent min_choice_count max_choice_count')
    for x,y in [(150,150),(200,200),(225,225),(250,250),(300,300),(400,200),(400,400),(500,500)]:
        print(x,y,*(round(v,7) for v in solve((x,y,0))))
