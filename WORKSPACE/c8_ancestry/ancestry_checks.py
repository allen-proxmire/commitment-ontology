"""Projection/routing and history-marker checks; no CO rule installed."""
import itertools
import numpy as np

def near(a,b,tol=1e-12):
    np.testing.assert_allclose(a,b,atol=tol,rtol=0)

# An amount-only action ledger with complete stipulated transfer log.
# A/B are auxiliary source labels, NOT physical CO variables.
# Equal marker-free amounts; no draw in this simple P1 transfer comparison.
places=("M","X")
moves=(("M","X"),("X","M"),("M","X"))
def lifts():
    states=[({"M":frozenset(("A","B")),"X":frozenset()},(),[(2,0)])]
    for s,t in moves:
        next_states=[]
        for stock,log,projected in states:
            for token in sorted(stock[s]):
                new=dict(stock)
                new[s]=stock[s]-{token}
                new[t]=stock[t]|{token}
                next_states.append((new,log+(token,),projected+[tuple(len(new[k]) for k in places)]))
        states=next_states
    return states
all_lifts=lifts()
assert len(all_lifts)==4
assert len({tuple(p) for _,_,p in all_lifts})==1
print("1. Same complete amount and directed transfer log; auxiliary label lifts:")
for stock,log,projection in all_lifts:
    received={log[i] for i,(s,t) in enumerate(moves) if t=="X"}
    print("  transfers",log,"distinct X receipts",len(received),"amounts",projection)
assert {len({log[0],log[2]}) for _,log,_ in all_lifts}=={1,2}
# Even if full input and output flux marginals are supplied, a pooling
# junction's auxiliary transport plan is not fixed by conservation.
for x in (0.,.25,.5,.75,1.):
    W=np.array([[x,1-x],[1-x,x]])
    near(W.sum(axis=0),[1,1]);near(W.sum(axis=1),[1,1])
print("  Five distinct nonnegative two-origin transport plans share identical marginals.")

# Inherited phase/linear propagation: a basis-specific causal amplitude
# decomposition (not a distribution of exclusive ontic histories).
U=np.array([[1,1],[1,-1]])/np.sqrt(2)
psi=np.array([1,1])/np.sqrt(2)
near(U.conj().T@U,np.eye(2))
components=U@np.diag(psi)
coherent=abs(components.sum(axis=1))**2
incoherent=(abs(components)**2).sum(axis=1)
cross=2*np.real(components[:,0].conj()*components[:,1])
near(coherent,incoherent+cross)
near(coherent,[1,0]);near(incoherent,[.5,.5])
# Only if physical preparation selects the input mode basis, rather
# than the alternative +/- coherent basis, are these components
# privileged as preparation alternatives. The summed state is unchanged.
psirot=U.conj().T@psi
rot_components=(U@U)@np.diag(psirot)
near(rot_components.sum(axis=1),U@psi)
print("\n2. Coherent lineage amplitudes: output probability",coherent,"; component norm sum",incoherent,"; cross",cross)
print("  Source-basis decomposition counts nonzero terms:",np.sum(abs(psi)>1e-12),"versus",np.sum(abs(psirot)>1e-12))

# Prior exchange square: two contributions of magnitude 1/4 into same
# endpoint, correlated with possible distinguishable marker states.
# v=|overlap|. Equal priors for the two marked alternatives considered
# as a discrimination task. Does NOT assign exclusive path probabilities
# to the unmarked coherent evolution.
print("\n3. Equal amplitude paths; distinguishability vs interference:")
print("overlap   P(constructive)  P(destructive)  guessing success")
for v in (1.,.75,.5,.25,0.):
    r1=np.array([1.,0.])
    r2=np.array([v,np.sqrt(1-v*v)])
    plus=np.linalg.norm((r1+r2)/4)**2
    minus=np.linalg.norm((r1-r2)/4)**2
    near(plus,(1+v)/8);near(minus,(1-v)/8)
    diff=np.outer(r1,r1)-np.outer(r2,r2)
    guess=.5+.25*np.abs(np.linalg.eigvalsh(diff)).sum()
    near(guess,(1+np.sqrt(1-v*v))/2)
    print(f"{v:7.2f} {plus:16.6f} {minus:15.6f} {guess:17.6f}")
print("All exact-ledger, amplitude, and marker checks passed.")
