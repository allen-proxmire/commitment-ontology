"""Close the outgoing leg of the rejoining receiver with a hard wall."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rejoining'))
from receiver import J, channels
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply

def evolve(L,n,left=152):
    e,V,_=channels(n,.01,1.)
    x=np.arange(-left,L+1)
    m=len(x)
    K=sp.diags([-J*np.ones(m-1),2*J+.02*(x>0),-J*np.ones(m-1)],[-1,0,1])
    H=(sp.kron(K,sp.eye(len(e)))+sp.kron(sp.eye(m),sp.diags(e))+
       sp.kron(sp.diags(1.*(x==0)),V)).tocsr()
    H.eliminate_zeros()
    assert abs(H-H.getH()).max()<1.e-10
    psi=np.zeros((m,len(e)),complex)
    psi[:,0]=np.exp(-.12**2*(x+60)**2+1j*x*np.pi/2)
    psi=psi.ravel()/np.linalg.norm(psi)
    ts=np.arange(0,2251,25)
    out=expm_multiply(-1j*H,psi,start=0,stop=ts[-1],num=len(ts))
    assert abs((abs(out)**2).sum(axis=1)-1).max()<2.e-9
    E=(out.conj()*(H@out.T).T).sum(axis=1)
    assert abs(E-2*J).max()<2.e-9
    p=(abs(out.reshape(len(ts),m,-1)[:,x>0])**2).sum(axis=(1,2))
    if L==12 and n==8:
        rev=expm_multiply((1j*ts[-1])*H,out[-1])
        assert np.linalg.norm(rev-psi)<1.e-8
    return ts,p
if __name__=='__main__':
    sizes=[12,24,48,96]
    curves=[]
    for L in sizes:
        ts,p=evolve(L,8)
        curves.append(p)
        ref=evolve(L,5)[1]
        assert abs(ref-p).max()<1.e-6
    assert abs(evolve(12,8,180)[1]-curves[0]).max()<1.e-8
    print('time',*['wall_'+str(L) for L in sizes])
    for row in zip(ts,*curves):
        print(row[0],*['%.7f'%z for z in row[1:]])
