"""Where stock, signed flow and two phase conventions agree or separate."""
from math import log
from supply import run
from counts import base,shares
from motion import TA,M,R

if __name__=='__main__':
    print('beat, signed P1 drive at A sample, sampled L-R difference, width, fixed L minus fixed R earned, counts')
    width=L=Rsum=0.
    x=run('L'*8,base,detail=True)
    for j,((stock,_),(left,right)) in enumerate(zip(x['samples'],shares()),1):
        u,v=stock
        J=base.k*log(u/v)
        step=float(left-right)
        assert abs(step-(u-v)/((1+u)*(1+v)))<1.e-14
        assert abs(J-base.k*log(float(left/(1-left)/(right/(1-right)))))<1e-14
        lower=min(float(a*(1-a)) for a in (left,right))
        assert lower*abs(J)/base.k-1e-12<=abs(step)<=abs(J)/(4*base.k)+1e-12
        width+=abs(step)
        L+=float(left)
        Rsum+=float(right)
        print(j,*[round(z,9) for z in (J,step,width,L-Rsum)],int(L),int(Rsum))
    y=run('R'*8,base)
    assert (int(L),int(Rsum))==(x['count'][0],y['count'][0])
    print('conditional continuous clock phases up to beat six, using f as local rate multiplier')
    z=run('L'*6,base,detail=True)
    area=[0.,0.]
    for a,b in zip(z['log'],z['log'][1:]):
        dt=b[0]-a[0]
        for i in (0,1):
            f=a[2+i]
            area[i]+=f/(1+f)*dt/TA
    print('fixed L and R, continuous',area,'difference',area[0]-area[1])
    print('fixed L and R, beat sums',[sum(float(s[i]) for s in shares()[:6]) for i in (0,1)])
    print('same three payments and',sum(e[1].startswith('arrive') for e in z['log']),'arrivals')
    print('free ring six nominal intervals, rest phase magnitude, k=pi phase magnitude, relative')
    print(6*TA*M,6*TA*(M+2*R),6*TA*2*R)
    print('interval spent with nonzero signed drive, accumulated absolute and signed drive through six')
    gross=net=dt_tot=0.
    for a,b in zip(z['log'],z['log'][1:]):
        dt=b[0]-a[0]
        J=base.k*log(a[2]/a[3])
        gross+=abs(J)*dt
        net+=J*dt
        dt_tot+=dt*(J!=0)
    print(dt_tot,gross,net)
    sends=sum((1 if e[1]=='send-L' else -1) for e in z['log'] if e[1].startswith('send'))
    assert abs(sends+z['credit']-net)<1e-8
