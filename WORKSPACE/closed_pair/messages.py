"""Worst-case lifetime when the left must be able to send k new bits."""
from functools import lru_cache
from pair import Rule,choices,check_path,drain,stock

def trade(start,rule):
    @lru_cache(None)
    def attainable(s):
        # Entry j is the greatest guaranteed duration with j bits outstanding.
        opts=choices(rule,s)
        reach={a:attainable(v) for a,v in opts.items()}
        ans=[0]
        def improve(j,T):
            if j==len(ans):ans.append(T)
            else:ans[j]=max(ans[j],T)
        # A fixed choice conveys no information.
        for f in reach.values():
            for j,v in enumerate(f):improve(j,1+v)
        # Right commits to sending. Left chooses send or withhold.
        if 2 in reach and 3 in reach:
            for j,(t,u) in enumerate(zip(reach[2],reach[3])):
                improve(j+1,1+min(t,u))
        assert all(x>=y for x,y in zip(ans,ans[1:]))
        return tuple(ans)
    result=attainable(start)
    attainable.cache_clear()
    return result

def timing():
    rule=Rule()
    @lru_cache(None)
    def T(s):
        return max((1+T(v) for v in choices(rule,s).values()),default=0)
    layer={(250,250,0)}
    print('choice_tick best_guaranteed_final_tick_when_sending_one_left_bit_here')
    for t in range(51):
        best=-1
        for s in layer:
            c=choices(rule,s)
            if 2 in c and 3 in c:best=max(best,t+1+min(T(c[2]),T(c[3])))
        if best>=0:print('choice',t,best)
        layer={v for s in layer for v in choices(rule,s).values()}

def example():
    rule=Rule();s=(250,250,0)
    path=[1,2,2,1]*3+[1,2]
    print('tick 14, alternative histories from the same prefix')
    for a in (2,3):
        end,p,q=check_path(rule,s,path+[a])
        print('action readyL readyR pending total_remaining maximum_final_tick',a,*end,stock(end),15+trade(end,rule)[0])
    for path in [[3]*10,([1,2,2,1]*12+[1,2])]:
        end,p,q=check_path(rule,s,path)
        assert not choices(rule,end)
        print('ticks, before release, after release, record, restart affordable',len(path),end,drain(end),p+q,bool(choices(rule,drain(end))))

if __name__=='__main__':
    print('initial at each end, guaranteed ticks for 0,1,... fresh left bits')
    for n in (150,200,225,250,300,400,500):
        print(n,*trade((n,n,0),Rule()))
    timing()
    example()
