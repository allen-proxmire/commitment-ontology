"""A changing stock and a passive timing marker use the same local readiness.
A closed ring is compared with a forced stationary profile. No field backreaction."""
import numpy as np

N = np.repeat([.8,1.],32)
initial = np.full(64,5.)
def rates(P):
    F = N*P
    assert F.min()>=1 and F.max()<=5+1.e-12
    ready = F*np.roll(F,-1)/25
    J = np.log(F/np.roll(F,-1))
    # Test that the requested net rate fits within one unit per meeting.
    assert (np.abs(J)<=ready+1.e-12).all()
    return ready,J,np.roll(J,1)-J

def crossing(P,forced,roles=False):
    # Start eight sites from either boundary. Each marker sees sixteen interior links.
    x = np.zeros((2,16))
    x[:,0] = 1.
    idx = np.array([8,40])[:,None]+np.arange(16)
    arrivals=[]
    for t in range(200):
        p,J,delta = rates(P)
        if roles:
            # Post-hoc variant: an initiating clock and a receiving free share.
            p = (N*np.roll(N*P,-1)+np.roll(N,-1)*N*P)/10
            assert (np.abs(J)<=p+1.e-12).all()
        move = p[idx]*x
        arrivals.append(move[:,-1].copy())
        x -= move
        x[:,1:] += move[:,:-1]
        if not forced:
            P = P+delta
        assert abs(P.sum()-320)<1e-9
    a = np.array(arrivals)
    assert np.allclose(a.sum(axis=0),1) and np.all(a[:15]==0)
    mean = np.arange(1,201)@a
    return mean,a[15]

def main():
    P=initial.copy()
    print('forced, mean times low/high N, probability on first possible tick')
    times,first=crossing(P,True)
    assert np.allclose(times,[25,16])
    print(*np.round(np.r_[times,first],8))
    print('closed, launch tick, mean times, first probabilities, min and max F, max current')
    for t in range(10001):
        p,J,delta=rates(P)
        if t in (0,100,1000,10000):
            times,first=crossing(P,False)
            print(t,*np.round(np.r_[times,first,(N*P).min(),(N*P).max(),abs(J).max()],8))
        P=P+delta
    eq=initial.sum()/(1/N).sum()
    assert np.max(abs(N*P-eq))<1.e-6
    assert np.allclose(times,16*(5/eq)**2)
    print('analytic F and equal crossing times',eq,16*(5/eq)**2)
    for label,stock in [('forced',initial),('relaxed',P)]:
        m,a=crossing(stock,label=='forced',roles=True)
        print('distinct roles',label,*np.round(np.r_[m,a],7))
        assert np.allclose(m,[25,16] if label=='forced' else [22.5,18])
if __name__=='__main__':
    main()
