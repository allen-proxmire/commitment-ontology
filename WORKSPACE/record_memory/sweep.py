"""Run matching.cpp and compare to direct four-component matrices."""
from pathlib import Path
import sys
import subprocess
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'relations_without_ring'))
from spacetime import M,I,G,gammas,lift


def state(p,kind,c):
    vec=np.r_[p[0],np.sin(p[1:])]
    w=lift(1-np.cos(p[1:]),kind).sum()-M
    mat=G@(1j*np.einsum('i,ijk->jk',vec,gammas)+w*I)
    r=np.hypot(w,np.linalg.norm(vec))
    s=mat/r
    return s,r,np.linalg.inv(c*G+s)


def terms(a,b,j,j2):
    s,r,t=a
    v,u,o=b
    ds=(j-s@j@v)/(r+u)
    rev=ds.conj().T
    d2=.5*s@(-ds@rev+(s@j2-j2@s+ds@j-j@rev)/r)
    return t,ds@o@rev,d2


def photon(k,d,h,kind):
    q=np.eye(4)[d]*h
    c=(M+.01)/(M-.01)
    y=k[2]
    j=G@(1j*gammas[2]*np.cos(y)+I*np.sin(y)*(.5 if kind=='C' else 4/9*(1-np.cos(y))))
    val=0.
    for sign in (-1,1):
        t,double,contact=terms(state(k+sign*q/2,kind,c),state(k-sign*q/2,kind,c),j,0*I)
        val+=np.trace(t@(double-2*contact)).real/2
    return val


def matter(k,d,h,kind):
    p=np.eye(4)[d]*h
    t=np.sin(k[1:]/2)**2
    w=np.r_[1,1/(1+t/3)]
    om=k[0]**2+np.sum(4*t/w[1:])
    a,b=state(p,kind,1),state(p+k,kind,1)
    correction=np.zeros_like(G,dtype=complex)
    for j in range(4):
        v=G@(1j*gammas[j])
        seag=0*I
        if j:
            x=p[j]
            y=x+k[j]/2
            r=.5 if kind=='C' else 4/9*(1-np.cos(y)*np.cos(k[j]/2))
            v=G@(1j*gammas[j]*np.cos(y)+I*np.sin(y)*r)
            d2=.5*np.cos(x) if kind=='C' else 4/9*(np.cos(x)-np.cos(k[j]/2)**2*np.cos(2*x))
            seag=G@(-1j*gammas[j]*np.sin(x)+I*d2)/2
        _,double,contact=terms(a,b,v,seag)
        correction+=M*w[j]*(contact-double)/om
    return np.trace((G@(1j*gammas[d]))@correction).real/4


def point_checks(exe):
    rows=subprocess.check_output([exe],text=True).splitlines()
    errors=[]
    for row in rows:
        rule,i,*target=map(float,row.split())
        kind='Q' if rule else 'C'
        k=np.array([.22+.43*i,.71+.4*i,1.17+.17*i,.4])
        vals=[]
        for d in (0,1):
            def calc(h):
                return np.array([(photon(k,d,h,kind)-photon(k,d,0,kind))/h**2,
                                (matter(k,d,h,kind)-matter(k,d,-h,kind))/(2*h)])
            vals.extend((4*calc(.001)-calc(.002))/3)
        errors.append(abs(np.array(vals)-target))
    print('max matrix errors E F0 B Fx',np.max(errors,axis=0),flush=True)
    assert np.max(errors)<1e-7


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        exe=tmp+'/match'
        subprocess.run(['g++','-std=c++17','-O3','matching.cpp','-o',exe],check=True)
        point_checks(exe)
        cases=[]
        for k in 'CQ':
            cases += [(k,n,r,.02,0,1) for n,r in [(8,24),(12,32),(16,40),(20,48)]]
            cases += [(k,14,56,m,0,1) for m in (.01,.005,.0025,.00125)]
            cases += [(k,14,78,m,0,1) for m in (.000625,.0003125)]
            cases += [(k,14,48,.005,z,imp) for z,imp in [(.05,1),(.01,1),(.002,1),(0,0)]]
        def run(case):
            return subprocess.check_output([exe,*map(str,case)],text=True).strip()
        print('kind n nr m photon_gap improved ZE ZB Dgamma Dcharged')
        with ThreadPoolExecutor(4) as pool:
            results={}
            for case,row in zip(cases,pool.map(run,cases)):
                print(row,flush=True)
                results[case]=np.array(row.split()[-4:],float)
        for k in 'CQ':
            r=results[k,14,78,.0003125,0,1]
            prev=results[k,14,78,.000625,0,1]
            slopes=(r[:2]-prev[:2])*6*np.pi**2/np.log(2.)
            print(k,'two log slopes divided by 1/(6 pi^2)',slopes,'Dcharged - Dgamma',r[3]-r[2])
            assert np.max(abs(slopes-1))<.005
            assert abs(r[2]-prev[2])<1e-6
            assert abs(r[3]-results[k,14,48,.005,.002,1][3])<1.e-6
            assert max(abs(results[k,16,40,.02,0,1]-results[k,20,48,.02,0,1]))<2.e-7
