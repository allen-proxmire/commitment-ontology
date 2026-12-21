"""Independent P2 check. This is a controlled energy example, not a stock-to-energy rule.
Units absorb the proper cell volume. The illustrative P2 threshold is one."""
from math import sin,cos,sqrt,acos,degrees,radians
from fractions import Fraction as Q

def beams(a,b,theta):
    # In the plane of two beams the least-frame observer has velocity
    # (sqrt(a)*n1+sqrt(b)*n2)/(sqrt(a)+sqrt(b)). The incoming energies
    # become equal and their directions opposite in that frame.
    if a*b==0 or theta==0:
        return 0.
    c,s=cos(theta),sin(theta)
    ux=(sqrt(a)+sqrt(b)*c)/(sqrt(a)+sqrt(b))
    uy=sqrt(b)*s/(sqrt(a)+sqrt(b))
    gamma2=1/(1-ux*ux-uy*uy)
    left=gamma2*a*(1-ux)**2
    right=gamma2*b*(1-ux*c-uy*s)**2
    assert abs(left-right)<1.e-10
    least=sqrt(a*b)*(1-c)
    assert abs(left+right-least)<1.e-10
    return least

def main():
    print('energy per beam, crossing angle, least-frame amount, strictly over one')
    for a in [.25,.5,.75,1.]:
        for degree in (0,60,90,120,180):
            v=beams(a,a,radians(degree))
            print(a,degree,round(v,8),v>1+1.e-12)
    print('critical angle for 0.75 each',round(degrees(acos(1-1/.75)),7))
    checks=0
    for i in range(1,11):
        for j in range(1,11):
            for k in range(1,181):
                beams(i/10,j/10,radians(k))
                checks+=1
    print('frame cross-checks',checks)
    # Two one-step deposits in the same cell. They pass and leave if not triggered.
    for lag in (0,1,2):
        peak=max(beams(.75*(t==0),.75*(t==lag),radians(180)) for t in range(3))
        print('head-on delay, peak, crossed',lag,peak,peak>1)
    # Launch from opposite ends, one link per step, no reflection. Deposit
    # total 0.75 per pulse evenly across width samples on an existing site only.
    print('sites left-right launch lag widths 1 and 2: peak on sites')
    for n in range(2,9):
        for lag in (0,1):
            peaks=[]
            for w in (1,2):
                peak=max(beams((.75/w)*(0<=t-i<w),(.75/w)*(0<=t-lag-(n-1-i)<w),radians(180))
                         for i in range(n) for t in range(n+lag+w))
                peaks.append(peak)
            print(n,lag,*peaks)
            assert (peaks[0]>1)==((n-1+lag)%2==0) and peaks[1]<=.75
    # Stock cap control is deliberately separate. Two former places at or below
    # C cannot fund two strictly over C with the same stock and no external source.
    for n in [1,2,3]:
        total=2*Q(5)-Q(1,100)-n*Q(1,100)
        print('stock example: new places, available per place, above 5',n,float(total/n),total/n>5)
    # An exact return to the initial empty record fails even if all holders vanish.
    for oldP,oldR in [(Q(1),Q(9)),(Q(302,100),Q(198,100))]:
        charge=Q(1,100)
        P,R=oldP-charge,oldR+charge
        assert P+R==oldP+oldR and R>oldR
        print('after closure P R; missing if all record carriers erased',float(P),float(R),float(oldP+oldR-P))
if __name__=='__main__':
    main()
