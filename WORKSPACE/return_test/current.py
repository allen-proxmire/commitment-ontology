"""Open two-site Wilson chain, three occupied modes, one unoccupied mode."""
import numpy as np
from scipy.linalg import expm,eigh
I=np.eye(2)
alpha=np.array([[0.,1.],[1.,0.]])
beta=np.diag([1.,-1.])
mass=.5
r=.5
base=3/7
def H(l=base,h=base,phase=0,power=2):
    # open submatrix with the bulk Wilson onsite term retained
    link=(-.5j*alpha-r*beta/2)*np.exp(1j*phase)
    K=np.block([[r*beta,link],[link.conj().T,r*beta]])
    Q=np.kron(np.diag([l**power,h**power]),I)
    return (Q@K+K@Q)/2+mass*np.kron(np.diag([l,h]),beta)

def calc(l,h,T=1,power=2):
    H0=H(power=power)
    E,V=eigh(H0)
    D=np.kron(np.diag([1.,0.]),I)
    J=1j*(D@H0-H0@D)
    assert np.allclose(J,(H(phase=1e-5,power=power)-H(phase=-1e-5,power=power))/2e-5)
    g,e=V[:,2],V[:,3]
    gap=E[3]-E[2]
    dip=abs(g.conj()@D@e)
    j=abs(g.conj()@J@e)
    assert abs(j-gap*dip)<1e-12
    U=V.conj().T@expm(-1j*T*H(l,h,power=power))@V
    P=abs(U[:,3])**2
    minors=[abs(np.linalg.det(U[[i for i in range(4) if i!=k],:3]))**2 for k in range(4)]
    assert np.allclose(P,minors)
    work=P@(E[3]-E)
    assert abs(sum(P)-1)<1e-12 and work>=-1e-12
    full=H(l,h,power=power)
    before=V[:,:3]
    after=V@U[:,:3]
    switches=np.trace(before.conj().T@(full-H0)@before+after.conj().T@(H0-full)@after).real
    assert abs(switches-work)<1e-11
    return gap,j,dip,P[2],sum(P[:2]),work,E,P

if __name__=='__main__':
    for l,h in [(base,base),(1,base),(base,1),(1,1)]:
        gap,j,dip,p,sea,w,E,P=calc(l,h)
        print('L R gap current dipole target sea work',*[round(float(q),10) for q in [l,h,gap,j,dip,p,sea,w]])
        assert gap*p<=w+1e-12
        if l==h:assert p<1e-24
    gap,j,dip,p,sea,w,E,P=calc(1,base)
    print('energies',*[round(float(q),8) for q in E])
    print('other gaps from ground',*[round(float(q),8) for q in E[-1]-E[:2]])
    assert j>0 and p>0 and abs(p-calc(base,1)[3])<1e-12
    # A weak, resonant bound mode with link-phase vacuum amplitude 0.01.
    coupling=.01*j
    for fac in (0,.5,1):
        t=fac*np.pi/(2*coupling)
        U=expm(-1j*t*np.array([[0,coupling],[coupling,0]]))
        print('time, selected photon probability, photon energy expectation',
              *[round(float(q),10) for q in (t,p*abs(U[1,0])**2,gap*p*abs(U[1,0])**2)])
        assert abs(abs(U[1,0])**2-np.sin(t*coupling)**2)<1e-12
    for power in (1,2):
        for scale in (1.,.1,.01,.001):
            res=calc(base+scale*(1-base),base,power=power)
            print('power, pulse multiplier, selected probability, divided by multiplier squared',
                  power,scale,round(float(res[3]),14),round(float(res[3]/scale**2),10))
