"""Conditional transfer from the bond itself and from a separate one-hop unitary."""
from pair import bond
import numpy as np
from math import comb,log,sqrt
from itertools import combinations
from scipy.linalg import expm

def fock(copies):
    h=bond()[0]
    # Opposite spin in the longitudinal basis reverses alpha. No spin mixing.
    h=np.kron(np.eye(copies),h)
    if copies==2:h[4:,4:]=h[4:,4:].conj()
    basis=list(combinations(range(len(h)),len(h)//2))
    ids={s:i for i,s in enumerate(basis)}
    n=np.array([sum(i%4<2 for i in s) for s in basis])
    H=np.zeros((len(n),len(n)),complex)
    for j,state in enumerate(basis):
        for pos,a in enumerate(state):
            rest=state[:pos]+state[pos+1:]
            for b in np.flatnonzero(h[:,a]):
                if b in rest:continue
                dest=tuple(sorted((*rest,b)))
                H[ids[dest],j]+=(-1)**(pos+dest.index(b))*h[b,a]
    assert np.allclose(H,H.conj().T)
    return H,n

def project(U,n):
    sectors=np.arange(max(n)+1)
    W=(n[:,None]==sectors[None,:]).astype(float)
    size=W.sum(axis=0)
    z=W.T@(abs(U.T)**2)@W
    assert np.allclose(U.conj().T@U,np.eye(len(U))) and np.allclose(z,z.T)
    return z/size[:,None]

def bondtest():
    print('basis size, g, window, outward current at most unequal split, 5:1 / 4:2, max probability of net multiple move')
    for copies in (1,2):
        H,n=fock(copies)
        k=np.arange(1,2*copies+2,dtype=float)
        for g in (0.,2*np.pi/137,.5,2.):
            for t in (.01,.25,.5,1.,2.):
                U=expm(-1j*t*(H+g*np.diag((n-copies)**2)))
                p=project(U,n)
                current=(k-p@k)/t
                assert np.allclose(current,-current[::-1])
                ratio=current[-1]/current[-2] if copies==2 else None
                if copies==2 and g==0:assert abs(ratio-2)<1e-9
                multi=(p*(abs(k[:,None]-k)>1)).sum(axis=1)
                print(len(n),round(g,7),t,round(current[-1],8),
                      round(ratio,8) if ratio else '-',round(max(multi),9))
                if copies==2 and t==.5 and g==2*np.pi/137:
                    print('full drift',np.round(current,9),'coherent double-step vs two fresh matrix steps',
                          np.max(abs(project(U@U,n)-p@p)))
    print('target 5:1 / 4:2',log(5)/log(2))

def trial(M,eps=.04,theta=.7,weight='log'):
    # Two directions per split, with adjacent ports coupled by lossless rotations.
    m=M-1
    B=np.array([[np.cos(theta/2),1j*np.sin(theta/2)],
                [1j*np.sin(theta/2),np.cos(theta/2)]])
    C=np.kron(np.eye(m),B)
    S=np.eye(2*m,dtype=complex)
    for j in range(1,m):
        p=2*eps*(log(comb(m,j)) if weight=='log' else j*(m-j))
        assert 0<=p<=1
        block=slice(2*j-1,2*j+1)
        S[block,block]=[[sqrt(1-p),1j*sqrt(p)],[1j*sqrt(p),sqrt(1-p)]]
    U=C@S@C
    assert np.allclose(U,U.T) and np.allclose(U.conj().T@U,np.eye(2*m))
    return U

def coins():
    print('uniform splits: M, max P1 drift error, per-step capacity on eps, P1 balance probability for even M')
    for M in range(3,18):
        U=trial(M)
        k=np.arange(1,M,dtype=float)
        n=np.repeat(k.astype(int)-1,2)
        P=project(U,n)
        err=max(abs(k-P@k-.04*np.log(k/(M-k))))
        assert err<1.e-12 and np.allclose(P,P.T)
        if M in (3,4,6,8,16,17):print(M,'%.2g'%err,1/(2*log(comb(M-1,(M-1)//2))),1/(M-1) if M%2==0 else '-')
    print('M=6, first move from richer side given a change at 4:2',log(10)/(log(10)+log(5)))
    for M in (3,6,12):
        U=trial(M)
        k=np.arange(1,M,dtype=float)
        P=project(U,np.repeat(k.astype(int)-1,2))
        j=(2*M)//3-1
        print('same ratio 2:1, M, outgoing drift',M,k[j]-(P@k)[j])
    M=6
    n=np.repeat(np.arange(M-1),2)
    k=np.arange(1,M,dtype=float)
    print('theta, one-step 4:2 drift, max two-step kernel discrepancy, averaged two-step coherent 4:2 drift, left-source and right-source next drifts at 3:3')
    for theta in (0.,.7,np.pi/4,np.pi/2):
        U=trial(M,theta=theta)
        P=project(U,n)
        P2=project(U@U,n)
        nexts=[]
        for a in (1,3):
            rho=U[:,n==a]@U[:,n==a].conj().T/2
            rho[n!=2,:]=0;rho[:,n!=2]=0
            post=U@(rho/rho.trace())@U.conj().T
            nexts.append(3-np.dot(n+1,post.diagonal().real))
        print(round(theta,7),*(round(x,9) for x in (4-(P@k)[3],max(abs(P2-P@P).ravel()),(4-(P2@k)[3])/2,*nexts)))
        if np.isclose(theta,np.pi/4):
            # Record only the split, conditioning also on any null moves at balance.
            for source in (1,3):
                rho=U[:,n==source]@U[:,n==source].conj().T/2
                sequence=[]
                for waits in range(5):
                    rho[n!=2,:]=0;rho[:,n!=2]=0
                    rho=U@(rho/rho.trace())@U.conj().T
                    sequence.append(3-np.dot(n+1,rho.diagonal().real))
                assert abs(sequence[0])<1.e-12 and abs(sequence[1])>.18
                print('arrive from',source+1,'conditional drift after 0..4 stays',np.round(sequence,8))
            # Relative phase of the two input directions, no change of split.
            for phi in (-np.pi/2,np.pi/2):
                v=np.zeros(len(n),complex)
                v[n==2]=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
                print('balanced phase/pi and drift',phi/np.pi,3-np.dot(n+1,abs(U@v)**2))
    # No sine angle hides both the incoming direction and the first wait.
    for theta in np.linspace(0,np.pi,81):
        U=trial(6,theta=theta)
        rho=U[:,n==1]@U[:,n==1].conj().T/2
        for step in range(1,5):
            rho[n!=2,:]=0;rho[:,n!=2]=0
            rho=U@(rho/rho.trace())@U.conj().T
            observed=3-np.dot(n+1,rho.diagonal().real)
            assert abs(observed-.08*log(10)*np.cos(2*theta*step))<1e-12
    print("conditional memory identity: 81 angles, 0 through 3 waits")
    # Control conductance proportional to j(m-j). The drift is linear in the split.
    U=trial(6,eps=.04,weight='quadratic')
    q=project(U,n)
    print('quadratic weights, 5:1 / 4:2',(5-(q@k)[4])/(4-(q@k)[3]))
if __name__=='__main__':
    bondtest()
    coins()
