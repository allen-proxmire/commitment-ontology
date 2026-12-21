"""Autonomous meetings after an initial launch. Exact relativistic kinematics, c=hbar=1."""
from fractions import Fraction as F
from math import sqrt

def flights(mass=10, energy=1, length=1, count=120):
    M,e,L=map(F,(mass,energy,length))
    E,p,t,tau=M,F(0),F(0),F(0)
    for n in range(count):
        u=E+p
        v=p/E
        dt=L/(1-v)
        proper=dt*M/E
        assert e*proper==F(energy)*length
        newL=L+2*v*dt
        # At the right end the incident ray has momentum +e. The reflected ray goes left.
        u1=u+2*e
        e1=e*M*M/(u*u1)
        E1,p1=E+e-e1,p+e+e1
        assert E1**2-p1**2==M**2 and E1+e1==M+energy
        assert (E1+p1)==u1 and p+e==p1-e1
        assert newL==(1+v)*dt and e*L*u==F(energy)*length*M
        assert e*dt==F(energy)*length*E/M and e*dt>=F(energy)*length
        yield dict(n=n,t=t,tau=tau,e=e,E=E,p=p,v=v,L=L,dt=dt,proper=proper,light=4*e*dt)
        t+=dt; tau+=proper
        L,E,p,e=newL,E1,p1,e1

def main():
    print('flight (first=0), separation, ray energy, speed per end, duration, proper duration, light draw/delta')
    rows=list(flights(count=160))
    for n in (0,1,2,3,4,5,8,12,20):
        r=rows[n]
        print(n,*['%.9g'%float(r[x]) for x in ('L','e','v','dt','proper','light')])
    for n in (2,4,8,16,32,64):
        total=sum(r['dt'] for r in rows[:n])
        print('completed paired flights, pairs per duration, last share, inverse time concentration',n,
              *['%.9g'%float(x) for x in (n/total,rows[n-1]['dt']/total,
                   total*total/sum(r['dt']**2 for r in rows[:n]))])
    for M in (10,100,1000):
        seq=list(flights(mass=M,count=11))
        print('M, separation after ten trips, limiting speed',M,round(float(seq[10]['L']),8),sqrt(1-(M/(M+1))**2))
    for budget in (1,2,6):
        for endpoint in (False,True):
            cost=F(0)
            for n,r in enumerate(rows):
                extra=2*(r['E']+r['p']**2/r['E'])*r['dt'] if endpoint else 0
                charge=F(1,100)*(r['light']+extra)
                if cost+charge>budget-1: break
                cost+=charge
            else: raise AssertionError
            print('budget, include endpoint draw, complete trips, left, next full cost',
                  budget,endpoint,n,round(budget-float(cost),9),round(float(charge),9))
    # Without a physical carrier, one simultaneous swap fixes the sole unmarked state.
    # A pressure-balanced comparison: each null stream has density 1/2.
    density=F(1,2)
    for tension in (F(0),2*density):
        rho=2*density+tension; stress=2*density-tension
        assert rho+stress==4*density
        print('counterflow, minimal tension energy, total density, pressure, draw/delta per length',
              tension,rho,stress,rho+stress)

if __name__=='__main__': main()
