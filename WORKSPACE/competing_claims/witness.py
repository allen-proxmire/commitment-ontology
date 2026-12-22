"""A specific limit for classical reweighting and an explicit coherent comparator."""
from remainder import np,I
from claims import pr,spectrum
from privacy import span
from recovery import root
from paths import walk,run,feed
from setup_pair import S,U
import carry

def isometry(p):
    old=carry.step
    try:
        carry.step=lambda t: ((-1j*S if t==p[0] else 1j*S)@U if t in p else U)
        return [(run(h,feed),V) for h,x,r,V in walk(12,False)]
    finally:
        carry.step=old

def main():
    pair=(1,12)
    rows=isometry(pair)
    B=sum(V.conj().T@V for y,V in rows if y['bank'] is not None)
    W=np.vstack([V for y,V in rows if y['waiting'][0] is not None])
    A=W.conj().T@W
    blocks=[V.conj().T@V for y,V in rows if y['waiting'][0] is not None]
    def diff(E):
        return pr(E,135)-pr(E,225)
    deduction=sum(min(0.,diff(E)) for E in blocks)
    gap=diff(B)+deduction
    print('pulses 1 and 12, inputs 135 and 225 degrees')
    print('one-slot probabilities',round(pr(B,135),11),round(pr(B,225),11))
    print('difference, most negative cancellation, both-paid gap floor, at least one newcomer gap floor',
          *[round(x,11) for x in (diff(B),deduction,gap,gap/2)])
    assert gap>.02763
    # A conditional binary effect in the range of the pending-row map.
    target=.45*I-B
    inv=np.linalg.inv(root(A))
    E=inv@target@inv
    Q=W@inv
    assert np.linalg.norm(Q.conj().T@Q-I)<1e-11
    assert min(spectrum(E))>=0 and max(spectrum(E))<=1
    assert np.linalg.norm(Q@Q.conj().T@W-W)<1e-11
    assert np.linalg.norm((Q.conj().T@W).conj().T@E@(Q.conj().T@W)-target)<1e-11
    # Dephase between different detailed rows before this same test.
    partial=0j*I
    for i in range(0,len(W),6):
        J=Q[i:i+6].conj().T@W[i:i+6]
        partial+=J.conj().T@E@J
    print('coherent conditional effect eigenvalues',spectrum(E).round(10).tolist())
    print('joint one-newcomer probability span, coherent and dephased',round(span(B+target),12),round(span(B+partial),10))
    print('dephased pair gap',round(diff(B+partial),10))
    assert diff(B+partial)>=gap-1e-12
    assert np.linalg.norm(root(E)@root(E)+root(I-E)@root(I-E)-I)<1e-12
if __name__=='__main__':
    main()
