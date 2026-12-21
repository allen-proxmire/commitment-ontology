"""Same unconverted amplitude, different distribution of a single change."""
import numpy as np
from chain import gate,average,tail


def design(n,k=1,matched=True):
    left=np.arange(n,0,-1)
    alpha=np.sqrt((left-1)/left)
    widths=k*np.sqrt(left/n) if matched else np.full(n,float(k))
    return widths,(1-alpha)/2


def amplitudes(w,width,b):
    s=width/2
    t=(1j*w+s*(1-2*b))/(1j*w+s)
    f=-2*s*np.sqrt(b*(1-b))/(1j*w+s)
    return np.r_[np.prod(t),f*np.cumprod(np.r_[1.,t[:-1]])]


def scatter(w,width,b,back=False):
    # Invariant sector: H with all blanks, V with exactly one marked.
    n=len(b)
    u=np.eye(n+1,dtype=complex)
    for j in (reversed(range(n)) if back else range(n)):
        g=gate(2*w/width[j],b[j])[np.ix_([0,3],[0,3])]
        u[[0,j+1]]=g@u[[0,j+1]]
    return u


def check(n,k):
    pars=design(n,k)
    for w in (-3,-.51,-.023,0,.175,2):
        u=scatter(w,*pars)
        t=1j*w/(k/2+1j*w)
        f=-(k/2)/(k/2+1j*w)
        assert np.allclose(u[:,0],amplitudes(w,*pars))
        assert np.allclose(u[:,0],np.r_[t,np.full(n,f/np.sqrt(n))])
        assert np.allclose(u.conj().T@u,np.eye(n+1))
        assert np.allclose(scatter(w,*pars,back=True),u.T)
        assert np.allclose(scatter(-w,*pars,back=True)@u,np.eye(n+1))
        if n>=2:
            signs=np.exp(2j*np.pi*np.arange(n)/n)
            dark=np.r_[0,signs/np.sqrt(n)]
            assert abs((u.T@dark)[0])<1e-12
            assert np.isclose(np.mean(abs(u.T[0,1:])**2),abs(f)**2/n)


def performance(n,scale,matched):
    width,b=design(n,matched=matched)
    width[-1]*=scale
    def measures(w):
        a=amplitudes(w,width,b)[1:]
        return np.array([np.vdot(a,a).real,abs(a.sum())**2/n,
                         abs(a@a)**2,np.sum(abs(a)**4)])
    p,q,e,d=[average(lambda w:measures(w)[i]) for i in range(4)]
    return p,q/p,e,d


if __name__=='__main__':
    for n in (1,2,3,4,8,16,32):
        for k in (.2,1,5):
            check(n,k)
    print('n last-width-factor matched: V probability, conditional W fidelity, coherent return, dephased return')
    for n in (2,4,8):
        for scale,match in ((1.,True),(.8,True),(1.2,True),(1.,False)):
            vals=performance(n,scale,match)
            if scale==1 and match:
                assert np.allclose(vals,[tail(1),1.,tail(2),tail(2)/n])
            print(n,scale,match,*(f'{z:.9f}' for z in vals))
    print('4 recipients: width and branching')
    print(np.array(design(4)).T)
