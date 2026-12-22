"""Candidate reversible flag on a distinct EM mode, then a C8 test."""
from stagger import visit
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'anonymous_returns'))
import live
from detector import np,prob,complete,rho
from math import cos,sin,pi
from itertools import permutations

def rotation(theta):
    return np.array([[cos(theta),-sin(theta)],[sin(theta),cos(theta)]])

def mode(p,theta):
    # Branch 0 is waiting, branch 1 has renewed. One photon in two modes.
    initial=np.kron([np.sqrt(1-p),np.sqrt(p)],[1.,0.])
    u=np.eye(4)
    u[2:,2:]=rotation(theta)
    out=u@initial
    assert np.linalg.norm(u.T@out-initial)<1e-12
    return float(out[3]**2)

if __name__=='__main__':
    for x in (.125,.375):
        queue=[]
        a=visit((x,.875,.625,.125),(.03,.27,.52,.88),probe=8.,queue=queue)
        fifo=int(4 in a[4][-1])
        orders=list(permutations(queue[4]))
        fair=sum(4 in w[:2] for w in orders)/len(orders)
        assert fair==2/3 and (sum(4 in w[:2] for w in orders)==4)
        print('x, fifth arrival prior to time 9, FIFO probe paid, uniform draw chance',
              x,a[4][0]<9,fifo,round(fair,9))
    assert np.linalg.norm(rho(81)+rho(171)-rho(82)-rho(172))<1e-12
    for theta in (0,pi/6,pi/4,pi/2):
        finish=complete(5100)
        gap=finish*(mode(1,theta)-mode(0,theta))
        assert abs(gap-finish*sin(theta)**2)<1e-12
        print('angle, FIFO completion difference, draw difference',round(theta*180/pi),round(gap,9),0)
        dates=[81,82,171,172]
        q=[finish*mode(prob(d),theta) for d in dates]
        assert abs(q[0]+q[2]-q[1]-q[3])<1e-12
        print('independent quantum control, 81 vs 82 difference, mixture gap',round(abs(q[0]-q[1]),10),0)
    for n in (10,50,100):
        print('N, completion given bright, after 5100',n,round(complete(5100,n),12))
    assert complete(5100,v=.25)==complete(5100,drive=50)==0
    print('coupling at boundary, or all later transfers drive supplied, eligible completions',0)
    from lottery import branches
    p,q=[float(branches((.875,.375,x,.875),2,3.4)[0]) for x in (.625,.875)]
    for theta in (pi/4,pi/2):
        r=[complete(5100)*mode(x,theta) for x in (p,q)]
        print('early lottery, angle, two completions and difference',round(theta*180/pi),
              *[round(v,9) for v in (*r,r[0]-r[1])])
