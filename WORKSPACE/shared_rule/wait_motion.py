"""Keep the proposal ledger unchanged while varying the stalled part of the motion."""
from stages import *
from allocation import adj
from device import E
from detector import complete

def main():
    # Pulse dates 1,4. All unfunded fifth requests are later.
    W,B,rows=cases([(1,4)])
    W=W[0]
    T=7.7
    time=np.array([r[2][-1]*TA for r in rows])
    assert set(round(t/TA) for t in time)=={10,11,12}
    assert all(r[-1]['waiting'][0] is not None and np.allclose(r[-1]['f'],[.65,.85]) for r in rows)
    gram=adj(W)@W
    A=gram.sum(0)
    P=I-B[0]/2-A/3
    # All previously waiting rows skip later samples. The step after the
    # request is free and commutes with the stored request labels.
    def evolve(duration):
        return np.exp(-1j*duration[:,None,None]*E.reshape(1,6,1))*W
    before=evolve(time-12*TA)
    # Independently reassemble the same rows from their first waiting layer.
    for t in (10,11,12):
        V,_,r=propagate(t,[(1,4)])
        m={(x,req,y['seq']):v for (_,x,req,y),v in zip(r,V[0]) if y['waiting'][0] is not None}
        for i,(_,x,req,y) in enumerate(rows):
            if req[-1]==t:
                assert np.linalg.norm(m[x,req,y['seq']]-before[i])<1e-10
    print('start beat, wait until refill, pre-refill stocks')
    for t in (10,11,12):
        print(t,round(T-t*TA,9),.65,.85)
    Z=np.diag([1.]*3+[-1.]*3)
    bright=(np.eye(6)+Z*np.sin(np.pi/4))/2
    def effect(V):
        assert np.linalg.norm(adj(V)@V-gram)<1e-11
        assert np.linalg.norm(I-B[0]/2-(adj(V)@V).sum(0)/3-P)<1e-11
        U=to_site@V
        return (adj(U)@bright@U).sum(0)
    hold=effect(before)
    common=effect(before*np.exp(-1j*(T-time)[:,None,None]*E[0,0]))
    assert np.linalg.norm(common-hold)<1e-12
    ev,q=np.linalg.eigh(A)
    inv=(q/np.sqrt(ev))@adj(q)
    full=complete(5100)
    # Embedded energy basis for the input is fed by the earlier site ket.
    from paths import rho
    def p(M,d):
        return np.trace(M@rho(d)).real
    for fraction in (0.,.25,.5,1.):
        J=effect(evolve(time-12*TA+fraction*(T-time)))
        diff=np.linalg.eigvalsh(inv@(J-hold)@inv)
        print('fraction of free evolution, conditional meter change extrema',fraction,diff.round(10).tolist())
        for d in (81,82):
            a=p(A,d)
            print('degrees, pending probability, fair P grant, meter if pending, completion change times pending probability',
                  d,*[round(x,10) for x in (a,p(P,d),p(J,d)/a,full*p(J-hold,d))])
    print('fixed ledger and fair grants unchanged, common phase meter change < 1e-12')
if __name__=='__main__':
    main()
