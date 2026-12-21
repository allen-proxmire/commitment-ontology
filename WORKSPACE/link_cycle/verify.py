"""Compare to analytic constant pull, refine integration and quantify the floor."""
from pull import trace,grid,force,work
from asymmetric import advance,start

def check():
    print('constant pull: 100 contacts, largest time and peak errors across seven original controls')
    worst=0.
    for args in list(grid().values())[:7]:
        a=args
        ends,rays=start(**a)
        t=0.; peak=1.; K=0
        for i in range(100):
            dt,_,mx,*_=advance(ends,rays,2.)
            t+=dt; peak=max(peak,mx); K+=1
        assert K==100
        r,_=trace(a,K,tol=5.e-13,constant=True)
        assert r[1]==K and r[0]=='limit'
        worst=max(worst,abs(t-r[2]),abs(peak-r[4]),r[-1])
        print(K)
    print('worst',worst)
    assert worst<2.e-7
    print('changing pull, event times to floor or 100 events, change in stop time and extremes on refinement')
    for name,args in grid().items():
        a,_=trace(args,100)
        b,_=trace(args,100,tol=5.e-13)
        diff=max(abs(a[k]-b[k]) for k in (2,3,4))
        print(name,a[0],a[1],f'{diff:.4g}')
        assert a[:2]==b[:2] and diff<2.e-6
    print('two-body work potential check')
    for L in (1.001,1.05,1.1,1.3,3.):
        d=(work(L+1e-6)-work(L-1e-6))/2e-6
        assert abs(d-force(L))<1e-8
    print('pass')
if __name__=='__main__':check()
