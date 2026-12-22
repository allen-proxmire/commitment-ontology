"""An exact repeat cycle with paid external inputs. Compare off-cycle operation."""
from fractions import Fraction as Q
from dataclasses import replace
from supply import run,Setup,times

T=7/11
slots=(4,7,10,13,16,19,22)

def cycle():
    # Identical free amounts after the advance. One held unit is on R.
    f=Q(2)
    a=Q(0)
    n=0
    for j in range(1,23):
        a+=f/(1+f)
        if a>=1:
            a-=1
            # R returns 1/2, is selected again, advances one.
            # L pays B on the same beat. A acts first on R.
            assert f>=1 and f+Q(1,2)>f
            f-=Q(1,2)
            n+=1
        print(j,'post-beat free per end',f,'remainder',a,'count per clock',n)
        if j in slots:
            assert f==1
            f+=1
    assert (f,a,n)==(2,0,14)
    print("end after final refill",f,a,n,"permanent record added",n,"inflow",2*len(slots))

def setup(periods):
    feed=tuple(((22*q+i+.5)*T,j,1) for q in range(periods) for i in slots for j in [0,1])
    return Setup(2.,3.,2.,tb=T,policy='rich',feed=feed)

def history(h,n):
    return (h*n)[:n]

if __name__=='__main__':
    cycle()
    for branch in ('L','R','LR','RLLR'):
        x=run(history(branch,2200),setup(100))
        # Cutoff at the last beat, before the last two units enter.
        assert x['f']==(1.,1.) and x['count']==(1400,1400) and x['received']==1398
        assert max(abs(v) for v in x['carry'])<1e-8 and x['bank']==1
        assert x['credit']==0 and not x['flights']
        print('2200 beats, pattern',branch,x['count'],x['received'],x['rec'])
    m=setup(10)
    print('220 beats, case, input, counts, internal arrivals, first A payment disagreement with all-L')
    for tag,mm in [('equal',m),('B 0.1 percent slower',replace(m,tb=T*1.001)),
                   ('original B',replace(m,tb=17/11)),('left extra .01',replace(m,left=2.01))]:
        ref=times(run('L'*220,mm))
        for h in ('L','R','LR','RL'):
            x=run(history(h,220),mm,detail=True)
            a=times(x)
            pos=next((j+1 for j in range(max(len(a),len(ref))) if a[j:j+1]!=ref[j:j+1]),None)
            print(tag,h,x['count'],sum(e[1].startswith('arrive') for e in x['log']),pos)
    print('first missed left supply, runs after a single removal, count or zero-stock boundary')
    broken=replace(m,feed=m.feed[1:])
    for h in ('L','R','LR','RL'):
        try:
            x=run(history(h,220),broken)
        except ValueError as exc:
            if 'zero free stock' not in str(exc):
                raise
            print(h,str(exc))
        else:
            print(h,x['count'])
