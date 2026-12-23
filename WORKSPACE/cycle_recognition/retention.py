"""One-excitation sector of the finite return loop with explicitly modeled noise."""
from pathlib import Path
import numpy as np
folder=Path(__file__).resolve().parent
p=float((folder.parent/'live_routes'/'outlet.txt').read_text().splitlines()[-1].split()[-1])
a,b=np.sqrt(1-p),np.sqrt(p)
logs=np.loadtxt(folder.parent/'unclocked_supply'/'loop.txt',skiprows=1).reshape(3,64,6)
N,K=8,4
def lap(t,phase):
    M=np.eye(12,dtype=complex)
    for j in range(N):
        M[[N,j]]=np.array([[a,b],[-b,a]])@M[[N,j]]
        M[j]*=np.exp(1j*phase)
        k=N+1+((t-1)*N+j)%(K-1)
        M[[N,k]]=M[[k,N]]
    assert np.max(abs(M.conj().T@M-np.eye(12)))<1e-12
    return M
def dist(Y):
    return abs(np.linalg.eigvalsh(Y)).sum()/2
def bank(Y):
    # Local vacuum probability difference equals minus the trace of the bank block.
    B=Y[8:,8:]
    return dist(B)+abs(np.trace(B).real)/2
def study(i,phase,scramble,loss):
    op=[lap(t,phase) for t in [1,2,3]]
    X=np.zeros((12,12),complex);X[0,0]=1;X[4,4]=-1
    local=[];joint=[]
    for t in range(1,4097):
        U=op[(t-1)%3]
        X=U@X@U.conj().T
        # With probability scramble, discard relative phase in the site basis.
        X=((1-scramble)*X+scramble*np.diag(X.diagonal()))*(1-loss)
        assert abs(X.trace())<1e-10
        local.append(.5+.5*bank(X))
        joint.append(.5+.5*dist(X))
        if t==1:
            # After one lap the accessible difference is supported on one bank site.
            w=abs(X.diagonal()[8:]);assert abs(max(w)-bank(X))<1e-10
        if not (loss or scramble) and t<=64:assert abs(local[-1]-logs[i,t-1,4])<6e-8
    assert np.max(np.diff(joint))<1e-10 and max(np.array(local)-joint)<1e-10
    for t in (1,16,64,256,1024,4096):
        print(i,scramble,loss,t,*['%.8f'%s for s in [local[t-1],joint[t-1],min(local[:t]),max(local[max(0,t-64):t])]])
print('phase_index dephase loss lap bank_score full_loop_score lowest_bank_to_date best_bank_last_64')
for i,angle in enumerate((0,np.pi/2,np.pi)):
    for f,g in [(0,0),(.01,0),(.1,0),(1.,0),(.01,.001)]:study(i,angle,f,g)
print('protected_cell flip_rate laps fraction_of_initial_advantage success')
for f in [0,1e-6,1e-4,.001]:
    for t in (64,4096,1000000):
        scale=(1-2*f)**t
        print('cell',f,t,'%.10f'%scale,'%.9f'%(.5+.5*p*p*scale))
