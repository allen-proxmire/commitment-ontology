"""Conditional test. Treat seven progress bins as coherent modes."""
import numpy as np
from neighbours import trial

def distance(a,b):return np.abs(np.linalg.eigvalsh(a-b)).sum()/2

def projector(x):return np.outer(x,x.conj())

def translate(port,stall):
    return np.roll(np.eye(7),[2,-2,1][port+stall],axis=0)

def marker(x,p,latency=(0,1)):
    states=[]
    for port in latency:
        states.append(sum(v*projector(translate(port,j)@x) for j,v in enumerate([1-p,p])))
    return states

def coherent(x,p,latency=(0,1)):
    # Keep both the source paths and timing alternatives. Reverse before projection.
    v=np.zeros((2,2,7),complex)
    for i in range(2):
        for j,u in enumerate([1-p,p]):
            v[i,j]=np.sqrt(u/2)*translate(latency[i],j)@x
    rho=v.reshape(2,-1)@v.reshape(2,-1).conj().T
    assert np.isclose(np.trace(rho),1)
    for i in range(2):
        row=v[i].T
        assert np.allclose(2*row@row.conj().T,marker(x,p,latency)[i])
        for j in range(2):v[i,j]=translate(latency[i],j).T@v[i,j]
    rev=v.reshape(2,-1)@v.reshape(2,-1).conj().T
    assert np.allclose(rev,.5)
    return abs(2*rho[0,1])

if __name__=='__main__':
    E=np.eye(7)
    for i in range(2):
        for j in range(2):
            assert np.argmax(translate(i,j)@E[2])==trial(i,stall=j)[4][0]
    for name,x in [('sharp',E[2]),('spread',(E[2]+E[5])/np.sqrt(2)),('uniform',np.ones(7)/np.sqrt(7))]:
        for p in [0,.25,.5]:
            a,b=marker(x,p)
            assert np.isclose(distance(*marker(x,p,(0,0))),0)
            vis=coherent(x,p)
            D=distance(a,b)
            assert D*D+vis*vis<=1+1e-12
            if name=='sharp':assert np.isclose((1+D)/2,(1+max(p,1-p))/2)
            print('preparation, stall probability, optimal later success, remaining contrast, inverse contrast',
                  name,p,round(float((1+D)/2),7),round(float(vis),7),1)
