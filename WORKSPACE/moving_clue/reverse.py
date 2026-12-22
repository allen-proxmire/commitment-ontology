"""A separate coherent model for the alternatives at a link-only comparison."""
import numpy as np
from math import cos,sin,pi
from relay import run,diff
N=15 # eight sites alternating with seven link locations
# Basis |position, bit, auxiliary>. One excitation and an optional two-state marker.
def hop(u,j,angle):
    a,b=u[j].copy(),u[j+1].copy()
    u[j]=cos(angle)*a-1j*sin(angle)*b
    u[j+1]=cos(angle)*b-1j*sin(angle)*a

def pass_and_return(x,angle,restore=False):
    v=np.zeros((N,2,2),dtype=complex)
    v[0,:,0]=x
    for j in range(N-1):
        hop(v,j,pi/2)
        assert abs(np.linalg.norm(v[j+1])**2-1)<1e-12
    R=np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
    v[-1,1]=R@v[-1,1]
    if restore:v[-1,1]=R.T@v[-1,1]
    for j in reversed(range(N-1)):hop(v,j,-pi/2)
    assert abs(np.linalg.norm(v[0])-1)<1e-12
    return v[0]

def c8(coupling,steps,driven,eligible=True,Nstop=50):
    return eligible and coupling<.25 and steps-driven>=Nstop

if __name__=='__main__':
    phase=np.array([1,1j])/np.sqrt(2)
    plus=np.array([1,1])/np.sqrt(2)
    for a in (0,pi/6,pi/3,pi/2):
        y=pass_and_return(plus,a)
        rho=y@y.conj().T
        fringe=2*abs(rho[0,1])
        guess=(1+abs(sin(a)))/2
        assert abs(fringe**2+(2*guess-1)**2-1)<1e-12
        print('marker angle, optimal marker guess, visibility on return, plus probability',
              *[round(float(q),8) for q in (a,guess,fringe,np.real(plus@rho@plus))])
        for x in (plus,phase):
            assert np.linalg.norm(pass_and_return(x,a,True)[:,0]-x)<1e-12
    # In the classical chain, a final many-to-one step cannot be a closed unitary.
    a,b=[list(run(8,v)) for v in (True,False)]
    assert a[244]!=b[244] and a[245]==b[245]
    print('classical merge on beat 246',diff(a[244],b[244]),diff(a[245],b[245]))
    for args in [(.1,14,0,False),(.1,49,0,True),(.1,50,1,True),(.3,50,0,True),(.1,50,0,True)]:
        print('case with hypothetical N=50: |V|/(hbar Gamma), steps, driven, eligible, update',args,c8(*args))
