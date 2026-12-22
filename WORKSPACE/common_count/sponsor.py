"""Controls for the sponsor, the timing of the next advance, and settlement."""
from dataclasses import replace
from beat import run,times,checks,freeze,flip
from prefix import m,route

if __name__=='__main__':
    print("rule, A schedules match, states match, A remainders, record at both endpoints")
    for rule in ('local','direct','advance'):
        x,y,c,d=checks(route[:6],replace(m,rule=rule))
        print(rule,c,d,x['carry'][0],y['carry'][0],x['rec'],y['rec'])
    print("advance through renewal, weight, A renewals, B renewals, left at third B beat, B progress just before funding")
    for cap in [5,6]:
        for p in (1.,0.,.5):
            x=run(route,replace(m,advances=cap),p,True)
            e=[row for row in x['log'] if row[1]=='beat-B'][2]
            print(cap,p,x['count'][0],x['count'][1],e[2],e[-1])
            assert x['count'][1]==(2 if cap==5 or p==1 else 1)
    print('benchmark trace, first 6 beats')
    base=run(route[:6],m,detail=True)
    for row in base['log']:
        print(row)
    print('settle at 6, outcome, state after two further beats')
    settle=replace(m,resolve_after=6)
    for i,s in enumerate('LR'):
        out=[]
        for h in (route[:6],flip(route[:6])):
            prefix=run(h,m,detail=True)
            x=run(h+s+s,settle,detail=True)
            old=prefix['log'][:-1]
            assert x['log'][:len(old)]==old
            released=x['log'][len(old)]
            assert released[1]=='resolved' and released[2:6]==(2.25,2.75,1.5,1.)
            assert x['seq'][-2][1:]==('A',i)
            assert all(a<=b for a,b in zip(prefix['rec'],x['rec']))
            out.append(freeze(x))
        assert out[0]==out[1]
        print(s,out[0])
    # Same future input for both histories. This isolates residual A progress.
    h='LRLLRR'
    a,b,c,d=checks(h,m)
    assert c and not d
    assert a['seq']==b['seq']
    s,t=freeze(a),freeze(b)
    assert s[:3]==t[:3] and s[4:]==t[4:] and s[3][1]==t[3][1]
    print('same prior payments and link state. A remainder, then B payments for identical LL continuation')
    for g,x in zip((h,flip(h)),(a,b)):
        print(g,x['carry'][0],times(run(g+'LL',m),'B'))
    assert times(run(h+'LL',m),'B')!=times(run(flip(h)+'LL',m),'B')
