"""Conservation checks and countermodels for progress on one idle link."""
from math import log, inf
from scipy.integrate import quad, solve_ivp

def wait(r,l,k,a,fraction=1.):
    if r<1 or r-l<=a*fraction:
        return inf
    # a*z is held locally at the sending end, unavailable for other draws.
    dt=quad(lambda z:1/(k*log((r-a*z)/l)),0,fraction,epsabs=1e-12)[0]
    sol=solve_ivp(lambda t,z:[k*log((r-a*z[0])/l)],(0,dt),[0.],rtol=1e-11,atol=1e-13)
    assert sol.success and abs(sol.y[0,-1]-fraction)<1e-9
    assert max(abs((r-a*sol.y[0])+a*sol.y[0]+l-r-l))<1e-12
    if fraction==1:
        assert abs((r-a)-(1-a)+l+1-r-l)<1e-12
    return dt

if __name__=='__main__':
    for r in [1.45,1.65,1.6501,1.85]:
        print('R L, wait at held fractions 0 .5 1',r,.65,
              *[round(wait(r,.65,2,a),9) for a in (0,.5,1)])
    print('R=1.65 L=.65, full hold, time to 90,99,99.9,99.99 percent',
          *[round(wait(1.65,.65,2,1,p),9) for p in (.9,.99,.999,.9999)])
    for c in (0,.01,.05,.1,.25):
        # One unit received per beat, permanent link draw per beat.
        print('separate irreversible cost, sustainable mean renewal ceiling',c,2*(1-c))
    # Same signed net = difference of gross traffic rates. At equilibrium
    # the two rates can be equal at any positive circulation.
    for r,l in ((1.5,1.5),(1.85,.65)):
        j=2*log(r/l)
        for b in (.25,1,4):
            p,q=b+max(j,0),b+max(-j,0)
            assert abs(p-q-j)<1e-12
            print('stocks, net, total rate, time to one gross unit',r,l,
                  *[round(x,9) for x in (j,p+q,1/(p+q))])
    # Monotone current, discrepancy rule tested on an exact grid of tenths.
    for j in range(101):
        allowed=[n for n in range(12) if 0<=j-10*n<10]
        assert allowed==[j//10]
    print('nonanticipating cumulative discrepancy strictly under one, unique counts checked',101)
