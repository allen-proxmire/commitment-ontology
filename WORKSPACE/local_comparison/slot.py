"""One busy slot. Exact mean response and stationary exposure variance."""
import numpy as np
from scipy.linalg import expm
from itertools import permutations

# States ready-H, ready-F, busy-H, busy-F. A new contact sets
# the remembered label and locks the slot until service finishes.
mark=np.array([0.,1.,0.,1.])

def generator(F,H,k,mu):
    Q=np.zeros((4,4))
    for i in (0,1):
        Q[i,2:]=k*np.array([H,F])
        Q[i+2,i]=mu
    return Q-np.diag(Q.sum(axis=1))

def transition(F,H,k,mu,t):
    M=np.zeros((5,5))
    M[:4,:4]=generator(F,H,k,mu)
    M[:4,4]=mark
    return expm(t*M)

def settled(P):
    p=np.linalg.solve(np.eye(4)-P.T+np.ones((4,4)),np.ones(4))
    assert min(p)>-1e-10 and abs(sum(p)-1)<1e-9 and max(abs(p@P-p))<1e-9
    return p

def mean(seq,k,mu=1.,dt=1.):
    M=np.eye(5)
    for F,H in seq:
        M=M@transition(F,H,k,mu,dt)
    p=settled(M[:4,:4])
    return (p@M[:4,4])/(len(seq)*dt)

def sigma(F,H,k,mu=1.,T=4096):
    # Stationary variance of the continuous integral of the remembered label.
    # Twice the integrated covariance with triangular weight T-t.
    G=generator(F,H,k,mu)
    p=settled(expm(G))
    v=mark-p@mark
    # Centered v lives in the decaying subspace. Shift the zero eigenvalue
    # to -1 so that the time integral can be computed by two solves.
    D=G-np.outer(np.ones(4),p)
    vec=np.linalg.solve(D,np.linalg.solve(D,(expm(T*D)-np.eye(4)-T*D)@v))
    return np.sqrt(2*((p*v)@vec))

if __name__=='__main__':
    cases=[[(1,3),(3,1)],[(1,3),(6,2)],[(2,6),(3,1)]]
    for k in (.125,1.,10.,100.):
        for F,H in [(4,4),(2,1),(4,2),(1,3),(6,2)]:
            assert abs(mean([(F,H)],k)-F/(F+H))<1e-10
        assert abs(mean([(2,1),(4,2)],k)-2/3)<1e-10
        rows=[mean(seq,k) for seq in cases]
        assert abs(rows[0]-.5)<1e-10 and abs(sum(rows[1:])-1)<1e-10
        vals=[mean(seq,k) for seq in permutations([(1,3),(3,1),(2,6),(6,2)])]
        print('k, mean for equal/high/low, permutation extrema, sd over 4096 at 4+4')
        print(k,*(f'{x:.9f}' for x in (*rows,min(vals),max(vals),sigma(4,4,k))))
    print('high-pool second, dwell time, k=.125,1,10,100')
    for dt in (.001,.01,.1,1.,10.,100.):
        print(dt,*(f'{mean(cases[1],k,dt=dt):.9f}' for k in (.125,1.,10.,100.)))
    print('continuous-integral sd direct check at k=.125 mu=1 F=H=4')
    # At equal rates, in stationarity the probability of no new label draw
    # by t is exp(-t)*(1+t/2). Only those histories contribute covariance.
    T=4096
    direct=np.sqrt(.5*(1.5*T-2.0+(2+.5*T)*np.exp(-T)))
    print(direct)
    assert abs(direct-sigma(4,4,.125))<1e-8
