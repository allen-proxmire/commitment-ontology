"""Static P1 and P7a comparison. Treating a flow potential as work is an extra test."""
from math import sinh,cosh,tanh,asinh,sqrt,isclose,log
from scipy.integrate import solve_ivp

def check():
    print('reference Lmin=kappa=1. extension, fractional imbalance, P1, conditional pull, constant-pull flux, excess %, work difference')
    for eps in [0,1.e-6,.001,.01,.04987562112089,.1,.25,1.]:
        y=asinh(sqrt(eps))
        z=tanh(y)
        L=(1/(1+z)+1/(1-z))/2
        J=2*y
        assert isclose(L,1+eps) and isclose(J,log((1+z)/(1-z)),abs_tol=1.e-14)
        U=2*y*y
        pull=4*y/sinh(2*y) if y else 2
        Jlin=sinh(2*y)
        err=100*(Jlin/J-1) if y else 0
        assert isclose(pull*Jlin,2*J)
        if y:
            h=1.e-6
            fd=(2*(y+h)**2-2*(y-h)**2)/(cosh(y+h)**2-cosh(y-h)**2)
            assert abs(fd-pull)<2.e-7
        print(*(f'{x:.9g}' for x in (eps,z,J,pull,Jlin,err,2*eps-U)))
    # Constant total free stock, no withdrawals. No departures from balance.
    f=5
    for y in (0,.05,.2):
        sol=solve_ivp(lambda t,x:-log((f+x[0])/(f-x[0])),[0,10],[f*tanh(y)],rtol=1.e-12,atol=1.e-14)
        LL=1/(1-(sol.y[0]/f)**2)
        assert all(a>=b for a,b in zip(LL,LL[1:]))
        print('initial y, L start, L after 10',y,LL[0],LL[-1])
    # An isolated edge has no external source at either end.
    print('P1 sum at ends = 0. simultaneous positive stationary sinks cannot be supplied.')
    for n in (.99,.98,.95):
        assert log(n/n)==0
        print('equal fractions, length, difference potential',n,1/n,0)
    # Embedded comparison. Match a constant force at L=1, vary distance.
    print('L, relative inverse-square attraction, relative adiabatic pressure (e L fixed), relative trial pull')
    for L in (.95,1.,1.05):print(L,1/L**2,1/L**2,1.)

if __name__=='__main__':check()
