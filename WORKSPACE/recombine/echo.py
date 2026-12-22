"""Two finite flights on each alternative. No credit intervention."""
from math import log,isclose
from routes import Setup,evolve

g,u,v=log(7/5),log(5/3),log(3)
r=33/49

def tune(d):
    return (1/g+r/v)/(1-d*(u/g+r*(2-u/v)))

def durations(d):
    k=tune(d)
    return (1/(k*g),d,(1/k-d*u)/v,d,d*u/g)

def residual(d):
    a,_,b,_,z=durations(d)
    return (55/63)*(a+2*d+z)+(99/91)*b-1

def root():
    # residual is affine, including its limiting value at d=0
    return -.15*residual(0)/(residual(.15)-residual(0))

def echo(d,scale=1.,b=11/17):
    m=Setup(k=scale*tune(d),delay=d,b=b)
    return evolve(['LR','RL'],m,finish=True)

def verify(d):
    x,y=echo(d)
    a,delay,b,_,z=durations(d)
    assert min(a,delay,b,z)>0 and tune(d)*d*u<1
    assert isclose(a+z+r*(2*d+b),1,abs_tol=1e-13)
    elapsed=1+sum(durations(d))
    for w in [x,y]:
        assert [j[1] for j in w.events]==['A','send','arrive','send','arrive','A']
        assert w.f==[1.25,1.25] and w.record==[.5,.5] and w.n==[2,0]
        assert abs(w.credit)<1.e-11 and not w.packets
        assert abs(w.times()[-1]-elapsed)<1e-12
        assert max(abs(w.events[i+1][0]-w.events[i][0]-t)
                   for i,t in enumerate(durations(d)))<1e-12
    assert abs(x.phase[1]-y.phase[1]-residual(d)*7/17)<1e-13
    return x,y

if __name__=='__main__':
    print("delay, conductance, second A, credit LR, B progress LR/RL, difference")
    for d in (root(),.01,.05,.10,.15,.20):
        x,y=verify(d)
        print(*(round(a,14) for a in [d,tune(d),x.times()[-1],x.credit,x.phase[1],
                                     y.phase[1],x.phase[1]-y.phase[1]]))
    assert abs(residual(root()))<1e-14
    print("fully matched event sequence, time label free credit in-flight")
    for w in verify(root()):
        print(w.route)
        for t,label,f,c,n in w.events:
            print(round(t,12),label,*f,round(c,12),n)
    print("sensitivity, delay k multiplier credit LR B progress gap")
    for d in (root(),.15):
        for scale in (.99,.999,1.,1.001,1.01):
            x,y=echo(d,scale)
            print(d,scale,x.credit,x.phase[1]-y.phase[1])
    print("continuation through B, delay, B first times")
    for d in (root(),.15):
        w=evolve(['LR','RL'],Setup(k=tune(d),delay=d),until=2.8)
        print(d,*(x.times('B')[0] for x in w))
    for i in range(1,221):
        verify(i/1000)
    print("220 positive delays verified, step .001")

def family(F):
    # Re-derive both matching conditions at other initial balances.
    def share(z):
        return z/(1+z)
    G,U,V=log(F/(F-.5)),log((F-.5)/(F-1)),log((F+.5)/(F-1))
    R,S,T=[share(z)/share(F) for z in (F-1,F-.5,F+.5)]
    H=1/(Setup().a*share(F))
    def invk(d):
        return (H-d*(U/G+R*(2-U/V)))/(1/G+R/V)
    def diff(d):
        a=invk(d)/G
        b=(invk(d)-d*U)/V
        return S*(a+2*d+d*U/G)+T*b-H
    d=-diff(0)/(diff(1)-diff(0))
    k=1/invk(d)
    if not(d>0 and k>0 and 0<k*d*U<1):
        return d,k,False
    x,y=evolve(['LR','RL'],Setup(F,k,d),finish=True)
    assert max(abs(z-(F-.5)) for z in x.f+y.f)<1e-12 and x.record==y.record==[.5,.5]
    assert not x.packets and not y.packets
    assert len(x.times('send'))==len(y.times('send'))==2
    assert max(abs(x.credit),abs(y.credit),abs(x.phase[1]-y.phase[1]))<1.e-11
    assert all(abs(a-b)<1e-12 for a,b in zip(x.times(),y.times()))
    return d,k,True

if __name__=='__main__':
    print("retuned family, free stock per side, delay, conductance, feasible for this order")
    for F in (1.6,1.625,1.65,1.70,1.74,1.75,1.76,1.875):
        print(F,*family(F))
    total=sum(family(i/1000)[2] for i in range(1600,1751))
    assert total==151
    print(total,"of 151 retuned matches from 1.60 through 1.75")
