"""Fixed-charge interference test using existing matter, photon and reference modes."""
import numpy as np
from numpy.linalg import norm
from scipy.optimize import brentq
from scipy.special import gammainc

p=.4
masslift=lambda t,k: t/2 if k=='C' else 2*t**2/9
def energies(k):
    def ordinary(u):
        b=masslift(1-np.cos(p),k)+masslift(1-np.cos(u),k)
        return np.sqrt(np.sin(p)**2+np.sin(u)**2+b*b)
    ground=ordinary(0.)
    w=masslift(1-np.cos(p),k)-.5
    edge=np.hypot(np.sin(p),w)
    target=np.hypot(edge,1.)
    q=brentq(lambda x:ordinary(x)+x-target,0,1.2)
    gap=target-ground
    print(k,'input E, target edge, matched E, photon q, reference step',ground,edge,target,q,gap)
    print('soft channel energies',*[ordinary(u)+u for u in (.001,.02,.05)])
    assert ground<ordinary(.05)+.05<edge
    assert abs(ordinary(q)+q-target)<1e-12
    # A transverse x-current on the ordinary y-directed photon line.
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    ax,ay,beta=np.kron(X,X),np.kron(X,Y),np.kron(Z,np.eye(2))
    def plus(u):
        b=masslift(1-np.cos(p),k)+masslift(1-np.cos(u),k)
        h=ax*np.sin(p)-ay*np.sin(u)+beta*b
        return (np.eye(4)+h/ordinary(u))/2
    j=ax*np.cos(p)+beta*np.sin(p)*(.5 if k=='C' else 4/9*(1-np.cos(p)))
    for u in (.02,q):
        weight=np.trace(plus(u)@j@plus(0.)@j).real/2
        print('transverse spin-average squared vertex',u,weight)
        assert weight>.01
    return ground,target,gap


def analyzer(k,d,mode='sine',delay=0.,dephase=1.):
    low,high,delta=k
    levels=np.arange(1,d+1)
    a=np.ones(d) if mode=='flat' else np.sin(np.pi*levels/(d+1))
    a=a/norm(a)
    # Rows are photon polarizations +,- at output reference level r.
    # Columns are all occupied input levels on the two branches.
    mat=np.zeros((2*(d+1),2*d),complex)
    for i in range(d):
        mat[2*i:2*i+2,i]=np.array([1.,1.])/np.sqrt(2)
        mat[2*i+2:2*i+4,d+i]=np.array([1.,-1.])/np.sqrt(2)
    initial=np.r_[low+delta*levels,high+delta*levels]
    final=np.repeat(high+delta*np.arange(d+1),2)
    assert norm(mat.conj().T@mat-np.eye(2*d))<1e-12
    assert norm(final[:,None]*mat-mat*initial)<1e-11
    # Clock origin is immaterial. Differential delay of signal against reference is observable.
    ref=np.outer(a,a)*np.exp(1j*delta*delay*np.subtract.outer(levels,levels))
    rho=dephase*ref+(1-dephase)*np.diag(a*a)
    p=[]
    for sign in (1,-1):
        s=np.array([1.,1j*sign])/np.sqrt(2)*np.exp(-1j*sign*np.pi/4)
        assert abs(s.sum()/np.sqrt(2)-1/np.sqrt(2))<1e-12
        s=s*np.exp(-1j*np.pi/(2*delta)*np.array([low,high]))
        state=np.kron(np.outer(s,s.conj()),rho)
        out=mat@state@mat.conj().T
        assert abs(np.trace(out)-1)<1e-12
        p.append(float(np.trace(out[::2,::2]).real))
        phase=np.exp(-1j*initial*1.54)
        again=mat@(state*phase[:,None]*phase.conj())@mat.conj().T
        assert norm(np.diag(again-out))<1e-12
    visibility=dephase*np.cos(delta*delay)*np.dot(a[:-1],a[1:])
    assert abs(p[0]-p[1]-visibility)<1e-12
    return p


if __name__=='__main__':
    for name in 'CQ':
        k=energies(name)
        for d in (1,2,4,8,16,32):
            ports=analyzer(k,d)
            assert abs(ports[0]-ports[1]-np.cos(np.pi/(d+1)))<1.e-12
            print(name,d,'optimized P(+|1), P(+|2), flat P(+|1)',*ports,analyzer(k,d,'flat')[0])
        print('reference dephased',analyzer(k,8,dephase=0.))
        print('quarter-period relative delay',analyzer(k,8,delay=np.pi/(2*k[2])))
        print('half-period relative delay',analyzer(k,8,delay=np.pi/k[2]))
    # Illustrative post-analyzer C8 chain. Conditional on N autonomous
    # successive light transfers with identical exponential waiting laws.
    n=50
    v,gamma=.05,1.
    rate=4*v**2/gamma
    assert v<gamma/4
    for scale in (.8,1.,1.2,1.6):
        t=scale*n/rate
        efficiency=gammainc(n,rate*t)
        a=analyzer(k,8)[0]
        probs=np.array([a*efficiency,(1-a)*efficiency,1-efficiency])
        assert min(probs)>=0 and abs(sum(probs)-1)<1e-12
        print('N=50 time',round(t),'+ - pending',*probs)
