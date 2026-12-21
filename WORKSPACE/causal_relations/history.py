"""Threshold-controlled release and exact logarithmic stock accounting."""
import numpy as np
from scipy.fft import dstn,idstn
from scipy.ndimage import laplace
from emitter import emit

def race(seed=19,threshold=50):
    # Two distinct co-located channels. Only the first completion releases
    # the store. Each leg counts one new recipient via its own light.
    rng=np.random.default_rng(seed)
    clocks=np.cumsum(rng.exponential(1/.01,(2,threshold)),axis=1)
    return clocks, np.argmin(clocks[:,-1])

def run(P0=8.,strength=1e-4,ticks=21,c=24,axis=0,release=True,reserve=5.,parts=1):
    n=2*c+1
    rest=emit(0,c)[2]*2*(1+reserve)
    k=2-2*np.cos(np.pi*np.arange(1,n+1)/(n+1))
    eig=k[:,None,None]+k[None,:,None]+k[None,None,:]
    U=idstn(dstn(strength*rest,type=1,norm='ortho')/eig,type=1,norm='ortho')
    def L(a):
        return -laplace(a,mode='constant',cval=0)
    assert abs(L(U)-strength*rest).max()<1e-15
    old=U.copy()
    P=0*U+P0
    R=0*U
    total_in=0.
    ext=0.
    worst=(0.,)
    witness=None
    log=[]
    for t in range(ticks):
        rho,j,s=emit(t,c).swapaxes(axis+1,1)
        d=strength*(rest+rho+s) if release else strength*rest
        assert d.min()>=0
        if release:
            assert abs(d.sum()/strength-reserve-(1.5 if t==0 else 2))<1e-11
        if np.min(U)<-1e-15:
            raise ValueError(t,U.min()/strength)
        Y=U-np.log(P/P0)
        if axis==0 and release and P0==8 and strength==1.e-4 and parts==1 and c==24 and reserve==5.:
            log.append((t,(U[c,c,c]-U[c-1,c,c])/strength,(Y[c,c,c]-Y[c-1,c,c])/strength))
        for a in range(3):
            du,dj=np.diff(U,axis=a),np.diff(Y,axis=a)
            # Exclude outer two layers.
            mask=np.s_[2:-2,2:-2,2:-2]
            score=np.where(du*dj<0,np.minimum(abs(du),abs(dj)),0)[mask]
            if score.max()>worst[0]:
                ix=tuple(np.array(np.unravel_index(score.argmax(),score.shape))+2)
                worst=(score.max(),t,a,tuple(int(z)-c for z in ix),du[ix],dj[ix])
                if witness is None and score.max()>1e-8*strength:
                    witness=worst
        for _ in range(parts):
            inflow=L(U-np.log(P/P0))
            total_in+=inflow.sum()/parts
            P+=(inflow-d)/parts
        R+=d
        ext=max(ext,abs((P-P0).sum()+R.sum()-total_in))
        old,U=U,2*U-old+(-L(U)+d)/3
        assert P.min()>0
        if U.min()<-1e-15:
            raise ValueError(t+1,U.min()/strength)
    assert ext<1e-8
    return worst,witness,ext,R.sum(),log

if __name__=='__main__':
    times,axis=race()
    print('threshold 50, final contact times, chosen axis',*np.round(times[:,-1],5),axis)
    for p,s in [(8,1.e-4),(16,1.e-4),(8,1.e-6)]:
        res,first,err,total,log=run(p,s,axis=axis)
        assert first and res[0]>0
        assert abs(total-146.5*s)<1.e-12
        if log:
            print('tick, step and flow / scale on x=-1 to 0')
            for t,u,j in log[:7]:
                print(t,round(u,9),round(j,9))
        print('stock, scale, ledger error, retained',p,s,f'{err:.3g}',f'{total:.8g}')
        for desc,point in [('first',first),('largest',res)]:
            if point:
                print(desc,'t, axis, position, step and flow / scale',*point[1:4],*np.round(np.array(point[4:])/s,10))
    held=run(release=False)[0]
    assert held[0]==0
    print('held control',held)
    for options in (dict(axis=1),dict(parts=8,ticks=8),dict(parts=32,ticks=8),
                    dict(c=32,ticks=8),dict(reserve=1.,ticks=7)):
        best=run(**options)[0]
        assert best[0]>1.e-7
        print('control',options,'peak, tick and axis',f'{best[0]:.9g}',*best[1:3])
    for reserve in (0.,1.,2.):
        # Stop on the first negative lapse potential. Keep the failure.
        try:
            run(reserve=reserve)
        except ValueError as bad:
            assert bad.args[0]=={0.:2,1.:8,2.:15}[reserve]
            print('residual energy, first negative U tick, Umin/scale',reserve,bad.args[0],round(bad.args[1],8))
