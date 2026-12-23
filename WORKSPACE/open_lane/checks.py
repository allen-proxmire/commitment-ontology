"""Arrival by repeated position checks, conditional on prior failures."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'paid_switch'))
from travel import channels,pair
def history(T,n):
    j=np.pi/(2*T)
    e,V,_=channels(n,.01,1.)
    D=np.diag(e)
    I=np.eye(len(e))
    H=np.block([[D+j*I,-j*I],[-j*I,D+j*I+V]])
    vals,U=np.linalg.eigh(H)
    evol=(U*np.exp(-1j*T*vals))@U[:len(e)].conj().T
    a=np.zeros(len(e),complex);a[0]=1
    rows=[];work=0.;deposit=0.
    for m in range(1,513):
        mass=np.vdot(a,a).real
        pre=np.vdot(a,(D+j*I)@a).real
        f,b=np.split(evol@a,2)
        done=np.vdot(b,b).real;left=np.vdot(f,f).real
        assert abs(mass-done-left)<1e-11
        out=np.vdot(b,(D+V)@b).real
        stay=np.vdot(f,D@f).real
        # Dropping coherence between the sites changes the kinetic expectation.
        w=2*j*np.vdot(f,b).real
        assert abs(pre+w-stay-out-j*mass)<1e-10
        work+=w;deposit+=out
        assert abs(work-deposit-stay)<1e-9
        rows.append([m,mass,done,left,work,deposit,stay])
        a=f
    assert abs(rows[0][2]-pair(T)[0])<1e-10
    return np.array(rows)
print('T first expected_checks_capped first_median first_90pct fail_after_8 fail_after_64 fail_after_512 mean_check_work end_internal trapped_internal')
with open('law.txt','w') as stream:
    for T in [33,34]:
        r=history(T,8);z=history(T,12)
        assert np.max(abs(r-z))<1e-7
        for i,x in enumerate(r):
            stream.write('%d %d %.16g\n'%(T,i+1,x[3]))
        print(T,*['%.10f'%x for x in [r[0,2],r[:,1].sum()]],*[int(np.sum(r[:,3]>p))+1 for p in [.5,.1]],
              *['%.10f'%x for x in [r[7,3],r[63,3],r[-1,3],*r[-1,4:]]])
