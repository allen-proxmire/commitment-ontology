"""Readout by event order. A second experiment leaves B inactive."""
from pair import Model,paths
from math import log,isclose
from dataclasses import replace

def events(r,prefix):
    return [t for t,label,*rest in r["trace"] if label.startswith(prefix)]

if __name__=='__main__':
    print('p, first two sites, B payment, third dispatch, payment earlier')
    answers=[]
    for p in (1.,0.,.5):
        chance=0
        for r in paths(p,Model(k=3,stop=4.5),True):
            sends=events(r,'send')
            assert len(sends)>=3 and r['paid'] is not None
            before=r['paid']<sends[2]
            assert before==r['first'][1]
            chance+=before*r['prob']
            print(p,r['hist'][:2],round(r['paid'],6),sends[2],before)
        answers.append(chance)
    assert answers==[0,1,.75]
    print('payment before third dispatch, localized and superposition mixtures',
          sum(answers[:2])/2,answers[2])

    m=Model(rate_b=0,k=3,stop=2.95)
    print('B dormant, t=2.95, A sites, free, records, phase A, credit')
    rows={r['hist']:r for r in paths(.5,m,True)}
    for h,r in rows.items():
        assert r['first'] is None and r['n']==[2,0] and not r['flight']
        print(h,r['F'],r['record'],round(r['phase'][0],8),round(r['credit'],8))
    a,b=rows['LR'],rows['RL']
    for key in ('F','record','n','phase','flight','bank','sent','arrived'):
        assert a[key]==b[key]
    assert isclose(a['credit'],-b['credit']) and a['credit']>0
    print('B dormant, reset credit after second A payment, sites, third A payment, next dispatch')
    for clear in (False,True):
        times=[]
        for r in paths(.5,replace(m,stop=4.5,clear_after_two=clear),True):
            if r['hist'][-1]!='L':
                continue
            third=events(r,'pay-A')[2]
            following=[t for t in events(r,'send') if t>third]
            print(clear,r['hist'],third,following[0] if following else '-')
            if r['hist'] in ('LRL','RLL'):
                c=0 if clear else rows[r['hist'][:2]]['credit']
                assert abs(third+(1+c)/(3*log(1.25/.75))-following[0])<2e-8
                times.append(following[0])
        assert len(times)==2 and abs(abs(times[0]-times[1])-(0 if clear else .3))<1e-8
