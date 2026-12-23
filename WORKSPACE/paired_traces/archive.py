"""Repeated resonant transfer into a finite bank. No dissipative resets."""
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parent
p=float((base.parent/'live_routes'/'outlet.txt').read_text().splitlines()[-1].split()[-1])
assert abs(p-.5892513)<1.e-8
a,b=np.sqrt(1-p),np.sqrt(p)
U=np.array([[1,0,0,0],[0,a,b,0],[0,-b,a,0],[0,0,0,1.]])
swap=np.eye(4)[[0,2,1,3]]
H=np.diag([0,.02,.02,.04])
for G in (U,swap):
    assert np.allclose(G.T@G,np.eye(4)) and np.allclose(G@H,H@G)

# Full state check, with fresh incoming sites occupied and bank initially empty.
def verify(K,n):
    bits=n+K
    state=np.zeros([2]*bits)
    state[tuple([1]*n+[0]*K)]=1
    for t in range(n):
        view=np.moveaxis(state,(t,n),(0,1))
        view[:]=(U@view.reshape(4,-1)).reshape(view.shape)
        if K>1:
            idx=n+1+t%(K-1)
            rot=np.moveaxis(state,(n,idx),(0,1))
            rot[:]=(swap@rot.reshape(4,-1)).reshape(rot.shape)
    labels=np.indices(state.shape)
    assert abs((state**2).sum()-1)<1e-10
    assert np.max(np.abs(state*(labels.sum(axis=0)-n)))<1e-10
    occ=labels[n:].sum(axis=0)
    mean=(state**2*occ).sum()
    ideal=sum(1-(1-p)**(n//K+int(j<n%K)) for j in range(K))
    assert abs(mean-ideal)<1e-10
for K in range(1,6):
    for n in range(1,10):verify(K,n)

# K counts the receiver itself plus K-1 equal-energy storage sites.
# A fixed swap schedule brings the same physical bit back every K attempts.
print('K attempts captures rejected_by_occupied_flag failed_on_blank occupied_before_last fresh_at_last energy_stored possible_final_patterns')
for K in (1,4,8,16,32,64):
    for n in (8,16,32,64):
        capture=blocked=failed=0.
        for j in range(n):
            fresh=(1-p)**(j//K)
            capture+=fresh*p
            blocked+=1-fresh
            failed+=fresh*(1-p)
        assert abs(capture+blocked+failed-n)<1.e-10 and capture<=K+1.e-9
        print(K,n,*['%.6f'%x for x in (capture,blocked,failed,1-fresh,fresh,.02*capture)],2**min(n,K))

# K=4. Each outgoing 0 denotes one actual capture.
def final(hist,K):
    bank=[0]*K
    for t,received in enumerate(hist):
        assert not (received and bank[0])
        bank[0]+=received
        if K>1:
            j=1+t%(K-1)
            bank[0],bank[j]=bank[j],bank[0]
    return ''.join(map(str,bank))
for t in (0,4):
    hist=[int(j==t) for j in range(8)]
    print('capture_at',t+1,'final_bank',final(hist,4))
assert final([1,0,0,0,0,0,0,0],4)==final([0,0,0,0,1,0,0,0],4)
