"""Static homogeneous comparison within CO's lapse and stretch identifications."""
from fractions import Fraction as F

def compare(f,L):
    # c=1 and fixed reference length L in the unperturbed patch.
    N,W=f,1/f
    speed=N/W
    base=2*L
    ref_time=2*L/speed
    fixed_time=2*(L/W)/speed
    on_links=base/ref_time
    on_rod=base/fixed_time
    assert on_links==f*f and on_rod==N
    assert N/on_links==W
    return N,on_links,on_rod,on_links*f,N/on_links

if __name__=='__main__':
    print('free share, C2, fixed network route, fixed proper route, fixed network times share, ticks per return needed relative to flat')
    for f in (F(1),F(999,1000),F(99,100),F(19,20),F(9,10)):
        print(float(f),*[float(v) for v in compare(f,1000)])
    for length in (100,1000,10000):
        for k in range(1,101):
            f=1-F(k,10000)
            rate,links,rod,double,required=compare(f,length)
            assert 1-links==(1-f)*(1+f)
            assert 1-double==(1-f)*(1+f+f*f)
    print('300 checks of ratios and first-order coefficients')
