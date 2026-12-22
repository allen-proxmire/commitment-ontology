"""Test which facts the clock's response identifies and what phase alone can carry."""
from receive import run,A,B
from collections import Counter
from itertools import product
from math import log2,cos,sin,sqrt
import numpy as np
def info(c):
    n=sum(c.values())
    return -sum(i/n*log2(i/n) for i in c.values() if i)
joint=Counter()
table=Counter()
for w in product(range(4),repeat=5):
    rows=run(w)
    _,f,x,c=rows[14]
    if (f,x[0],c)!=((3,1,1,1,1),20,(6,0)):continue
    inputs=''.join(str(int(row[0]==3)) for row in rows[::3])
    paid=rows[15][3][1]
    last=14 if rows[13][3][0]==6 else 15
    joint[last,paid]+=1
    table[inputs,last,rows[11][2][1],x[1],paid]+=1
print('inputs, last sender renewal by 15, receiver progress after 12 and 15 in 60ths, receiver pays on 16, multiplicity')
for key,count in sorted(table.items()):print(*key,count)
assert joint=={(15,0):24,(14,0):6,(15,1):12}
prior=Counter()
out=Counter()
for (i,j),v in joint.items():prior[i]+=v;out[j]+=v
I=info(prior)+info(out)-info(joint)
print('conditioned cases, bits about sender timing, best guess before and after response',
      joint.total(),round(I,9),max(prior.values())/42,sum(max(joint[i,j] for i in prior) for j in out)/42)
# Model comparison. Equal-prior A and B only. Ideal balanced measurement.
gap=(run(A)[14][2][1]-run(B)[14][2][1])/60
def visibility_prediction(gain):
    theta=gap*gain
    mark=np.array([[1,1],[1,np.exp(1j*theta)]])/sqrt(2)
    z=np.vdot(*mark)
    d=np.outer(mark[0],mark[0].conj())-np.outer(mark[1],mark[1].conj())
    D=abs(np.linalg.eigvalsh(d)).sum()/2
    assert abs(abs(z)**2+D**2-1)<1e-12
    return abs(z),(1+D)/2
assert abs(gap-1/30)<1e-12
for gain in [0,1,10,30*np.pi]:
    print('coupling, relative angle, overlap, best equal-prior discrimination',
          *[round(x,10) for x in (gain,gain*gap,*visibility_prediction(gain))])
# Histories control the phase of an existing superposition. A relative
# phase on a single occupied mode alone cannot produce an intensity shift.
H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
for coherent in (True,False):
    density=np.ones((2,2))/2 if coherent else np.eye(2)/2
    ps=[]
    for angle in (0,gap):
        U=np.diag([1,np.exp(1j*(angle+np.pi/2-gap/2))])
        z=H@U@density@U.conj().T@H
        ps.append(z[0,0].real)
    print('initial coherence, output probabilities, difference',coherent,*[round(float(x),10) for x in (*ps,abs(ps[0]-ps[1]))])
    assert abs(abs(ps[0]-ps[1])-(sin(gap/2) if coherent else 0))<1e-12
# Orthogonal records of the two alternative histories kill the cross term.
for overlap in [1,0]:
    m0=np.array([1,0])
    m1=np.array([overlap,sqrt(1-overlap**2)])
    P=np.array([np.linalg.norm((m0+np.exp(1j*p)*m1)/2)**2 for p in (0,np.pi)])
    print('record overlap, outputs at 0 and pi',overlap,np.round(P,8).tolist())
    assert np.allclose(P,[(1+overlap)/2,(1-overlap)/2])
