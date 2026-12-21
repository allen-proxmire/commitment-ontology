"""Exact axial reduction of the recorded linear tensor update. One tick = one hop."""
import numpy as np

def run(amplitude=.45,p0=8.,rho=1.e-5,n=9,steps=1200):
    # T00 fixed, Tyy changes, no y dependence. T0i=0.
    # 00 and yy trace-reversed fields below are scaled by 1/4.
    i=n//2
    k=np.arange(1,n+1)
    base=rho*k*(n+1-k)/2
    L=2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
    assert np.allclose(L@base,rho)
    P=np.full(n,p0)
    R=np.zeros(n)
    export=0.
    last=np.zeros(n)
    y=np.zeros(n)
    rows=[]
    earliest=np.full(n,-1)
    worst=0
    for t in range(steps):
        stress=np.zeros(n)
        # The second excitation cancels the reflected wave in this pinned box.
        if t in (0,2*(n+1)):
            stress[i]=amplitude*rho*(1 if t==0 else -1)
        d=rho+stress
        U=base+y
        x=np.log(P/p0)
        du=np.diff(np.r_[0,U,0])
        j=np.diff(np.r_[0,U-x,0])
        early=(abs(y)>rho*1.e-8)&(earliest==-1)
        earliest[early]=t
        fail=(du*j<0)&(abs(du)>rho*1.e-8)&(abs(j)>rho*1.e-8)
        worst=max(worst,np.where(fail,abs(j),0).max()/rho)
        rows.append([t,du[i+1]/rho,j[i+1]/rho,x[i]/rho,x[i+1]/rho,
                     np.max(abs(y))/rho,np.max(abs(P-p0))/rho])
        R+=d
        export+=j[-1]-j[0]
        P=P-np.diff(j)-d
        assert np.min(P)>0 and np.min(d)>0
        assert abs(P.sum()+R.sum()+export-n*p0)<2e-10
        last,y=y,2*y-L@y-last+stress
    assert np.array_equal(earliest,abs(np.arange(n)-i)+1)
    assert max(abs(y))<rho*1e-7
    return np.array(rows),worst

if __name__=='__main__':
    a,worst=run()
    print('tick, dU, J, x_center, x_right, max abs wave, max stock deviation (all but tick / rho)')
    print(np.round(a[[0,1,2,3,4,5,20,21,22,100,1199]],9))
    assert a[2,1]<0<a[2,2]
    print('amplitude, max wrong-way magnitude/rho, tick 2 edge dU/rho and J/rho')
    for b in (.1,.25,.375,.4,.45,.55):
        z,w=run(b)
        print(b,round(w,8),*np.round(z[2,1:3],8))
    for p in (8.,16.,32.,64.):
        b=.5/(1+1/p)
        z,w=run(b,p,rho=1e-6,steps=80)
        assert z[2,1]<0<z[2,2]
    print('Finite support, stock balance, and tick 2 tests passed.')
