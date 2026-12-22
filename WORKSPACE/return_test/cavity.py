"""Charge sector with the full link phase and one always-coupled oscillator."""
from current import H,calc,base,np,eigh,expm
gap,j,*_=calc(1,base)
T=np.pi/(.02*j)
def hole(a):
    return np.eye(4)*np.trace(a)-a.T
def oscillator(l,h,n,eta):
    A=np.diag(np.sqrt(np.arange(1,n)),1)
    U=expm(1j*eta*(A+A.T))
    h0=H(l,h)
    # Entries crossing from the first site to the second. Select the full block.
    f=np.zeros_like(h0);f[:2,2:]=h0[:2,2:]
    move=np.kron(hole(f),U)
    return (np.kron(hole(h0-f-f.conj().T),np.eye(n))+move+move.conj().T+
            gap*np.kron(np.eye(4),A.T@A))
def test(l,h,n,eta=.01):
    rest=oscillator(base,base,n,eta)
    active=oscillator(l,h,n,eta)
    E,V=eigh(rest)
    v=V[:,0]
    w=expm(-1j*active)@v
    cost=(w.conj()@rest@w).real-E[0]
    assert abs(cost-((v.conj()@(active-rest)@v)+(w.conj()@(rest-active)@w)).real)<1e-11
    final=V@(np.exp(-1j*T*E)*(V.conj().T@w))
    assert abs(np.linalg.norm(final)-1)<1e-11
    def number(q):return (abs(q.reshape(4,n))**2).sum(axis=0)@np.arange(n)
    return np.array([cost,number(v),number(final)-number(v)])
if __name__=='__main__':
    for l,h in [(base,base),(1,base),(base,1),(1,1)]:
        a,b=test(l,h,6),test(l,h,10)
        assert max(abs(a-b))<1e-9
        print('left right pulse work, initial bare photon number, change at comparison time',
              *[round(float(q),11) for q in (l,h,*b)])
        assert abs(test(l,h,6,0)[2])<1e-12
        if l==h==base:assert abs(b[2])<1e-12
    assert np.allclose(test(1,base,6),test(base,1,6))
