"""Screen local count readers and check whether totals encode visit history."""
from pathlib import Path
from fractions import Fraction
from subprocess import run
from tempfile import TemporaryDirectory
from collections import defaultdict
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_passage'))
from stream import kernel,relay

def witness():
    def replay(seq):
        s=[3,4,7];visits=0;paid=np.zeros(3,int);states=[tuple(s)]
        for i,j in seq:
            visits+=s==[3,4,7]
            old=s[:];s[i]-=1;s[j]+=1
            assert relay(old,[(i,j)])[0]==s
            paid+=[9,18,9];paid[i]-=1;paid[j]-=2
            states.append(tuple(s))
        assert s==[3,4,7]
        return visits+1,tuple(map(int,paid)),states
    a,b,c,d=(0,1),(1,0),(2,1),(1,2)
    first=replay([a,b,c,d]);second=replay([a,c,b,d])
    assert first[1]==second[1] and (first[0],second[0])==(3,2)
    for j,paid,states in (first,second):
        # Right place has bases 11 and 13. First three visits need one digit.
        u=Fraction(j,11); v=Fraction(j,13);x=1+30*u
        send=u<Fraction(1,2) and x<7 and x*v<=1
        assert send==(j==2)
        print('visits, local charges, right sends, history',j,paid,send,states)

def read_data(lines):
    states,P,*_=kernel()
    A=P.T-np.eye(78);A[-1]=1
    pi=np.linalg.solve(A,np.eye(78)[-1])
    assert min(pi)>0 and max(abs(pi@P-pi))<1.e-12
    currents=np.stack((states[:,None,0]-states[None,:,0],
                       states[None,:,2]-states[:,None,2]),axis=-1)
    J=np.log(states[:,:-1]/states[:,1:])/30
    assert np.allclose((P[:,:,None]*currents).sum(1),J)
    groups=defaultdict(list)
    print('mode degree bits offset decisions states flow_error occupancy_TV frozen_rate next_given_offer live_repeat_residual trips screen')
    for line in lines:
        if line.startswith('T '):continue
        name,*raw=line.split()
        power,b,offset,T,fire,double,last,trips,opp,again,*rest=map(int,raw)
        after=np.array(rest[:13])
        C=np.array(rest[13:]).reshape(78,78)
        visits=C.sum(1)
        assert C.sum()==T and 10*T<=trips<=12*T and after.sum()==opp
        F=(C[:,:,None]*currents).sum(1)
        err=abs(F-visits[:,None]*J).sum()/(2*T)
        tv=abs(pi-visits/T).sum()/2
        fixed=double/(fire-last) if fire>last else np.nan
        target=np.log(8)/30
        delta=(again-after[1:]@np.log(np.arange(1,13))/30)/opp if opp else np.nan
        ok=bool(min(visits)>0 and err<.001 and tv<.02 and abs(fixed-target)<.005)
        groups[name,power,b,T].append(ok)
        print(name,power,b,offset,T,np.count_nonzero(visits),*np.round([err,tv,fire/T,fixed,delta],7),trips,int(ok))
    for T in (3000000,12000000):
      for key in ('chain','paid'):
        print('passing all three offsets',T,key,sorted(b for (m,d,b,t),out in groups.items() if t==T and m==key and d==3 and len(out)==3 and all(out)))
    print('passing with visits',sorted(b for (m,_,b,t),out in groups.items() if m=='visits' and all(out)))

def compile_data(folder):
    app=Path(folder)/'counts'
    run(['g++','-O3','-std=c++17','-Wall','-Wextra','-Werror','counts.cpp','-o',app],check=True)
    dest=Path(folder)/'counts.dat'
    with dest.open('w') as f:run([app],stdout=f,check=True)
    return dest

if __name__=='__main__':
    witness()
    with TemporaryDirectory() as folder:
        dest=compile_data(folder)
        with dest.open() as f:read_data(f)
        from window import live
        with dest.open() as f:live(f)
