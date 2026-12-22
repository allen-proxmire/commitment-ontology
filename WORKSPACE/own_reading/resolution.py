"""Receiver-only sensitivity to fractional payment times and retained excess."""
from fractions import Fraction as F

def attempt(x,low,n):
    want=108-x-3*low
    assert want>0
    dt=want/7
    if n:
        dt=F(-(-dt*n//1),n)
    return low+dt,7*dt-want

if __name__=='__main__':
    for n in [1,2,4,7,8,64,1024,None]:
        first=[attempt(F(2),low,n) for low in [32,33]]
        after=[attempt(x,33,n) for _,x in first]
        print('subdivisions, first completion times, leftovers, next elapsed times from each completion',
              n,*[str(q) for pair in [first,after] for j in ([0,1] if pair is first else [0]) for q in (pair[0][j],pair[1][j])])
        if n:
            assert all(0<=x<F(7,n) for _,x in first)
            assert abs(after[0][0]-after[1][0])<=F(1,n)
        else:
            assert first[0][0]!=first[1][0] and after[0]==after[1]
        if n==1:assert after[0][0]==34 and after[1][0]==35
