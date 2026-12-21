"""A compact divergence-free stress increment and staggered spatial curvature.
Source at t=0 drives the t=1 field. No prior perturbation.
"""
import numpy as np

def plus(x,i):
    return np.roll(x,-1,i)-x


def minus(x,i):
    return x-np.roll(x,1,i)


def D(x,i):
    return minus(plus(x,i),i)


def C(x,i):
    return .5*(np.roll(x,1,i)+np.roll(x,-1,i))


def advance(f,r):
    cx,cy,cz=[C(f,i) for i in range(3)]
    xy=C(cx,1)
    return 2*((1-1.5*r)*C(xy,2)+.5*r*(xy+C(cy,2)+C(cx,2)+cx+cy+cz)-1.5*r*f)


def curvature(xx,yy,xy):
    return minus(minus(xy,0),1)-.5*(D(xx,1)+D(yy,0))


def source(f):
    return D(f,1),D(f,0),-plus(plus(f,0),1)


def read(f):
    # Trace reversal of spatial metric. Only bar xx, yy, xy are driven.
    xx,yy,xy=source(f)
    tr=.5*(xx+yy)
    return curvature(xx-tr,yy-tr,xy)


def test(r,m=8):
    c=m+5
    shape=(2*c+1,)*3
    f=np.zeros(shape)
    f[c,c,c]=1.
    xx,yy,xy=source(f)
    assert not np.any(plus(xx,0)+minus(xy,1))
    assert not np.any(plus(yy,1)+minus(xy,0))
    rng=np.random.default_rng(67)
    a,b=rng.normal(size=(2,*shape))
    assert abs(curvature(2*minus(a,0),2*minus(b,1),plus(a,1)+plus(b,0))).max()<1e-12
    # Directly evolve all three components, also check the commuting shortcut.
    old=np.zeros(shape)
    prev=np.zeros((3,*shape))
    g=np.stack([xx,yy,xy])
    values=[]
    # Mixed time-space curvature, same staggered differences.
    u,v=rng.normal(size=(2,5,5,5,5))
    assert abs(curvature(2*minus(u,0),2*minus(v,1),plus(u,1)+plus(v,0))).max()<1e-12
    for t in range(1,m+1):
        old,f=f,advance(f,r)-old
        prev,g=g,np.stack([advance(x,r) for x in g])-prev
        tr=.5*(g[0]+g[1])
        R=curvature(g[0]-tr,g[1]-tr,g[2])
        assert np.max(abs(read(f)-R))<1e-11
        assert np.max(abs(plus(g[0],0)+minus(g[2],1)))<1e-11
        if t<m:
            assert R[c+m,c+m,c+m]==0
        dist=t*np.sqrt(3)-2
        if dist>t+1:
            z=R[c+t,c+t,c+t]
            # h00=tr, hzz=-tr, h0z=0. Need the next tick for Dtt.
            electric=.5*(advance(tr,r)-2*tr-D(tr,2))
            future=np.stack([advance(x,r) for x in g])-prev
            dtt=.5*(future[0]+future[1]+prev[0]+prev[1])-2*tr
            assert abs(.5*(dtt-D(tr,2))-electric).max()<1e-11
            values.append([t+1,dist,z,electric[c+t,c+t,c+t]])
    return np.array(values)


if __name__=='__main__':
    for r in (.1,.25,.45):
        print('r',r,'tick, minimum distance bound, Rxyxy and R0z0z per pulse')
        v=test(r)
        assert np.max(abs(v[:,2]))>1e-8
        assert abs(v[-1,3])>1e-10 and v[-1,1]>v[-1,0]+2
        for t,d,y,electric in v:
            print(int(t),round(d,5),f'{y:+.10e}', f'{electric:+.10e}')
