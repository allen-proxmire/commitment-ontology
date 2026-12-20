"""Unfiltered ordinary current, and selection by a resonant contact."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
p=.4
x=np.array([[0,1],[1,0]])
y=np.array([[0,-1j],[1j,0]])
z=np.diag([1,-1])
ax,ay,beta=np.kron(x,x),np.kron(x,y),np.kron(z,np.eye(2))

def B(k,t):
    return t/2 if k=='C' else 2*t*t/9

def line(k,u):
    b=B(k,1-np.cos(p))+B(k,1-np.cos(u))
    e=np.sqrt(np.sin(p)**2+np.sin(u)**2+b*b)
    h=ax*np.sin(p)-ay*np.sin(u)+beta*b
    P=(np.eye(4)+h/e)/2
    return e+u,P

def current(k):
    return ax*np.cos(p)+beta*np.sin(p)*(.5 if k=='C' else 4*(1-np.cos(p))/9)

def vertex(k,u):
    _,P=line(k,u)
    _,P0=line(k,0)
    j=current(k)
    return np.trace(P@j@P0@j).real/2

def edge(k):
    E=np.hypot(np.sin(p),B(k,1-np.cos(p))-.5)
    return E,brentq(lambda u:line(k,u)[0]-E,0,1)

def aperture(k,width,center):
    # Infinitesimal transverse angular aperture, radial photon phase space.
    # Compare lower and upper halves of the target onset. No band taper.
    _,u0=edge(k)
    def weight(u):
        d=line(k,u)[0]-center
        return u*vertex(k,u)/(1+(2*d/width)**2)
    root=brentq(lambda u:line(k,u)[0]-center,0,1)
    def area(a,b):
        return quad(weight,a,b,points=[root] if a<root<b else None,
                    epsabs=1e-16,epsrel=1.e-10,limit=500)[0]
    a,b=area(0,u0),area(u0,1)
    return a/(a+b)

if __name__=='__main__':
    for k in 'CQ':
        E,u=edge(k)
        energy,P=line(k,0)
        v=(np.trace(P@current(k)).real/2)
        assert abs(vertex(k,0)-v*v)<1e-12
        print(k,'threshold, photon momentum, velocity, 3D soft slope',E,u,v,v*v/(6*np.pi**2))
        print('unfiltered lower share u<1',aperture(k,np.inf,E))
        for width in (.1,.01,.001,.0001):
            a=aperture(k,width,E)
            b=aperture(k,width,line(k,np.pi/6)[0])
            print(width,'lower share with line centered at edge, at interior mode',a,b)
            assert 0<b<a<.6
        assert abs(a-.5)<.002
