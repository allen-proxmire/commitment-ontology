"""Conditional desk checks of distinct-quantum breadth; not a CO simulation."""
import itertools
import numpy as np
from scipy.linalg import expm

def check(a,b,atol=1e-11):
    np.testing.assert_allclose(a,b,atol=atol,rtol=0)

# Two-excitation, four-site hard-core spin basis. A,B,C,D = 0,1,2,3.
basis=list(itertools.combinations(range(4),2))
ix={s:i for i,s in enumerate(basis)}
def hop(i,j,phase=1):
    H=np.zeros((len(basis),len(basis)),complex)
    for s in basis:
        if i in s and j not in s:
            dst=tuple(sorted((set(s)-{i})|{j}))
            H[ix[dst],ix[s]]=phase
            H[ix[s],ix[dst]]=np.conj(phase)
    return H
s=np.eye(len(basis))[:,ix[(0,1)]]
target=ix[(1,3)]
t=np.pi/4
print("1. Exact two-layer exchange: AB -> BD, distinct source labels 1 versus 2.")
for phase in [1,-1]:
    H1=hop(0,2)+hop(1,3)
    H2=hop(2,3)+hop(0,1,phase)
    U1=expm(-1j*t*H1); U2=expm(-1j*t*H2)
    mid=U1@s
    paths=U2[target,:]*mid
    a=paths[ix[(1,2)]] # A->C->D
    b=paths[ix[(0,3)]] # B->D; A->B
    check(abs(a),.25);check(abs(b),.25)
    check(paths.sum(),a+b)
    prob=abs(a+b)**2
    marked=(abs(paths)**2).sum()
    check(prob,.25 if phase==1 else 0)
    check(marked,.125)
    check(np.linalg.norm(U1.conj().T@U2.conj().T@U2@U1@s-s),0)
    print(f"phase={phase:+d}: amplitudes {a.real:+.6f}, {b.real:+.6f}; coherent P(BD)={prob:.6f}; marked P(BD)={marked:.6f}")
    # Autonomous square, same paths in coefficient of t^2.
    H=H1+H2
    h2=(H@H)[target,ix[(0,1)]]
    check(h2,1+phase)
    dt=.001
    v=expm(-1j*H*dt)@s
    print(f"  autonomous square: H^2 element={h2.real:.6f}; short-time P(BD)/t^4={abs(v[target])**2/dt**4:.6f}")

# MQC second moment of high-temperature deviation operator defined by
# ||[G,O]||_HS^2/||O||_HS^2, G=sum X_i/2. Pure ZZ has no flip flux.
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
def prod(ops):
    z=np.array([[1.]])
    for m in ops:z=np.kron(z,m)
    return z
def local(L,j,m):
    return prod([m if i==j else I for i in range(L)])
def moment(G,O):
    return np.linalg.norm(G@O-O@G,'fro')**2/np.linalg.norm(O,'fro')**2
print("\n2. Local transverse deviation in diagonal star: correlation is not flip count.")
for k in range(1,7):
    L=k+1
    xs=[local(L,j,X) for j in range(L)]
    zs=[local(L,j,Z) for j in range(L)]
    G=sum(xs)/2
    H=sum(zs[0]@zs[j] for j in range(1,L))
    U=np.diag(np.exp(-1j*np.pi/4*np.diag(H)))
    O=U@xs[0]@U.conj().T
    m=moment(G,O)
    # For even k central Pauli is X; for odd k it is Y.
    expected=k+k%2
    check(m,expected)
    for z in zs:check(U@z-z@U,0)
    check(U.conj().T@O@U,xs[0])
    print(f"leaves={k}: spin-flip transfers=0, transverse MQC moment={m:.6f}, echo=1")
# Perturb by small actual exchange: on a 5-spin star the operator
# moment is continuous while maximum single-step transport amplitude
# goes to zero as exchange strength ->0.
L=5
xs=[local(L,j,X) for j in range(L)]
ys=[local(L,j,Y) for j in range(L)]
zs=[local(L,j,Z) for j in range(L)]
G=sum(xs)/2
H0=sum(zs[0]@zs[j] for j in range(1,L))
HEX=sum((xs[0]@xs[j]+ys[0]@ys[j])/2 for j in range(1,L))
initial=np.eye(2**L)[:,2**(L-1)] # central excitation down elsewhere, bit 1 counted
print("Weak exchange control, same diagonal interaction and time:")
for g in [0,.01,.1,1]:
    U=expm(-1j*np.pi/4*(H0+g*HEX))
    O=U@xs[0]@U.conj().T
    moved=1-abs(initial.conj()@U@initial)**2
    check(U.conj().T@O@U,xs[0])
    check((H0+g*HEX)@sum(zs)-sum(zs)@(H0+g*HEX),0)
    print(f"g={g:.2f}: MQC={moment(G,O):.6f}; single-excitation departure probability={moved:.9f}")

# A classical provenance DAG, conditional on the event/label record.
# root-specific token sets, union at merges, repeated q not counted twice.
# Roots contain earlier distinct tokens; later c is shared.
events={"rA":((),{"a1","a2"}),"rB":((),{"b1","b2"}),
        "a":(("rA",),{"a2"}),"b":(("rB",),{"b2"}),
        "c":(("a","b"),{"q"}),"d":(("c",),{"q"})}
def ledger(order):
    done={}
    reached={}
    for e in order:
        parents,tokens=events[e]
        if not all(p in done for p in parents):return None
        roots=set().union(*(done[p] for p in parents)) if parents else {e}
        done[e]=roots
        for r in roots:reached.setdefault(r,set()).update(tokens)
    return tuple((r,tuple(sorted(s))) for r,s in sorted(reached.items()))
valid=[ledger(p) for p in itertools.permutations(events)]
valid=[x for x in valid if x is not None]
check(len(valid),6)
assert len(set(valid))==1
print("\n3. Supplied provenance ledger: all",len(valid),"topological orders agree:",valid[0])
print("Both origins reach 3 at shared event c; repeat d adds none. Exclusive winner not supplied.")
print("All desk checks passed.")
