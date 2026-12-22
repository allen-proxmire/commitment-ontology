"""Read the whole proposal register, then evolve a reversible local exchange."""
from allocation import *

def span(H):
    return np.ptp(np.linalg.eigvalsh(H),axis=-1)

def probe(V,B,rule):
    # |0> means both, |1> the symmetric one-newcomer state.
    # Assume no extra label of the grant, so the two can interfere.
    J=evaluate(V,B,rule)
    C=0*J
    best=(0.,)
    for idx,Q,X in rule:
        d,q=np.linalg.eigh(X)
        d=d+.5
        K=(q*np.sqrt(d*(1-d)))@adj(q)
        if isinstance(Q,str):
            assert Q=='store'
            for j in range(2):
                M=flat((to_site@V[:,idx])[:,:,3*j:3*j+3])
                C+=adj(M)@K@M
        else:
            # On the orthogonal complement the effect is I/2. The training
            # data have zero amplitude there by construction.
            M=adj(Q)@flat(V[:,idx])
            C+=adj(M)@K@M
        best=max(best,(float(np.ptp(d)),float(d.min()),float(d.max())))
    a=span(C).argmax()
    print('max grant span, max plus-basis span, schedule',round(span(J).max(),10),
          round(span(C).max(),10),pairs[a])
    assert span(J).max()<1e-9 and span(C).max()>.001
    # Expand the two outcomes into the distinct D and P proposal bits.
    # Project onto P-plus while tracing D. No third copy is assumed.
    L=np.column_stack(([0.,0.,0.,1.],np.array([0.,1.,1.,0.])/np.sqrt(2)))
    test=L.T@np.kron(I,np.ones((2,2))*.5)@L
    single=test[0,0]*(I-J)+test[1,1]*J+(test[0,1]+test[1,0])*C
    assert np.linalg.norm(single-(.5*I+C/np.sqrt(2)))<1e-11
    print('P alone, plus-basis span and extreme probabilities at largest span',
          round(span(single).max(),10),np.linalg.eigvalsh(single[a]).round(9).tolist())
    # Orthogonal reversible tag |00>, |11> removes off-diagonal terms
    # from the accessible register and leaves grant probabilities unchanged.
    assert np.min(np.linalg.eigvalsh(.5*I-C))>-1e-10
    return best

def unit(e):
    return np.array([[np.sqrt(1-e),np.sqrt(e)],[np.sqrt(e),-np.sqrt(1-e)]])

def echo(best):
    # Balanced superposition of two orthogonal memory/store eigenmodes
    # within one payment sector, unrelated to optimizing the input probe.
    _,l,h=best
    H=[unit(l),unit(h)]
    assert all(np.linalg.norm(m@m-I)<1e-12 for m in H)
    def pair(t):
        return [(np.cos(t)*I-1j*np.sin(t)*m)[:,0] for m in H]
    def contrast(t):
        x,y=pair(t)
        return abs(np.vdot(x,y))
    def copied():
        # Copy the computational flag to a separate, inaccessible qubit
        # at pi/2 before the second half of the evolution.
        x,y=pair(np.pi/2)
        p,q=[-1j*m@np.diag(v) for m,v in zip(H,(x,y))]
        return abs(np.vdot(p,q))
    print('chosen sector extreme grant probabilities',round(l,10),round(h,10))
    print('time in units of pi, untagged control contrast')
    for u in (0.,.25,.5,.75,.95,1.):
        print(u,round(contrast(np.pi*u),10))
    print('extra copy kept at midpoint, contrast after one full cycle',round(copied(),10))
    assert abs(contrast(np.pi)-1)<1e-12 and copied()<1-1e-4
    assert abs(copied()-contrast(np.pi/2)**2)<1e-11

if __name__=='__main__':
    V,B,r=cases()
    for a,k,g in [('store','payments','input'),('joint','all',.45)]:
        print(a)
        rule=fit(V,B,r,k,a,g)
        best=probe(V,B,rule)
        if a=='store':
            echo(best)
