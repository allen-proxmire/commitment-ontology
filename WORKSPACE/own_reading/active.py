"""Expected active rates in the two-stock random matching process."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'moving_clue'))
from crowd import green
import numpy as np
from math import pi,log
L=11
dist=np.array([0,1,2,4,8,16,32])
G=L*np.array([green((0,0,int(r)),80) for r in dist])
m=G/G[0]

def kernels(k,n):
    # Nonconstant time harmonics. Integrate the smooth cosine kernels.
    t=(np.arange(n)+.5)*pi/n
    x=np.cos(t)
    symbol=1-6/L+2/L*(x[:,None,None]+x[None,:,None]+x[None,None,:])
    mat=np.cos(np.outer(dist,t))
    result=[G]
    for j in range(1,k//2+1):
        v=(1/(1-np.exp(-2j*pi*j/k)*symbol)).mean((1,2))
        result.append(mat@v/n)
    return np.array(result+[result[k-j].conj() for j in range(k//2+1,k)])

def solve(H):
    b=H[:,0,None]-H**2/H[:,0,None]
    base=H[:,0].sum().real
    den=b.sum(axis=0)
    assert np.max(abs(den.imag))<1e-10 and (den.real[1:]>0).all()
    rate=(1-m[1:])/den.real[1:]
    a=1/G[0]-m[1:]*rate
    assert min(a)>0
    return 1/base,rate,a

def phase_check(H):
    # Real phase-to-phase system with k unknown A rates and one B pulse.
    k=len(H)
    f=np.fft.ifft(H,axis=0)
    assert abs(f.imag).max()<1e-10
    f=f.real
    base,rate,a=solve(H)
    for i in range(1,len(dist)):
        M=np.zeros((k+1,k+1))
        M[:k,:k]=f[(np.arange(k)[:,None]-np.arange(k))%k,0]
        M[:k,k]=f[:,i]
        M[k,:k]=f[(-np.arange(k))%k,i]
        M[k,k]=f[0,0]
        r=np.linalg.solve(M,np.ones(k+1))
        assert min(r)>0 and max(r)<=1
        assert abs(r[-1]/k-rate[i-1])<1e-10 and abs(r[:k].mean()-a[i-1])<1e-10
        assert abs(1/(f[0,0]*k)-base)<1e-10
        post=f[0:,0]*r[-1]+f[(np.arange(k)[:,None]-np.arange(k))%k,i]@r[:k]
        assert np.all((post>=0)&(post<=1+1e-10))

if __name__=='__main__':
    for x in range(6):
        for h in [1,3]:
            z=x;stock=h;paid=0
            for _ in range(3):
                if z<3:z+=stock
                if z>=3 and stock>=2:z-=3;stock-=1;paid+=1
            assert stock==1 and paid==h-1 and 0<=z<6
    print('distance',*dist[1:])
    stat=-np.expm1(-log(3)*m[1:])
    print('static slowdown',*[round(float(z),8) for z in stat])
    print('passive slowdown',*[round(float(z),8) for z in 2*m[1:]/3])
    for k in (1,2,4,8,16,32):
        H=kernels(k,72)
        assert np.max(abs(H-kernels(k,56)))<1e-9
        phase_check(H)
        single,pair,source=solve(H)
        slow=1-pair/single
        if k==1:assert np.allclose(slow,m[1:]/(1+m[1:]))
        print('period, isolated renewals per round, fractional slowing',k,round(float(2*single),8),
              *[round(float(z),8) for z in slow])
        print('source fractional slowing',*[round(float(z),8) for z in 1-source*G[0]])
    print('weak ratio, active/static',round(1/log(3),9))
