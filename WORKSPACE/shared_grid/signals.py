"""Compare dissimilar clocks, radii and photon phase on the cubic grid."""
import numpy as np
from cube import bound,operators,matrix

def signals(z,N):
    w,L,longwave=z
    W=1/N
    u=w*W/N
    phases=[2*np.sqrt(d)*np.arcsin(u/(2*np.sqrt(d)))*L/W for d in (1,3)]
    return np.r_[w,L,longwave,phases]

def response(R,M,s):
    z,E,C,res,v=bound(R,M,.5,s)
    beta=operators(R)[1]
    db=np.diff(beta@(v*v))[0]
    # log(rate / N) derivative w.r.t. h at h=0 by Hellmann-Feynman.
    slope=M*db/z[0]-1
    eps=1e-4
    def local_rate(h):
        return bound(R,M,.5,s,1-h)[0][0]/(1-h)
    numeric=(np.log(local_rate(eps))-np.log(local_rate(-eps)))/(2*eps)
    assert abs(slope-numeric)<2e-7
    x=signals(z,1.)
    y=signals(bound(R,M,.5,s,.9)[0],.9)
    # Direct matrix scaling. The corrected source term is included.
    a=matrix(R,M,.5,s,.9)-.9**2*matrix(R,M/.9,.5,s)
    assert np.max(abs(a.data),initial=0)<1e-13
    print(R,M,s,*(f'{k:.9f}' for k in (*list(y/x),slope,numeric)),flush=True)
    return y/x,slope

if __name__=='__main__':
    print('R M spread | rate radius long-wave phase-axis phase-diagonal slope central-difference')
    for R in (32,40):
        for s in (0.,.5):
            a,x=response(R,1.2,s)
            b,y=response(R,1.8,s)
            print('A/B',*np.round(a/b,9),'slope',round(x-y,9),flush=True)
