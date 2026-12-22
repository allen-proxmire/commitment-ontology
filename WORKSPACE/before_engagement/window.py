"""Locate the earliest B response. Counterfactuals change one sample only."""
from setup_pair import Q, trial, feed, times, stalled_trial
from dataclasses import replace

low, high = Q(3,23), Q(13,33)
gap = high-low
before = 2*Q(23,43)-1+low
fifth = Q(23,43)
need = 1-before-fifth

def samples(y):
    return [r for r in y['log'] if r[1]=='beat-B']


def at(y, label, index):
    return [r for r in y['log'] if r[1]==label][index-1]


def reply(gain):
    # This counterfactual begins with A5 already paid and A6 reserved.
    x4 = before+gain
    assert 0 < x4 < 1
    left, right, rec, bank = Q(23,20), Q(17,20), Q(3), 1
    x5 = x4+left/(1+left)
    pay = int(x5 >= 1 and left >= 1)
    left -= Q(pay,2)
    rec += Q(pay,2)
    assert left+right+rec+bank == 6
    return x4, x5, 1+pay, left, int(left>=1)


if __name__=='__main__':
    base = [trial(d) for d in (81,82)]
    for d, y in zip((81,82), base):
        print('input', d, 'A times', times(y), 'B times', times(y,'B'))
        for j,s in enumerate(samples(y),1):
            print('B', j, 'time, free L, progress before payment',
                  s[0], round(s[2],6), round(s[12],9))
        assert [round(s[2],6) for s in samples(y)]==[1.15,1.15,.15,.15 if d==81 else .65,1.15]
        assert times(y)[4]==7.7
        assert abs(samples(y)[2][12]-float(before))<1e-12
        z = reply(low if d==81 else high)
        assert abs(float(z[1])-samples(y)[4][12])<1e-12
        assert z[2]==y['count'][1] and abs(float(z[3])-y['f'][0])<1e-12
    b,c = base
    assert all(r[:11]+r[12:]==s[:11]+s[12:] for r,s in zip(samples(b)[:3],samples(c)[:3]))
    for label,j in [('beat-A',11),('beat-A',12),('beat-B',5)]:
        r,s = (at(y,label,j) for y in base)
        assert r[:11]==s[:11] # through both counts, excluding progress
    print('B4 gain difference', gap, float(gap))
    print('B4 gain needed to pay at B5', need, float(need))
    for name,g in [('low',low),('high',high),('midpoint',(low+high)/2)]:
        print('force either run to',name, 'B4, B5, B count, final L, can lend one',
              *[round(float(x),9) for x in reply(g)])
    # No change of gains before B5 can alter funding here for g in [low,high].
    assert reply(low)[2]!=reply(high)[2]
    assert low<need<high
    print('relative gain from low to high needed',float((need-low)/gap))
    print('window for an ideal delayed sample of the left balance at B4')
    assert Q(68,11)-9*Q(7,11)==Q(5,11)
    print('delay at most',float(Q(5,11)), 'including boundary if payment precedes sample')
    # No feed and two independent choices of one-unit supply.
    for n in (0,1,2,3):
        m = replace(feed,feed=((7.7,0,1.),)*n)
        z=[stalled_trial(d,m) for d in (81,82)]
        print('refill', n, 'counts',[y['count'] for y in z],
              'B5 scores',[round(samples(y)[-1][12],8) for y in z])
