"""Unitary matter step plus reversible, site-controlled addition of clock progress."""
from fractions import Fraction as Q
from collections import defaultdict
import numpy as np
from motion import M,R,A,B,TA,ring
from counts import shares,strings

def blocks(n,axis):
    # Fold (k,k+Q) into even/odd sectors. The half grid counts each pair once.
    p=np.indices((n//2,n,n)).reshape(3,-1).T*2*np.pi/n
    def U(p):
        b=M+R*np.sum(1-np.cos(p),axis=1)
        s=np.sin(p)
        E=np.sqrt(b*b+np.sum(s*s,axis=1))
        H=b[:,None,None]*B+np.einsum('ki,ijl->kjl',s,A)
        return np.cos(TA*E)[:,None,None]*np.eye(4)-1j*(np.sin(TA*E)/E)[:,None,None]*H
    u,v=U(p),U(p+np.pi*np.array(axis))
    w=np.concatenate([np.concatenate([u+v,u-v],2),np.concatenate([u-v,u+v],2)],1)/2
    assert np.max(abs(w.conj().transpose(0,2,1)@w-np.eye(8)))<1e-12
    return w

def propagate(W,initial):
    # Input precedes the first nominal beat by TA. A carry is an orthogonal
    # register here. Sum amplitudes for matching states, never probabilities.
    gains=shares()
    bank={Q(0):np.broadcast_to(initial,(len(W),8))}
    outputs=[]
    for j,pair in enumerate(gains):
        new={}
        for z,v in bank.items():
            u=(W@v[...,None])[...,0]
            for i,d in enumerate(pair):
                if z+d not in new:
                    new[z+d]=np.zeros_like(u)
                ix=slice(i*4,(i+1)*4)
                new[z+d][:,ix]+=u[:,ix]
        bank=new
        if j in (0,5,6,7):
            probs={z:float(np.vdot(v,v).real/len(W)) for z,v in bank.items()}
            assert abs(sum(probs.values())-np.mean(np.sum(abs(initial)**2,axis=-1)))<1e-12
            outputs.append(probs)
    return outputs

def folded(n,axis,positive=False):
    weights=[defaultdict(float) for _ in range(4)]
    W=blocks(n,axis)
    states=np.tile(np.eye(8,dtype=complex)[0],(len(W),1))
    if positive:
        p=np.indices((n//2,n,n)).reshape(3,-1).T*2*np.pi/n
        def project(q):
            b=M+R*np.sum(1-np.cos(q),axis=1)
            s=np.sin(q)
            E=np.sqrt(b*b+np.sum(s*s,axis=1))
            H=b[:,None,None]*B+np.einsum('ki,ijl->kjl',s,A)
            return (np.eye(4)+H/E[:,None,None])[:,:,0]/2
        a,b=project(p),project(p+np.pi*np.array(axis))
        states=np.concatenate([a+b,a-b],axis=1)/2
        states/=np.sqrt(np.mean(np.sum(abs(states)**2,axis=1)))
    for i in range(0,len(W),512):
        batch=W[i:i+512]
        for dst,src in zip(weights,propagate(batch,states[i:i+512])):
            for z,w in src.items():
                dst[z]+=w*len(batch)/len(W)
    assert all(abs(sum(w.values())-1)<1.e-12 for w in weights)
    return weights

def statistics(data):
    target=sum((a+b)/2 for a,b in shares()[:6])
    assert sum(z==target for z in data[1])==1
    return (data[0][shares()[0][1]],data[1][target],
            sum(w for z,w in data[3].items() if z>=4),
            sum(p>1.e-15 for p in data[1].values()))

def direct(initial):
    # Positive beta sector of the two-site ring. Enumerate amplitudes directly.
    W=ring(TA)[::4,::4]
    out=defaultdict(lambda:np.zeros(2,complex))
    diagonal=0.
    for h in strings(8):
        amp=np.array(initial[::4],complex)
        z=Q(0)
        for s,pair in zip(h,shares()):
            i=int(s=='R')
            amp=W@amp
            amp[1-i]=0
            z+=pair[i]
        out[z]+=amp
        if z>=4:
            diagonal+=np.vdot(amp,amp).real
    return {z:np.vdot(v,v).real for z,v in out.items()},diagonal

if __name__=='__main__':
    print('site input except as marked. P(odd first), weight at paired total 6, fourth payment by 8, occupied totals at 6')
    for j in (None,0,np.pi/2,np.pi,3*np.pi/2):
        u=np.eye(8)[0].astype(complex)
        if j is not None:
            u=(u+np.exp(1j*j)*np.eye(8)[4])/np.sqrt(2)
        data=propagate(ring(TA)[None],u)
        check,incoherent=direct(u)
        assert all(abs(check[z]-w)<1e-13 for z,w in data[-1].items())
        print('ring',j,*statistics(data),'fourth with permanent site copies',incoherent)
    for axis in [(1,0,0),(1,1,1)]:
        prev=None
        for n in (12,16,20,24):
            x=statistics(folded(n,axis))
            print('3D',axis,n,*x)
            if n==24:
                assert np.max(abs(np.array(prev[:3])-x[:3]))<1e-7
            prev=x
        alt=statistics(folded(24,axis,True))
        print('positive-energy start, 3D',axis,24,*alt)
