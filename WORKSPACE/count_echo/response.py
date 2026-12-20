"""Connected absorption of a uniform transverse probe by a charged carrier,
with a real transverse photon in the final state. Leading nonzero order only."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'selection_charge'))
from selection import ax,ay,beta,p,B,current,edge
I=np.eye(4)

def kernel(k,u,x=p,m=0.):
    b=m+B(k,1-np.cos(x))+B(k,1-np.cos(u))
    H=ax*np.sin(x)-ay*np.sin(u)+beta*b
    E=np.hypot(np.hypot(np.sin(x),np.sin(u)),b)
    return H,E,(I+H/E)/2

def probe(k,u,m=0.,improved=True):
    h,e,P=kernel(k,0,m=m)
    b,r,Q=kernel(k,u,m=m)
    t=1-np.cos(p)
    f=.5 if k=='C' else 4*t/9
    fp=0. if k=='C' else 4/9
    J=current(k)
    K=-ax*np.sin(p)+beta*(np.cos(p)*f+np.sin(p)**2*fp)
    qu=2*np.sin(u/2)
    omega=qu*np.sqrt(1+qu*qu/12) if improved else qu
    final=r+omega
    A=np.linalg.inv(final*I-h)
    D=np.linalg.inv((e-omega)*I-b)
    def amp(outgoing,contact):
        return Q@(contact+outgoing@A@J+J@D@outgoing)@P
    # Explicit longitudinal finite-link current with momentum k -> k-q.
    jy=ay*np.cos(u/2)-beta*B(k,1-np.cos(u))/qu
    assert np.linalg.norm(qu*jy-(h-b))<1e-13
    ward=np.linalg.norm(amp(omega*I-qu*jy,0.))
    ward=max(ward,np.linalg.norm((final-e)*Q@(J@A+D@J)@P))
    assert ward<1e-10
    T=amp(J,K)
    def weight(x): return np.vdot(x,x).real/2
    # Independent pole sum with both energy signs.
    check=K.astype(complex)
    for s in (-1,1):
        check+=J@((I+s*h/e)/(2*(final-s*e))+(I+s*b/r)/(2*(e-omega-s*r)))@J
    assert np.linalg.norm(T-Q@check@P)<2e-7
    return final,final-e,weight(T),weight(amp(J,0.)),ward

if __name__=='__main__':
    for k in 'CQ':
        target=edge(k)[0]
        print(k,'optional edge',target)
        print('mass improved u final probe_energy stripped_weight without_contact Ward_error')
        for m in (0.,.02):
            for improved in (True,False):
                for u in (.0001,.02,.1,.15,.25):
                    a=probe(k,u,m,improved)
                    print(m,int(improved),u,*['%.10g'%x for x in a])
                    if u<=.15:
                        assert 0<a[1] and a[0]<target and a[2]>1e-5
        # Zero-frequency limit with a transverse recoil. Check independently
        # against curvature of the free band at p.
        h=.0001
        E=lambda x:kernel(k,0,x)[1]
        curvature=(E(p+h)+E(p-h)-2*E(p))/h**2
        print('squared curvature',curvature**2)
        z=[probe(k,j*.0001)[2] for j in (1,2,3)]
        extrap=3*z[0]-3*z[1]+z[2]
        print("extrapolated soft result",extrap)
        assert abs(curvature**2-extrap)<1e-6
