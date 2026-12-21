"""Measure the consequences of reading history in a place or on a chain."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from subprocess import run,check_output
from math import isqrt,log
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_passage'))
from stream import kernel

def offer(age):
    q=2**48
    u,v=[isqrt(p*q*q)*(age+1)**3%q for p in (2,3)]
    x=q+30*u
    return int(2*u<q and x<8*q and x*v<=q*q)

def witness():
    ages=[0,1,2];seen=[]
    for t in range(12):
        seen.append(ages[0]);k=t%2
        ages[k],ages[k+1]=ages[k+1],ages[k]
        ages=[a+1 for a in ages]
    assert seen[3]==seen[5] and seen[9]==seen[11]
    print("left chain input for near case",*seen)
    # Exchange older and younger
    # resident chains, keeping current stock, site parameters and prior draw fixed.
    a=next(j for j in range(1,1000) if offer(j)!=offer(j+1))
    print('left stock 8, chain age, incoming age, offers before, after, place if unchanged',a,a+1,offer(a),offer(a+1),offer(a))
    for digits in (16,24,32,40,48,56):
        period=2**((digits+2)//3)
        assert period**3%(2**digits)==0
        print('precision bits, forced all-zero marks every',digits,period)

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
    print('motion reader precision offset states flow_err occupancy_TV p1 p2_given1 p3_given2 p4_given3 p5_given4 unequal_counts changed_actions trips repeats opportunities elapsed pass')
    baseline={}
    for line in lines:
        case,reader,*fields=line.split()
        prec,offset,N,elapsed,different,changed,trips,repeats,*v=map(int,fields)
        lengths=np.array(v[:6]);C=np.array(v[6:]).reshape((78,78))
        visits=C.sum(1)
        assert visits.sum()==N and min(lengths)>=0 and lengths[0]==N
        if case=='even' and reader=='place' and prec==48:baseline[offset]=C
        if case=='even' and reader=='chain':assert np.array_equal(baseline[offset],C) and different==0
        if case=="parked" and reader=="chain":parked=C
        if case=="parked" and reader=="chain_role":assert np.array_equal(parked,C)
        if case in ('aged','parked','near','on_repeat') and reader=='place':assert np.array_equal(baseline[offset],C)
        if case=='even':assert different==0
        F=(current*C[:,:,None]).sum(1)
        err=abs(F-visits[:,None]*J).sum()/(2*N)
        tv=abs(pi-visits/N).sum()/2
        cond=np.divide(lengths[1:],lengths[:-1],out=np.zeros(5),where=lengths[:-1]>0)
        ok=bool(min(visits)>0 and err<.001 and tv<.02 and lengths[1]>0 and abs(cond[1]-ref)<.005)
        groups.setdefault((case,reader,prec),[]).append((err,tv,cond[1],ok))
        print(case,reader,prec,offset,np.count_nonzero(visits),
              *np.round([err,tv,*cond,different/(3*N),changed/(3*N)],8),trips,repeats,N,elapsed,int(ok))
    print('summary: case, reader, bits, worst flow error, worst TV, limits of p2_given1, passes')
    for k,group in groups.items():
        e,t,d,passes=np.asarray(group).T
        print(*k,*np.round([max(e),max(t),min(d),max(d)],8),int(sum(passes)))

if __name__=='__main__':
    witness()
    with TemporaryDirectory() as folder:
        prog=Path(folder)/'sim'
        run(['g++','-O3','-Wall','-Wextra','-Werror','-std=c++17','motion.cpp','-o',prog],check=True)
        analyze(check_output([prog],text=True).splitlines())
