"""Two charged renewals and a shared supply. Integer units of 1/60 progress."""
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as Q

# Leaves 0 through 3. Centre selects the lowest-priority incident edge.
# Each leaf votes back. Input specifies winning edge, never a refill.
A=(0,1,0,2,3)
B=(0,0,1,2,3)

def run(word,initial=1,blind=False,exchange=False,priority=0,steps=16):
    f=[3,1,3,3,3] # one half per integer
    x=[0,initial]
    c=[0,0]
    rows=[]
    for t in range(1,steps+1):
        before=f[0]
        sample=before if not blind or t!=15 else 1
        # Exchange just the receiver's input at the critical sample.
        if exchange and t==15:
            assert sample in [1,2]
            sample=3-sample
        if x[0]<60:x[0]+=20*before
        if x[1]<60:x[1]+=2*sample
        for i in [priority,1-priority]:
            if x[i]>=60 and f[0]>=2:
                f[0]-=1
                c[i]+=1
                x[i]-=60
        if t%3==0 and t//3<=len(word):
            j=1+word[t//3-1]
            if abs(f[0]-f[j])==2:
                f[0],f[j]=f[j],f[0]
        assert min(f)>=1 and sum(f)+sum(c)==13
        rows.append((before,tuple(f),tuple(x),tuple(c)))
    return rows

if __name__=='__main__':
    for name,word in [('A',A),('B',B)]:
        rows=run(word)
        print(name,word,'beat, centre before, pools after incl transfers, progress in sixtieths, counts')
        for t,(v,f,x,c) in enumerate(rows,1):
            print(t,v/2,tuple(k/2 for k in f),x,c)
    a,b=map(run,[A,B])
    assert a[11][1:2]==b[11][1:2] and a[11][2][1]==b[11][2][1]==41
    assert a[14][1:]==((3,1,1,1,1),(20,55),(6,0))
    assert b[14][1:]==((3,1,1,1,1),(20,53),(6,0))
    assert [r[15][3] for r in (a,b)]==[(7,1),(7,0)]
    for options in ({},{'priority':1},{'blind':True},{'exchange':True}):
        got=[run(w,**options)[-1][3][1] for w in (A,B)]
        print('receiver counts after beat 16',options,got)
        assert got==([0,0] if 'blind' in options else [0,1] if 'exchange' in options else [1,0])
    # Exact thresholds, using real-valued progress b at start. At zero
    # stock-history offset the pre-payment values are 60 and 58 on beat 16.
    for initial in [Q(0),Q(1,2),Q(1),Q(3,2),Q(2),Q(3),Q(4)]:
        print('initial progress in sixtieths, receiver counts',initial,
              [run(w,initial=initial)[-1][3][1] for w in (A,B)])
    # Match complete physical states except B's progress. Require no
    # B renewals yet, enough stock to pay both, equal A state and counts.
    matches=defaultdict(Counter)
    schedules=Counter()
    for w in product(range(4),repeat=5):
        rows=run(w)
        _,f,x,c=rows[14]
        if f[0]==3 and c[1]==0:
            matches[f,x[0],c][x[1],rows[15][3][1]]+=1
            schedules[''.join(str(int(row[0]==3)) for row in rows[::3])]+=1
    print('all words 1024, eligible states at 15 and (B progress, B count at 16): multiplicities')
    for key,v in sorted(matches.items()):print(key,sorted(v.items()))
    print('eligible schedules',sorted(schedules.items()))
    assert sum(schedules.values())==sum(sum(v.values()) for v in matches.values())
    # Earlier sample schedule alone cannot grant access across a
    # disjoint site. No transfer occurs inside the last 3-beat window.
    for w in (A,B):
        rows=run(w)
        print('window receiver increments', [2*row[0] for row in rows[12:15]])
