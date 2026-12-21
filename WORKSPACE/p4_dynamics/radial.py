"""Causal weak-field comparison. Exact retarded spherical sector, shell stock.
c = radial spacing = tick = 1. All totals below omit a common factor 4 pi.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

def run(amp=.12,order=16,p0=8.,steps=240,eps=1.e-6):
    radius,core,width,R=10,6,12,48
    r=np.arange(1,R+1,dtype=float)
    v=r*r
    conductance=r[:-1]*r[1:]
    z,w=leggauss(order)
    # Split at integral radii: all source and light-front breakpoints
    # lie there for integer sample times.
    y=(np.arange(radius)[:,None]+(1+z)/2).ravel()
    wt=np.tile(w/2,radius)
    basis=np.maximum(1-abs(r[:,None]-y),0)
    shape=np.maximum(1-(y/core)**2,0)
    radial=amp*eps*shape**3
    tangential=radial-3*amp*eps*(y/core)**2*shape**2
    S=radial+2*tangential
    assert np.max(abs(radial))<=eps and np.max(abs(tangential))<=eps
    assert abs(wt@(y*y*S))<1e-17
    def project(f):
        return r*(basis@(wt*y*f))
    base=project(eps*np.ones_like(y))
    perturb=project(S)
    mass=eps*radius**3/3
    assert np.isclose(base.sum(),mass,atol=1e-16,rtol=0)
    assert abs(perturb.sum())<1e-16
    U0=np.where(r<=radius,eps*(radius**2/2-r**2/6),mass/r)
    assert np.allclose(-conductance*np.diff(U0),np.cumsum(base)[:-1],atol=1e-16,rtol=0)
    def primitive(t):
        a=np.clip(t,0,width)
        return .5*a-width/(4*np.pi)*np.sin(2*np.pi*a/width)
    lo=abs(r[:,None]-y)
    hi=r[:,None]+y
    def wave(t):
        return ((primitive(t-lo)-primitive(t-hi))@(wt*y*S))/(2*r)
    P=p0*np.ones(R)
    records=0.
    supply=0.
    rows=[]
    margin=np.min(-np.diff(U0))
    H=[]
    stocks=[]
    for tick in range(steps):
        wave_now=wave(tick) if tick<=R+width+core else np.zeros(R)
        H.append(wave_now)
        U=U0+wave_now
        x=np.log(P/p0)
        stocks.append(P.copy())
        # Sample at tick start. The hat projection has support at most one
        # radial step away, and only affects stock at the end of this tick.
        d=base+perturb*(np.sin(np.pi*tick/width)**2 if tick<width else 0.)
        assert d.min()>-1e-17
        dU=np.diff(U)
        J=conductance*(dU-np.diff(x))
        # An infinite exterior continued by its static harmonic solution
        # plus outgoing retarded field. Use a maintained stock at R+1.
        # The exterior wave must also be sampled there.
        rb=R+1
        ub=mass/rb+((primitive(tick-abs(rb-y))-primitive(tick-rb-y))@(wt*y*S))/(2*rb)
        jb=R*rb*(ub-U[-1]+x[-1])
        dU=np.r_[dU,ub-U[-1]]
        all_J=np.r_[J,jb]
        against=(all_J*dU<=0)
        margin=min(margin,mass/(R*(R+1)))
        rows.append([tick,max(abs(wave_now)),np.max(abs(x)),min(-dU),
                     min(-all_J/np.r_[conductance,R*rb]),sum(against),max(abs(all_J*dU)*(against))])
        P+=(-np.diff(np.r_[0,J,jb])-d)/v
        records+=d.sum()
        supply-=jb
        assert min(P)>2 and np.all(d>=0)
        assert abs(v@(P-p0)+records-supply)<1e-8
    rows=np.array(rows)
    H=np.array(H)
    ahead=np.arange(steps)[:,None]<=r[None,:]-core
    assert np.max(abs(H[ahead]))<1e-17
    assert np.max(abs(np.array(stocks)[ahead]-p0))<1e-12
    assert max(abs(h1-h2) for h1,h2 in zip(10*H[:-10,9],20*H[10:,19]))<1e-16
    # After the wave leaves, the variable-stock update is averaging.
    # The maximal remaining log deviation bounds all future ones.
    end=R+1+core+width+1
    assert 2*rows[end,2]<margin
    assert np.min(P)>2
    return rows,H,mass,margin,records,supply

if __name__=='__main__':
    a,h,m,margin,R,B=run()
    q,k,*_=run(order=32)
    assert np.max(abs(h-k))<1e-16
    assert not np.any(a[:,5])
    print('exterior r*U, minimum steady edge gradient, R, supplied, stock change')
    print(m,margin,R,B,B-R)
    print('max quadrature difference',np.max(abs(h-k)))
    print('minimum edge margin, peak |log stock ratio to reference|, simple bound',min(a[:,3]),max(a[:,2]),min(a[:,3])-2*max(a[:,2]))
    print('tick, max |wave|, max |log(P/P0)|, min inward field step, min inward J/g')
    for row in a[[0,4,8,12,18,24,36,48,67,120,239]]:
        print(int(row[0]),*(f'{y:.8g}' for y in row[1:5]))
    for i in (10,20,30,40):
        wave=h[:,i-1]
        print('radius, first nonzero tick, peak of r*deltaU',i,
              np.where(abs(wave)>1e-16)[0][0],i*max(abs(wave)))
    for amp in (.01,.12,.25,.5):
        z,*_=run(amp=amp)
        print('radial pressure factor, opposed edge-ticks',amp,int(z[:,5].sum()))
