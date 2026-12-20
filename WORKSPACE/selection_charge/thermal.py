"""Independent charged bands added to the previous normalized determinant."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'possibility_detector'))
from twist import momenta,logs
import numpy as np
from numpy.polynomial.legendre import leggauss

def repaired(k,n=3,beta=6,grid=256,nodes=96):
    s,w=momenta(n,k)
    omega=np.hypot(s,w)
    assert (omega<omega.min()+1e-8).sum()==1 and w[omega.argmin()]>0
    theta=np.arange(grid)*2*np.pi/grid
    x,h=leggauss(nodes)
    t=np.pi*(x+1)/4
    def ell(E):
        r=np.exp(-beta*E)
        return np.log1p(-4*r[...,None]/(1+r[...,None])**2*np.sin(theta/2)**2)
    add=ell(omega).sum(axis=0)
    heavy=np.hypot(omega[:,None],w[:,None]*np.tan(t))
    base=2*ell(s[w<0]).sum(axis=0)-add+np.sign(w)@(ell(heavy) * h[None,:,None]/2).sum(axis=1)
    assert abs(base[grid//2]-logs(n,k,beta,nodes=nodes).sum())<1e-12
    out=[]
    for count in range(4):
        lr=base+count*add
        weights=np.fft.fft(np.expm1(lr)).real/grid
        weights[0]+=1
        assert abs(weights.sum()-1)<1e-12
        out.append([lr[grid//2],*weights[1:9]])
    return np.array(out)

if __name__=='__main__':
    for kind in 'CQ':
        for beta in (6,12):
            x=repaired(kind,beta=beta)
            y=repaired(kind,beta=beta,grid=512,nodes=144)
            print(kind,beta,'added copies, log R(pi), Fourier weights 1 through 8')
            for j,row in enumerate(x):
                print(j,*['%.8g'%v for v in row])
            print('max change %.3g'%np.max(abs(x-y)))
            assert np.max(abs(x-y))<1e-12
            assert x[1,0]<0 and x[1,1]>0
            if beta==12:
                for copies in range(4):
                    assert x[copies,copies+1]<-1.e-14
                    assert np.all(x[copies,1:copies+1]>0)
