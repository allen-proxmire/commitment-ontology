"""What the same newcomer can detect before and after assignment."""
from sector_maps import *
from math import sqrt

def span(E):
    return np.ptp(np.linalg.eigvalsh(E),axis=-1)

def map_effect(R,O):
    return np.einsum('sijab,ji->sab',R,O)

def registers(V,B,rule):
    W=flat(V)
    A=adj(W)@W
    J=evaluate(V,B,rule)
    C=0*J
    for idx,Q,X in rule:
        d,q=np.linalg.eigh(X)
        M=(q*np.sqrt(.25-d*d))@adj(q)
        if isinstance(Q,str):
            assert Q=='store'
            for k in range(2):
                T=flat(V[:,idx,3*k:3*k+3])
                C+=adj(T)@M@T
        else:
            T=adj(Q)@flat(V[:,idx])
            C+=adj(T)@M@T
    # R indices are auxiliary bra/ket entries (then input matrix indices).
    # Each block below gives an output density entry after taking tr(E rho).
    R=np.zeros((len(V),3,3,2,2),complex)
    R[:,0,0]=I-J                      # DP
    R[:,1,1]=J-B                      # A plus symmetric D/P
    R[:,2,2]=B                        # bank plus symmetric D/P
    R[:,0,1]=R[:,1,0]=C
    assert np.max(abs(R[:,0,0]+R[:,1,1]+R[:,2,2]-I))<1e-10
    assert np.linalg.eigvalsh(A+B-J).min()>-1e-10
    return R,J,C

def bit(i,n=4):
    return np.eye(2**n)[:,i]

def test(V,B,r,k,a,g):
    rule=fit(V,B,r,k,a,g)
    R,J,C=registers(V,B,rule)
    # Order of bits: reserved unit, A, D, P. All alternatives have weight 2.
    Dp=bit(3)
    Ac=(bit(5)+bit(6))/sqrt(2)
    Bank=(bit(9)+bit(10))/sqrt(2)
    L=np.column_stack((Dp,Ac,Bank))
    total=np.diag([j.bit_count() for j in range(16)])
    assert np.linalg.norm(total@L-2*L)<1e-12
    # For fixed other three flags the fourth is unique.
    assert all((j%2)==2-(j>>1).bit_count() for j in (3,5,6,9,10))
    X=np.array([[0.,1.],[1.,0.]])
    Y=np.array([[0.,-1j],[1j,0.]])
    Z=np.diag([1.,-1.])
    def effect(O):
        return map_effect(R,L.T@O@L)
    p=[effect(np.kron(np.eye(8),(I+m)/2)) for m in (X,Y,-Z)]
    assert np.max(abs(p[0]-.5*I))<1e-11 and np.max(abs(p[1]-.5*I))<1e-11
    assert np.max(abs(p[2]-(I-J/2)))<1e-11
    # Joint A,P test, exchange when exactly one wins. Coin on the other states.
    swap=np.zeros((16,16))
    for j in range(16):
        if bool(j&4)!=bool(j&1):
            swap[j,j^5]=1
    assert np.linalg.norm(swap@total-total@swap)<1e-12
    together=effect((np.eye(16)+swap)/2)
    assert np.max(abs(together-(.5*I+C/sqrt(2))))<1e-11
    print('fixed assignments: max spans P plus, imaginary plus, win; A,P exchange',
          *[round(span(v).max(),10) for v in (*p,together)])
    # Compare with unassigned trial answers and a marker of overlap eta.
    for eta in (1.,.8,.6,.2,0.):
        # On pending rows the extra A marker is rotated conditionally.
        T=L.copy()
        T[:,1]=eta*(bit(1)+bit(2))/sqrt(2)+sqrt(1-eta**2)*Ac
        assert np.linalg.norm(T.T@T-np.eye(3))<1e-12
        plus=map_effect(R,T.T@np.kron(np.eye(8),(I+X)/2)@T)
        assert np.linalg.norm(plus-(.5*I+eta*C/sqrt(2)))<1e-10
        j=np.argmax(span(plus))
        print('overlap, max single plus span, schedule, extremes',eta,round(span(plus)[j],10),
              pairs[j],np.linalg.eigvalsh(plus[j]).round(9).tolist())
    assert np.max(span(p[2]))<1e-9

if __name__=='__main__':
    V,B,r=cases()
    for args in [('payments','store','input'),('all','joint',.45)]:
        print(args)
        test(V,B,r,*args)
