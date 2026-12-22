"""Freeze the accepted no-fee 17-trip history, then shift availability only.
Time in .01, possibility in .0001. One free balance is temporarily locked.
"""
from relay import run

history=run(limit=17).path
assert history[-2:]==[(10660000,1,11660000),(11360000,0,12360000)]
start=1136
clear=1206
deadline=1236


def feasible(r,t,i,cut=10540):
    # Independent full replay. The hypothetical 18th can leave either
    # end. Test the bare price too. Keep processing serialized.
    if t<start or t>deadline:
        return False
    events=[]
    for k,(s,who,land) in enumerate(history+[(10000*t,i,10000*(t+100))]):
        events.extend([(s//10000,3,who,k),(land//10000,2,1-who,k),
                       (land//10000+40,0,1-who,k)])
    events.append((r,1,0,-1))
    cash=[35200,14800]
    held=[0,0]
    record=locked=last=active=pending=0
    for when,kind,j,k in sorted(events):
        dt=when-last
        last=when
        cash[0]-=dt
        cash[1]-=dt
        record+=2*dt
        if min(cash)<0:
            return False
        if kind==0:
            pending-=1
            if held[j]:
                record+=100
                if k==15:
                    assert j==0 and when==clear
                    locked+=9900
                else:
                    cash[j]+=9900
            held[j]=10000
        elif kind==1:
            assert locked==9900
            cash[0]+=locked
            locked=0
        elif kind==2:
            cash[j]-=100
            record+=100
            active-=1
        else:
            if cash[j]<(cut if k==17 else 10540) or active>=2:
                return False
            cash[j]-=10200
            record+=200
            active+=1
            pending+=1
        if min(cash)<0:
            return False
        assert sum(cash)+sum(held)+locked+record+10000*pending==50000
    assert not active and not pending and not locked
    return True


if __name__=='__main__':
    print('unlock fixed1208 react+2 earliest A B bare_price_possible')
    for r in range(clear,1307):
        choices=[[t for t in range(start,deadline+1) if feasible(r,t,i)] for i in (0,1)]
        bare=any(feasible(r,t,i,10200) for i in (0,1) for t in range(start,deadline+1))
        fixed=feasible(r,1208,0)
        react=feasible(r,r+2,0)
        assert fixed==(r<=1208) and react==(r<=1234)
        assert choices==[list(range(r,deadline+1)),[]] and bare==(r<=1236)
        if r in (1206,1208,1209,1234,1235,1236,1237,1306):
            print(r,fixed,react,*[min(row,default=None) for row in choices],bare)
    print('101 release times x 101 proposed starts x two endpoints at readiness threshold')
    print('unlock at clearance, delay 0.30 or delay 0.31, same total free plus locked')
    for t in (1206,1208,1234,1236):
        # Free at A and B assuming no new launch. B pays landing at 12.36.
        a=964-(t-start)-100
        b=564-(t-start)-100*(t>=deadline)
        print(t,a,b,a+b+9900)
