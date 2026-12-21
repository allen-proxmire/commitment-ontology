"""Apply the earlier flow memories at flight departures on a continuous ledger."""
from again import simulate  # loads the sibling paths
from flow import decide,inputs
from horizon import score
from collections import Counter
from heapq import heappush,heappop

# Time in hundredths of one flight. Money in ten-thousandths of a unit.
class Account:
    def __init__(self,a,b):
        self.start=100*(a+b)
        self.x=[100*a,100*b]
        self.busy=0
        self.pending=self.record=self.clock=0
        self.held=[0,0]
        self.events=[]
        self.check()

    def check(self):
        assert sum(self.x)+sum(self.held)+self.pending*10000+self.record==self.start
        assert 0<=self.busy<=self.pending

    def draw(self,t):
        dt=t-self.clock
        assert dt>=0
        self.clock=t
        self.x[0]-=dt
        self.x[1]-=dt
        self.record+=2*dt

    def advance(self,t):
        while self.events and self.events[0][0]<=t:
            when,k,i=heappop(self.events)
            self.draw(when)
            if min(self.x)<0:return False
            if k==0:
                self.pending-=1
                if self.held[i]:
                    self.x[i]+=9900
                    self.record+=100
                self.held[i]=10000
            else:
                self.busy-=1
                self.x[i]-=100
                self.record+=100
            self.check()
            if min(self.x)<0:return False
        self.draw(t)
        self.check()
        return min(self.x)>=0

    def send(self,i,header=False):
        self.x[i]-=10200+100*header
        self.record+=200+100*header
        self.pending+=1
        self.busy+=1
        heappush(self.events,(self.clock+100,1,1-i))
        heappush(self.events,(self.clock+140,0,1-i))
        self.check()
        return min(self.x)>=0

    def settle(self):
        return self.advance(max((t for t,k,i in self.events),default=self.clock))

def journey(mode,a,b,gap,slots,H):
    bank=Account(a,b)
    # Identical four-flight opening at the old 0.70 separation.
    for j,t in enumerate((0,70,104,174)):
        if not bank.advance(t) or not bank.send(j%2,j<2):
            return [],'opening',0
        assert bank.busy<=slots
    mem={}
    data=[]
    avail=0
    why='deadline'
    for n in range(1,H+1):
        if not bank.advance(174+n*gap):
            assert not data
            return [],'opening',0
        # Same conservative all-actions ready threshold as in the discrete
        # test. Score a funded proposal only while the actual route fits it.
        if min(bank.x)<10600:
            why='funds'
            break
        if bank.busy+2<=slots:avail+=1
        x,y=[v/100 for v in bank.x]
        j,p,k,_,_=inputs(x,y)
        action=decide(mode,x,y,0,n-1,mem,1000*a+b)
        if bank.busy+action.bit_count()>slots:
            why='capacity'
            break
        bank.x[0]-=100
        bank.x[1]-=100
        bank.record+=200
        for i in (0,1):
            if action&(1<<i):assert bank.send(i)
        data.append((k,[int(action==1)-(1-p+j)/2,int(action==2)-(1-p-j)/2,
                        int(action==3)-p]))
    if not bank.settle():
        assert not data
        return [],'opening',0
    assert bank.pending==bank.busy==0 and sum(bank.held)==20000
    return data,why,avail

if __name__=='__main__':
    print('floor gap slots rule runs opportunities served full opening_fail low_funds blocked double_room_checks coverage bin_error path_error loss_.10 loss_.50')
    for minimum in [115,126]:
        starts=[(a,b) for a in range(minimum,801,25) for b in range(minimum,801,25)]
        for gap,slots in [(100,2),(70,2),(70,3),(70,4)]:
            H=3200//gap
            for mode in ['zero1','offset1','zero12','offset12']:
                rows=[journey(mode,a,b,gap,slots,H) for a,b in starts]
                c=Counter(r[1] for r in rows)
                r=score([u[0] for u in rows],H)
                assert c['deadline']==r[0]
                print(minimum,gap,slots,mode,len(rows),H,r[1],r[0],c['opening'],c['funds'],
                      c['capacity'],sum(u[2] for u in rows),
                      *[round(float(r[i]),6) for i in (2,3,4,7,9)],flush=True)
        for gap in (70,100):
            results=Counter()
            for a in range(501):
                data,reason,count=journey('zero1',a,500-a,gap,4,3200//gap)
                assert not data
                results[reason]+=1
            print('five',gap,sorted(results.items()))
    from copy import deepcopy
    for gap in (70,100):
        bank=Account(250,250)
        for j,t in enumerate((0,70,104,174)):
            assert bank.advance(t) and bank.send(j%2,j<2)
        assert bank.advance(174+gap)
        needed=[250+(10600-x+99)//100 for x in bank.x]
        print('first check',gap,'ready',bank.x,'minimum starts cents',needed,'minimum total',sum(needed))
        assert len(journey('zero1',*needed,gap,4,1)[0])==1
        # Follow an action only when there is exactly one affordable
        # choice. The memory charge is still paid on every attempt made.
        for charge in (0,1):
            cur=deepcopy(bank)
            taken=''
            while True:
                choices={}
                for act in [1,2,3]:
                    s=deepcopy(cur)
                    if s.busy+act.bit_count()>2:continue
                    s.x=[x-100*charge for x in s.x]
                    s.record+=200*charge
                    if min(s.x)<0:continue
                    if all(s.send(i) for i in (0,1) if act&(1<<i)) and deepcopy(s).settle():
                        choices[act]=s
                if len(choices)!=1:break
                action,cur=choices.popitem()
                taken+='-ABX'[action]
                assert cur.advance(cur.clock+gap)
            assert not choices and cur.settle()
            print('forced',gap,charge,4+len(taken),'ABAB'+taken,'record',cur.record/10000)
