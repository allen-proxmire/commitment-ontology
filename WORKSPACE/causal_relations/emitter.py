"""Two opposite null packets versus the same packets on a rotated axis.
Integer-time density and diagonal stress, link momentum at half ticks.
"""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'p4_matter'))
from curvature import advance, minus, plus, D

def emit(t,c):
    # Difference from a resting emitter which retains the energy.
    e=np.zeros((2*c+1,)*3)
    e[c,c,c]=.5
    right=np.roll(e,t,0)
    left=np.roll(e,-t,0)
    rho=right+left-2*e
    j=right-np.roll(left,-1,0)
    stress=(right+left)*(1 if t else .5)
    return np.stack([rho,j,stress])

def experiment(m=8,r=.25,graph=False,local=False,clip=False):
    c=m+(6 if not clip else 12)
    f=0*emit(0,c)
    old=f.copy()
    prev=f.copy()
    out=[]
    lengths=[]
    if clip:
        x,y,z=np.ogrid[-c:c+1,-c:c+1,-c:c+1]
        site=x*x+y*y+z*z
        link=(x+.5)**2+y*y+z*z
        residuals=[]
    xi=np.zeros_like(f)
    clock=np.zeros_like(f[0])
    point=(c+m,)*3
    far=(c+m+1,c+m,c+m)
    def arm(a):
        return np.array([a[point],a[far]])
    lag=now=np.zeros((2,2))
    def update(x):
        if graph:
            return 2*x+sum(D(x,i) for i in range(3))/3
        return advance(x,r)
    for t in range(m+4 if not clip else m+9):
        src=emit(t,c)
        rho,j,s=src
        assert np.max(abs(emit(t+1,c)[0]-rho+minus(j,0)))==0
        assert np.max(abs(j-prev[1]+plus(s,0)))==0
        assert np.min(rho+emit(0,c)[2]*2)>=0
        assert rho.sum()==0 and j.sum()==0
        # f[1] is the response to contravariant momentum, h0x=-f[1].
        new=np.stack([update(x) for x in f])-old+src*(1/3 if graph else 1.)
        assert np.max(abs(new[0]-f[0]+minus(f[1],0)))<1e-11
        assert np.max(abs(f[1]-old[1]+plus(f[2],0)))<1e-11
        if clip:
            # Mask differences outside the emitter's light cone on output.
            w0=new[0]*(site<=(t+1)**2)-f[0]*(site<=t*t)+minus(f[1]*(link<=(t+.5)**2),0)
            w1=f[1]*(link<=(t+.5)**2)-old[1]*(link<=(t-.5)**2)+plus(f[2]*(site<=t*t),0)
            a=slice(c+m-1,c+m+2)
            residuals.append([t,abs(w0[a,a,a]).max(),abs(w1[a,a,a]).max()])
        h00=.5*(f[0]+f[2])
        hdd=new-2*f+old
        rx=-minus(f[1]-old[1],0)-.5*(D(h00,0)+.5*(hdd[0]+hdd[2]))
        ry=-.5*(D(h00,1)+.5*(hdd[0]-hdd[2]))
        p=point
        # Check synchronous gauge from direct transformation and curvature.
        hxx=h00+2*minus(xi[0],0)
        hyy=.5*(f[0]-f[2])+2*minus(xi[1],1)
        twin=lambda x: x.swapaxes(0,1)
        actual=np.array([arm(hxx),arm(twin(hyy))])
        assert np.max(abs(actual-now))<1e-12
        lengths.append(now.copy())
        lag,now=now,2*now-lag-2*np.array([arm(rx),arm(twin(ry))])
        clock-=h00/2
        for i in range(3):
            xi[i]-=plus(clock,i)
        xi[0]+=f[1]
        # At the diagonal, observing an x arm after a y burst is equivalent
        # to observing the y arm after the x burst.
        out.append((t,h00[p],rx[p],ry[p],rx[p]-ry[p]))
        old,f,prev=f,new,src
    if clip:
        return np.array(residuals)
    if graph:
        assert not np.any(lengths)
    else:
        assert abs(out[m][-1]+.25*((1-1.5*r)/4)**m)<1e-18
    if local:
        return np.array(lengths)
    return np.array(out)

if __name__=='__main__':
    for r in (.1,.25,.45):
        print('r',r,'t, h00, R0x0x, R0y0y, axis contrast at (8,8,8)')
        for t,*row in experiment(r=r)[7:]:
            print(int(t),*(f'{x:+.10e}' for x in row))
    print('matched graph response through t=11',np.max(abs(experiment(graph=True)[:,1:])))
    residual=experiment(clip=True)
    print('clipped trace-reversed constraint maxima in detector patch',*np.max(residual[:,1:],axis=0))
    assert residual[:,1:].max()>1.e-4
