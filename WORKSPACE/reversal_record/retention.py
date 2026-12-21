"""Irreversible stock change versus an operationally readable rail label."""
from scipy.constants import c
import numpy as np
from echoes import factors
from schedules import paired


def limits(v,s=1.):
    # v is balanced visibility of successes. Moments refer to all trials,
    # or, with s=1, to just those successes under the corresponding law.
    z=v*s
    return 1-z, np.sqrt(z/(1-z)), 1/(1-z), z/np.sqrt(1-z*z)


def witness(z):
    # Unit excess mean on occupied rail, zero on dark rail.
    # Permanent blank / left / right outcomes saturating both clean bounds.
    p=np.array([z,1-z,0])
    q=np.array([z,0,1-z])
    f=np.sqrt(p*q).sum()
    a=np.array([0,1/(1-z),0])
    mu=p@a
    assert np.isclose(mu,1.) and np.isclose(q@a,0)
    assert np.isclose(np.sqrt(p@(a-mu)**2)/mu,limits(f)[1])
    # With a background, two mirrored binary distributions saturate
    # the signed-difference bound. Unit difference mean per arm.
    d=np.sqrt(1-z*z)
    p=np.array([1+d,1-d])/2
    q=p[::-1]
    a=np.array([1,-1])/d
    assert np.isclose(p@a,1) and np.isclose(q@a,-1)
    assert np.isclose(np.sqrt(p*q).sum(),z)
    assert np.isclose(np.sqrt(p@(a-1)**2),limits(z)[3])


if __name__=='__main__':
    omega=2*np.pi*c/780e-9
    for ns in (1,2,10):
        dose=2*omega*ns*1e-9
        print(f'free flight {ns} ns: action/(delta*hbar)={dose:.4f}')
        # Fixed per-shot bookkeeping in a closed two-bank example.
        for split in (np.array([1.,0]),np.array([.5,.5])):
            stock=np.array([3*dose,3*dose])
            record=np.zeros(2)
            for j in range(2):
                stock-=dose*split
                record+=dose*split
                assert np.isclose(sum(stock+record),6*dose)
                assert np.isclose(sum(record),(j+1)*dose)
    for z in np.linspace(.01,.99,99):
        witness(z)
    s=factors(paired()['A'])[0]
    print('V s | max nonblank probability, min SD/mean, min cap/mean, min signed SD/mean')
    for v in (.5,.9,.97,.99):
        for fraction in (1.,s):
            print(f'{v:.2f} {fraction:.6f}',*(f'{x:.6f}' for x in limits(v,fraction)))
    # All readable marks may be hidden in the failures, V_success=1.
    assert np.isclose(limits(1,s)[0],1-s)
    for tau in (.1,.5,1.):
        print('mean Poisson count, common, private, 25 percent private visibility',
              tau,1.,np.exp(-tau),np.exp(-.25*tau))
