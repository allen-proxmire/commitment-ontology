"""Does the outcome of a contested claim change an electromagnetic probe?"""
from paths import np
from claims import I, effects, spectrum, pr
from detector import complete
from device import M,R,D
from math import sin,pi
from scipy.linalg import expm

Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
gap=2*R
H=D@np.diag([M,M+gap])@D
plus=np.ones(2)/np.sqrt(2)
left=np.array([1.,0.])
def detect(state,angle):
    # Coherent ZZ interaction. The charge meter begins along +X.
    v=np.kron(state,plus)
    U=expm(-1j*angle*np.kron(Z,Z))
    out=U@v
    assert np.linalg.norm(U.conj().T@out-v)<1e-12
    p=float(np.vdot(out,np.kron(I,(I+Y)/2)@out).real)
    z=float(np.vdot(state,Z@state).real)
    assert abs(p-(1+z*sin(2*angle))/2)<1e-12
    return p

def main():
    g,events,_=effects()
    P=sum(E for (h,pair),E in events.items() if 'P' in pair)
    target=next(h for h,w in g if (h,not w) in g)
    T=g[target,True]+g[target,False]
    PH=T-g[target,True]/3
    angle=pi/8
    pw=detect(left,angle)
    done=complete(5100)
    print('C6 energies',M,M+gap,'meter angle',angle,'C8 completion given bright',done)
    for dt in (0.,.25,.5,1.,pi):
        common=detect(left*np.exp(-1j*M*dt),angle)
        paid=detect(expm(-1j*H*dt)@left,angle)
        control=detect(expm(-1j*H*dt)@plus,angle)
        assert abs(common-pw)<1e-12 and abs(control-.5)<1e-12
        assert abs((pw-paid)-sin(2*angle)*sin(gap*dt/2)**2)<1e-12
        # Only the bright meter output can enter the candidate detector.
        F=done*(pw*I+(paid-pw)*P)
        assert 0<=min(spectrum(F))<=max(spectrum(F))<=1
        v=[pr(F,d) for d in (81,82,171,172)]
        assert abs(v[0]+v[2]-v[1]-v[3])<1e-12
        restricted=[done*(pw+(paid-pw)*pr(PH,d)/pr(T,d)) for d in (81,82)]
        print('extra duration, common-phase gap, meter gap, completion span, 81 vs 82 gap overall and conditioned',
              *[round(x,11) for x in (dt,abs(common-pw),pw-paid,np.ptp(spectrum(F)),abs(v[0]-v[1]),abs(restricted[0]-restricted[1]))])
    # No meter response for zero coupling or a meter without charge contrast.
    assert abs(detect(left,0)-detect(plus,0))<1e-12
    assert complete(5100,v=.25)==complete(5100,drive=50)==0
if __name__=='__main__':
    main()
