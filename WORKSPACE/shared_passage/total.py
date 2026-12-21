"""Measure the consequences of reading history in a place or on a chain."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from subprocess import run,check_output
from math import isqrt,log
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_passage'))
from stream import kernel

def analyze(lines):
    states,P,*_=kernel()
    B=P.T-np.eye(78);B[-1]=1
    pi=np.linalg.solve(B,np.eye(78)[-1])
    assert min(pi)>0 and np.max(abs(pi@P-pi))<1e-12
    J=np.log(states[:,:-1]/states[:,1:])/30
    current=np.stack((states[:,None,0]-states[None,:,0],states[None,:,2]-states[:,None,2]),axis=-1)
    assert np.allclose((P[:,:,None]*current).sum(1),J)
    ref=log(8)/30
    groups={}
    print('mode offset seen err tv first second third fourth fifth triplet_denominator trips turns renewals record pass')
    for line in lines:
        case,*row=line.split()
        offset,N,trips,turns,repeats,gross,*v=map(int,row)
        lengths=np.array(v[:6]);C=np.array(v[6:]).reshape((78,78))
        visits=C.sum(1)
        assert visits.sum()==N and np.all(np.diff(lengths)<=0) and lengths[0]==N
        assert gross==3*trips+turns+repeats
        F=(current*C[:,:,None]).sum(1)
        err=abs(F-visits[:,None]*J).sum()/(2*N)
        tv=abs(pi-visits/N).sum()/2
        cond=np.divide(lengths[1:],lengths[:-1],out=np.zeros(5),where=lengths[:-1]>0)
        ok=bool(min(visits)>0 and err<.001 and tv<.02 and lengths[2]>0
                and abs(cond[1]-ref)<.005 and abs(cond[2]-ref)<.01)
        groups.setdefault(case,[]).append([err,tv,cond[1],cond[2],ok])
        print(case,offset,np.count_nonzero(visits),*np.round([err,tv,*cond],8),
              lengths[2],trips,turns,repeats,gross,int(ok))
    print('summary, worst flow error, worst TV, range second, range third, passes')
    for case,group in groups.items():
        e,t,d,h,passes=np.array(group).T
        print(case,*np.round([max(e),max(t),min(d),max(d),min(h),max(h)],8),int(sum(passes)))

if __name__=='__main__':
    with TemporaryDirectory() as folder:
        prog=Path(folder)/'sim'
        run(['g++','-O3','-Wall','-Wextra','-Werror','-std=c++17','total.cpp','-o',prog],check=True)
        analyze(check_output([prog],text=True).splitlines())
