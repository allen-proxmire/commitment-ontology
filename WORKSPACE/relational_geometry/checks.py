"""Desk checks: Lorentz orbit volume, Wilson photon threshold.
No physical rule or fit changed. Requires mpmath."""
import mpmath as mp
mp.mp.dps = 65
r = mp.mpf('0.5')
print("Unit future hyperboloid shell volume V(eta)=pi*(sinh(2eta)-2eta)")
for eta in [1,2,4,8]:
    v=mp.pi*(mp.sinh(2*eta)-2*eta)
    print(eta, mp.nstr(v,12))
print("\nWilson r=1/2; straight photon; unadjusted electron (speed excess kept)")
print("direction C_asymptotic, x_small; exact collinear C and x at given dimensionless m")
for d in [1,2,3]:
    A = mp.mpf(1)/(6*d)-r*r/8
    z = (r/2+mp.sqrt(6*A))/A
    y = 1/(mp.sqrt(6*A)*z)
    x0 = (1-mp.sqrt(1-4*y))/2
    C0=mp.sqrt(z)
    assert 0 < y < mp.mpf('0.25')
    print(d,mp.nstr(C0,14),mp.nstr(x0,14))
    def E(p,m):
        return mp.sqrt(d*mp.sin(p/mp.sqrt(d))**2+
                      (m+r*d*(1-mp.cos(p/mp.sqrt(d))))**2)
    for m in [mp.mpf('1e-4'),mp.mpf('1e-8'),mp.mpf('1e-12'),mp.mpf('1e-20')]:
        def f(C,x):
            k=C*mp.sqrt(m)
            return (E(x*k,m)+E((1-x)*k,m)-k)/m**mp.mpf('1.5')
        def df(C,x): return mp.diff(lambda v:f(C,v),x)
        c,x=mp.findroot([f,df],(C0,x0),tol=mp.mpf('1e-24'))
        assert abs(f(c,x)) < mp.mpf('1e-20')
        assert mp.diff(lambda v:f(c,v),x,2)>0
        print('  m=',mp.nstr(m,2),'C=',mp.nstr(c,14),'x=',mp.nstr(x,14),
              'relative_C_error=',mp.nstr(c/C0-1,6))
