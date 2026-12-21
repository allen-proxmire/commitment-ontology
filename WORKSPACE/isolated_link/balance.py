"""Can the one link carry the energy of a source change? Units c=1."""
from fractions import Fraction as F

def crossing():
    for d in (F(1,2),F(1),F(3,2)):
        for reverse in (0,F(1,2),1):
            forward=d+reverse
            # initial endpoint energies include an unchanged base of 10 each,
            # plus total 2 shared so the donor holds d. Both start at rest.
            p=forward+reverse
            EL,ER=F(10),F(12)
            assert EL+ER==22 and p<min(EL,ER)
            assert EL+forward==10+d+reverse and ER+reverse==12-d+forward
            print('net rightward, returned, outward momentum per end, final separation speed',
                  d,reverse,p,round(float(p/EL+p/ER),8))
            if reverse==0:
                # One pulse sent from -1 at t=0, captured at +1 at t=2.
                # Test exact energy, momentum and first moment in both histories.
                for sign in (-1,1):
                    for t in (F(0),F(1),F(2),F(3),F(20)):
                        left=(EL,-p,-1-p*t/EL)
                        if t<2: parts=[left,(12-d,0,1),(d,d,t-1)]
                        else: parts=[left,(ER,p,1+p*(t-2)/ER)]
                        assert sum(E for E,P,x in parts)==22
                        assert sum(sign*P for E,P,x in parts)==0
                        assert sum(sign*E*x for E,P,x in parts)==sign*(2-2*d)
    print('P1 when retained and held amounts are fixed, conductance 1')
    from math import log
    for a,b in [(2,2),(1.5,2.5),(1,3)]:
        print(a,b,round(log(a/b),9))

def compensated(a,d,T,sign):
    # Inverse construction: an assigned energy current and stress on [-1,1].
    # Fixed endpoint sites and extra buffers at +/-a are ordinary, positive
    # point energies. They have no momentum. The smooth medium supplies flux.
    a,d,T=map(F,(a,d,T))
    X=[-1,-a,a,1]
    h=[-sign*d,sign*d/a,-sign*d/a,sign*d]
    E0=[1,d/a,d/a,1]
    assert sum(h)==0 and sum(x*e for x,e in zip(X,h))==0
    J=[-sum(h[:i]) for i in range(5)]
    W=[F(0)]
    for i in range(3): W.append(W[-1]+J[i+1]*(X[i+1]-X[i]))
    assert W[-1]==0 and max(map(abs,W))==d*(1-a)
    # q(s) smoothstep, 0<=s<=1; |dq/dt|<=15/(8T), |d2q/dt2|<=6/T^2.
    rho=2*max(map(abs,J))*F(15,8)/T+6*d*(1-a)/(T*T)
    for i in range(101):
        s=F(i,100)
        q=s**3*(10-15*s+6*s*s)
        v=30*s**2*(1-s)**2/T
        acc=60*s*(1-s)*(1-2*s)/(T*T)
        E=[e+q*z for e,z in zip(E0,h)]
        assert min(E)>=0
        assert sum(E)==sum(E0) and sum(x*e for x,e in zip(X,E))==0
        flux=[v*j for j in J]
        stress=[-acc*w for w in W]
        for k in range(4):
            # energy continuity across each point store
            assert v*h[k]+flux[k+1]-flux[k]==0
        for k in range(3):
            # momentum continuity throughout the open interval and stress
            # continuous at all stores. End stress vanishes.
            assert acc*J[k+1]+(stress[k+1]-stress[k])/(X[k+1]-X[k])==0
            for P in stress[k:k+2]:
                assert rho>=abs(P)+2*abs(flux[k+1])
        assert stress[0]==stress[-1]==0
    return rho

def main():
    crossing()
    print('a, energy in two buffers for unit transfer, continuous background for T=8, final potential fraction at x=2,5,10')
    for a in (F(1,4),F(1,2),F(3,4),F(9,10)):
        for T in (4,8,16):
            for sign in (-1,1):
                rho=compensated(a,1,T,sign)
                if T==8 and sign==1: base=2*rho
        ratios=[]; forces=[]; tides=[]
        for R in (2,5,10):
            naive=F(1,R-1)-F(1,R+1)
            screening=(1/(R-a)-1/(R+a))/a
            ratio=(naive-screening)/naive
            assert ratio==(1-a*a)/(R*R-a*a)
            ratios.append(round(float(ratio),9))
            for k,table in [(2,forces),(3,tides)]:
                total=F(1,(R-1)**k)-F(1,(R+1)**k)
                hidden=(1/(R-a)**k-1/(R+a)**k)/a
                table.append(round(float(1-hidden/total),9))
        print(a,round(float(2/a),7),round(float(base),7),*ratios)
        print('  fractions for acceleration and tidal difference',*forces,*tides)
    # At a=1 all endpoint energy changes are exactly canceled.
    print('a=1 collocated buffers: total density change 0 at each endpoint')
if __name__=='__main__': main()
