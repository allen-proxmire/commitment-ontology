"""Independent light reference candidates on the same cubic relations."""
import numpy as np

def references(n,m=8):
    k=2*np.pi*np.fft.fftfreq(n)
    a=1-np.cos(k)
    b=np.sin(k)
    L=2*(a[:,None,None]+a[None,:,None]+a[None,None,:])
    mass=L/4
    E=np.sqrt(b[:,None,None]**2+b[None,:,None]**2+b[None,None,:]**2+mass**2)
    # At (m,m,m), the three vector amplitudes have equal magnitude.
    v=np.exp(1j*k*m)
    phase=v[:,None,None]*v[None,:,None]*v[None,None,:]
    coil=1-np.exp(-1j*k)
    results=[]
    for t in (8.,9.,10.,11.,12.,14.):
        # Unit plaquette: E_x=D_y^- delta, E_y=-D_x^- delta, initially B=0.
        # Div E vanishes, so each link obeys E''=-L E.
        pulse=np.mean(phase*coil[None,:,None]*np.cos(t*np.sqrt(L)))
        assert abs(pulse.imag)<1e-14
        # Spin-averaged localized free massless C6 arrival weight.
        f=phase*t*np.sinc(t*E/np.pi)
        p=(abs(np.mean(phase*np.cos(t*E)))**2+abs(np.mean(mass*f))**2
           +3*abs(np.mean(b[:,None,None]*f))**2)
        results.append([t,pulse.real,p])
    return np.array(results)

if __name__=='__main__':
    a,b=references(56),references(80)
    print('tick, transverse electric amplitude, massless C6 weight')
    for t,u,v in b:
        print(int(t),f'{u:+.9e}',f'{v:.9e}')
    assert np.allclose(a,b,rtol=1e-5,atol=1e-25)
