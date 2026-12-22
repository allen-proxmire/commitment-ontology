"""A physical use for the distinction using the original threshold rule."""
from gate import encounter,row,cases
from itertools import product
def response(x,path):
    for d in path:
        x,h,_=encounter(x,d)
    return int(h)

if __name__=='__main__':
    bins=[0,1,2,4,5]
    for n in range(1,4):
        paths=[]
        for path in product(range(32,37),repeat=n):
            bits=[response(x,path) for x in bins]
            if bits in ([0,1,0,1,0],[1,0,1,0,1]):paths.append(path)
        print('length, separating paths',n,paths)
        assert bool(paths)==(n==3)
    right=0
    for i,j,k in cases:
        x=row(i,j,k)[3]
        trace=[]
        # Three prepared deliveries. Start with .75 free, 3 cargo and one held.
        b=3;tray=record=0;spare=3
        for d in (34,36,33):
            for _ in range(d):
                if x<108:x+=b
            spare-=1;b+=4
            yes=False
            for elapsed in range(3):
                if x<108:x+=b
                if x>=108:
                    yes=elapsed==0
                    x-=108;b-=4;record+=2;tray+=2
                    break
            assert b==3 and b+4*spare+tray+record+4==19
            trace.append((x,yes))
        assert trace[-1][1]==bool(response(row(i,j,k)[3],(34,36,33)))
        right+=trace[-1][1]==i
        print('first and stalls, progress and immediate responses',i,j,k,trace)
    assert right==7
    # A second gate, derived from the independent-start optimization.
    from gate import trial,best
    bits=[];original=[]
    for i,j,k in cases:
        y=row(i,j,k)[0]
        z=y
        lag=0
        while z%7 not in (0,2,5):
            lag+=1
            z+=3
        r=trial(i,j,k,lag=lag,threshold=114)
        x=r[3][1]
        assert r[3][0]==y and x==row(i,j,k,common=lag)[3]
        bits.append((i,x))
        assert (x in (0,4))==(y==3)
        original.append((y==3,row(i,j,k)[3]))
        print('cyclic, 114, first and stalls, first remainder, lag, last, flag',i,j,k,y,lag,x,int(x in (0,4)))
    assert best(bits)==7
    print('progress 4 gate, best recovery of original flag',best(original),'of 8')
    # Inspect all attainable lags if 112 is retained with the original
    # unique-eligibility convention. The second claim must occur by beat 36.
    permitted=[]
    for lags in product(range(3),range(3),range(2)):
        a=[(i+j==2,row(i,j,k,common=lags[i+j])[3]) for i,j,k in cases]
        permitted.append(best(a))
    assert max(permitted)<8
    print('lag maps with guaranteed distinct second claimant, count and best flag score',len(permitted),max(permitted))
    for target in [(0,4),(2,4)]:
        for n in range(1,8):
            paths=[]
            for path in product(range(32,37),repeat=n):
                flags=[response(x,path) for x in range(7)]
                if all(flags[i]==int(i in target) for i in range(7)) or all(flags[i]==int(i not in target) for i in range(7)):
                    paths.append((path,flags))
            if paths:
                print('first minimal schedule and flags for',target,paths[0]);break
        assert paths
