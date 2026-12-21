"""Two disjoint resonant openings, stored optical outputs and two blank receivers.
Mode indices represent one excitation. Also check the symmetric two-boson lift.
"""
import numpy as np
from scipy.linalg import expm

v = .18
G = np.array([[0,-1j*v],[-1j*v,-.5]])


def root(a):
    d,b = np.linalg.eigh(a)
    assert d.min()>-1e-12
    return (b*np.sqrt(d.clip(0)))@b.conj().T


def block(dt):
    a = expm(G*dt)
    eye=np.eye(2)
    u=np.block([[a,-root(eye-a@a.conj().T)],[root(eye-a.conj().T@a),a.conj().T]])
    assert np.allclose(u.conj().T@u,np.eye(4),atol=1e-13,rtol=0)
    return u


def network(theta,eta,steps=48,dt=.5):
    # Columns are independent source inputs A,B. For each side retain two
    # source amplitudes, two receiver amplitudes, and both field outputs per bin.
    src=np.zeros((2,2,2),complex)
    src[:,0,:]=np.eye(2)
    rec=np.zeros_like(src)
    packet=np.zeros((steps,2,2,2),complex)
    u=block(dt)
    for f in packet:
        for i in range(2):
            z=u@np.vstack((src[i],f[i]))
            src[i],f[i]=z[:2],z[2:]
    f0=1-np.linalg.norm(expm(G*dt*steps)[:,0])**2
    assert np.allclose(src[0,:,0],expm(G*dt*steps)[:,0])
    # The loss port, initially empty, is kept. Include the inverse splitter
    # and the inverse optical rotation in the global echo below.
    c,s=np.cos(theta),np.sin(theta)
    w=np.array([[c,-s],[s,c]])
    mix=np.einsum('ij,tjkl->tikl',w,packet)
    loss=np.sqrt(1-eta)*mix
    packet=np.sqrt(eta)*mix
    saved_src=src.copy()
    for f in packet[::-1]:
        for i in range(2):
            z=u.conj().T@np.vstack((rec[i],f[i]))
            rec[i],f[i]=z[:2],z[2:]
    y=rec[:,0,:].copy()
    assert np.allclose(y,np.sqrt(eta)*f0*w,atol=2e-13,rtol=0)
    total=np.vstack([a.reshape(-1,2) for a in (src,rec,packet,loss)])
    assert np.allclose(total.conj().T@total,np.eye(2),atol=2e-13,rtol=0)
    # Undo receiver interactions, routing with its loss partner, and emission.
    for f in packet:
        for i in range(2):
            z=u@np.vstack((rec[i],f[i]))
            rec[i],f[i]=z[:2],z[2:]
    packet,loss=(np.sqrt(eta)*packet+np.sqrt(1-eta)*loss,
                 -np.sqrt(1-eta)*packet+np.sqrt(eta)*loss)
    packet=np.einsum('ji,tjkl->tikl',w,packet)
    for f in packet[::-1]:
        for i in range(2):
            z=u.conj().T@np.vstack((src[i],f[i]))
            src[i],f[i]=z[:2],z[2:]
    src[:,0,:]-=np.eye(2)
    err=np.linalg.norm(np.vstack([a.reshape(-1,2) for a in (src,rec,packet,loss)]))
    assert err<1e-12
    return y, f0, np.linalg.norm(saved_src[0,:,0])**2, err


if __name__=='__main__':
    print('v/Gamma=.18. T emitted residual selected receiver D, blocked D, global inverse error')
    for t in (6,12,24,48,96):
        y,f,r,e=network(.42,1,2*t)
        off=network(.42,0,2*t)[0]
        print(f'{t:2} {f:.9f} {r:.9f} {f*f:.9f} {np.linalg.norm(off[:,0])**2:.1f} {e:.2e}')
        assert np.allclose(network(.42,1,t,1)[0],y)
    print('T=24. eta angle/pi A->B B->A coincident(indist) coincident(tagged)')
    for eta in (0,.25,1):
        for frac in (0,.001,.125,.25,.5):
            y,f,r,e=network(frac*np.pi,eta)
            assert np.allclose(abs(y[0,1]),abs(y[1,0]))
            xy,ab = y[0,0]*y[1,1],y[0,1]*y[1,0]
            coincidence=abs(xy+ab)**2
            tagged=abs(xy)**2+abs(ab)**2
            assert np.isclose(coincidence,(eta*f*f*np.cos(2*np.pi*frac))**2)
            print(f'{eta:.2f} {frac:.3f}',*(f'{p:.9f}' for p in (abs(y[1,0])**2,abs(y[0,1])**2,coincidence,tagged)))
    # Any unchanged local switch or clock, and any identical blank
    # controller, factor out. A preparation tag retained locally would
    # change the discrimination problem. Keep the vacuum sector.
    def distance(a,b):
        return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
    def selected(amp):
        rho=np.zeros((3,3),complex)
        rho[1:,1:]=np.outer(amp,amp.conj())
        rho[0,0]=1-np.trace(rho).real
        return rho
    for eta in (0,.25,1):
        y,f,r,e=network(.17,eta)
        a,b=[selected(x) for x in y.T]
        d=distance(a,b)
        assert np.isclose(d,eta*f*f)
        common=np.ones((2,2))/2
        assert np.isclose(distance(np.kron(a,common),np.kron(b,common)),d)
        assert np.isclose(distance(np.kron(a,np.diag([1,0])),np.kron(b,np.diag([0,1]))),1)
        print(f'eta={eta:g} D with common controls={d:.8f} D with retained orthogonal prep tag=1')
    print('Balanced return. Phase/pi, selected receiver probabilities')
    for frac in (0,.25,.5,.75,1):
        y,f,r,e=network(np.pi/4,1)
        p=abs(y @ np.array([1,np.exp(1j*np.pi*frac)])/np.sqrt(2))**2
        assert np.allclose(p,f*f*(1+np.array([-1,1])*np.cos(np.pi*frac))/2)
        print(f'{frac:.2f} {p[0]:.8f} {p[1]:.8f}')
