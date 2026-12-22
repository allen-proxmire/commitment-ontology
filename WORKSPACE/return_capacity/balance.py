"""Allow reversible on-site exchange between opposite sectors."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'memory_and_survival'))
from rotors import field,N,M,TH,Z,L,edge

def initial(f,eps):
    # Incoherent mixture. Column weights are in the arrays themselves.
    a=np.zeros((2,2*M,4),complex)
    a[0,:,:2]=np.sqrt(f)*Z
    a[1,:,2:]=np.sqrt(1-f)*Z
    return np.concatenate([(1-eps/np.pi)*TH,np.zeros(N),a.ravel()])


def unpack(y):
    return y[:N].real,y[N:2*N].real,y[2*N:].reshape(2,2*M,4)


def coupling(theta,psi,mu):
    a,ta=field(theta,psi[0])
    b,tb=field(-theta,psi[1])
    return np.array([a+mu*psi[1],b+mu*psi[0]]),ta-tb


def rhs(t,y,g,mu):
    theta,v,w=unpack(y)
    h,torque=coupling(theta,w,mu)
    s=np.sin(np.roll(theta,-1)-theta)
    force=s-np.roll(s,1)+g*torque
    if g==0 and np.array_equal(theta,TH):
        force.fill(0)  # exact sin(pi)=0 in the stationary control
    return np.concatenate([v,force,-1j*h.ravel()])


def run(f,eps,g,mu,tol=1e-10):
    y=initial(f,eps)
    times=np.arange(401)/20
    sol=solve_ivp(rhs,(0,times[-1]),y,method='DOP853',args=(g,mu),t_eval=times,
                  rtol=tol,atol=tol*.01,max_step=.15)
    assert sol.success
    data=[]
    for u in sol.y.T:
        theta,v,w=unpack(u)
        h,torque=coupling(theta,w,mu)
        grad=1-np.cos(theta-np.roll(theta,1))
        energy=v@v/2+grad.sum()+g*np.vdot(w,h).real/2
        gram=w.reshape(-1,4).conj().T@w.reshape(-1,4)
        assert np.allclose(gram,np.diag([f,f,1-f,1-f]),rtol=0,atol=1e-7)
        assert np.max(abs(L.conj().T@w))<1e-8
        mass=(abs(w.reshape(2,2,N,4,4))**2).sum(axis=(0,1,3,4))/2
        data.append([np.linalg.norm(w[0])**2/2,grad[[0,N//2]].sum()/4,
                     mass[[-1,0,N//2-1,N//2]].sum(),abs(torque).max(),energy])
    d=np.array(data)
    if eps==0 and g==0:
        assert np.max(abs(d[:,0]-(.5+(f-.5)*np.cos(2*mu*times))))<1e-7
    return d


def summary(d):
    close=abs(d[:,0]-.5)<=.02
    holding=(d[:,1]>=.5)&(d[:,2]>=.5)
    def first(a):
        return next((j/20 for j,u in enumerate(a) if u),None)
    return [first(close),first(~holding),round(float(close[200:].mean()),4),
            round(float((close&holding)[200:].mean()),4),
            round(float(abs(d[200:,0]-.5).max()),5),
            round(float(d[200:,2].min()),5),
            format(float(abs(d[:,4]-d[0,4]).max()),'.1e')]


if __name__=='__main__':
    print('f eps g mu first balance first loss late balanced late joint late peak imbalance late min site weight energy drift')
    for f,eps,g in [(.75,0,0),(.75,0,1),(.51,0,1),(.5,0,1),(.5,.01,1)]:
        for mu in (0,.1,.25,.5,1,2):
            d=run(f,eps,g,mu)
            print(f,eps,g,mu,*summary(d))
            if f==.75 and g==1 and mu in (.25,1,2):
                fine=run(f,eps,g,mu,1e-12)
                print('refinement',format(float(abs(fine-d).max()),'.2e'),*summary(fine))
                for j in (0,20,40,60,80,100,200,300,400):
                    print('sample',j/20,*np.round(fine[j,:4],6).tolist())
