"""Finite closed stock + pattern + record desk comparator.
q=8 ledger units, delta=1/4 illustrative; no physical parameter fit.
Requires numpy and scipy. Pure joint states represented as sparse dicts.
Dephasing and instruments as ensembles of unnormalised pure states.
"""
from collections import defaultdict
from math import sin, cos, log, sqrt, pi
import numpy as np
from scipy.linalg import expm

Q=8
FLOOR=2*Q
TOTAL=12*Q
TOL=1e-11

def start(pos=0, n=(4*Q,4*Q,4*Q)):
    return {(pos, tuple(n), (0,)*len(n)):1.+0j}

def clean(x):
    return {k:v for k,v in x.items() if abs(v)>1e-14}

def norm(s):
    return sum(abs(a)**2 for a in s.values())

def ledger(s,total=TOTAL):
    for (p,n,r),v in s.items():
        assert sum(n)+sum(r)==total and min(n)>=FLOOR and min(r)>=0

def add(x,y,scale=1):
    for k,v in y.items(): x[k]+=scale*v

def gate(s,a,b,theta,mode='carried',enable=FLOOR):
    # Unit rotations on disjoint unordered pairs; partner map is an involution.
    # For catalyst the stock itself is unchanged. In either case no R changes.
    out=defaultdict(complex)
    for (p,n,r),amp in s.items():
        if p not in (a,b):
            out[p,n,r]+=amp; continue
        j=b if p==a else a
        if mode=='carried':
            if n[p]-Q<FLOOR:
                out[p,n,r]+=amp; continue
            nn=list(n); nn[p]-=Q; nn[j]+=Q; nn=tuple(nn)
        elif mode=='catalyst':
            if min(n[a],n[b])<enable:
                out[p,n,r]+=amp; continue
            nn=n
        else:
            raise ValueError(mode)
        out[p,n,r]+=amp*cos(theta)
        out[j,nn,r]+=-1j*amp*sin(theta)
    out=clean(out)
    assert abs(norm(out)-norm(s))<TOL
    return out

def split(s,mode='carried',enable=FLOOR):
    return gate(gate(s,0,1,pi/4,mode,enable),0,2,pi/2,mode,enable)

def close(s,mode='carried',enable=FLOOR):
    return gate(gate(s,0,2,-pi/2,mode,enable),0,1,-pi/4,mode,enable)

def phase(s,phi):
    return {k:v*np.exp(1j*phi) if k[0]==1 else v for k,v in s.items()}

def dephase(s,index):
    by=defaultdict(dict)
    for k,v in s.items(): by[k[index]][k]=v
    return list(by.values())

def rho_pattern(s):
    by=defaultdict(lambda:np.zeros(3,complex))
    for (p,n,r),a in s.items(): by[n,r][p]+=a
    return sum((np.outer(v,v.conj()) for v in by.values()),np.zeros((3,3),complex))

def means(s):
    m=len(next(iter(s))[1]); n=np.zeros(m); r=n.copy()
    for (p,nn,rr),a in s.items(): n+=abs(a)**2*np.array(nn);r+=abs(a)**2*np.array(rr)
    return n/Q, r/Q

def prob(s,p):
    return sum(abs(v)**2 for k,v in s.items() if k[0]==p)

def prob_ens(ens,p):
    return sum(prob(s,p) for s in ens)

def draw(s,amount,p_write=1):
    # Joint isometry on prepared fresh-record subspace. If p_write<1,
    # coherent alternative of no draw vs full amount. No arm identities on stock.
    o=defaultdict(complex)
    for (p,n,r),a in s.items():
        assert p in (1,2) and r[p]==0 and n[p]-amount>=FLOOR
        if p_write<1: o[p,n,r]+=sqrt(1-p_write)*a
        nn=list(n);rr=list(r); nn[p]-=amount;rr[p]+=amount
        o[p,tuple(nn),tuple(rr)]+=sqrt(p_write)*a
    o=clean(o); assert abs(norm(s)-norm(o))<TOL; ledger(o)
    return o

def distributed_draw(s):
    # Chosen arm-independent stock debit: equal .125q at both arms.
    # This is a countermodel with common records, NOT a derived local P6 law.
    out=defaultdict(complex)
    for (p,n,r),a in s.items():
        nn=list(n); rr=list(r)
        for j in (1,2):
            nn[j]-=Q//8; rr[j]+=Q//8
        out[p,tuple(nn),tuple(rr)]+=a
    out=clean(out); ledger(out)
    assert abs(norm(out)-norm(s))<TOL
    return out

def final_instrument(s,eta=.6,ports=(0,1)):
    # Assumed detector readout: click in eligible local port, hold q,
    # release q-delta*q, retain delta*q. Null has no final commitment.
    # Existing arm records (if present) remain. Outcomes are exclusive.
    by=defaultdict(lambda:defaultdict(complex))
    for (p,n,r),a in s.items():
        eligible=p in ports and n[p]-Q>=FLOOR
        if eligible:
            held=Q; nn=list(n); rr=list(r)
            nn[p]-=held
            assert sum(nn)+sum(rr)+held==TOTAL
            nn[p]+=held-Q//4;rr[p]+=Q//4
            assert sum(nn)+sum(rr)==TOTAL and rr[p]>=r[p]
            by[p][p,tuple(nn),tuple(rr)]+=sqrt(eta)*a
            by['null'][p,n,r]+=sqrt(1-eta)*a
        else: by['null'][p,n,r]+=a
    by={k:clean(v) for k,v in by.items()}
    assert abs(sum(norm(x) for x in by.values())-norm(s))<TOL
    for x in by.values(): ledger(x)
    return by

def maxdiff(s,t):
    return max((abs(s.get(k,0)-t.get(k,0)) for k in s.keys()|t.keys()),default=0.)

s=start()
a=split(s)
ledger(a)
print('1. Carried stock: split arms (pattern, free units q, R units q, amplitude)')
for (p,n,r),v in sorted(a.items()):
    print(' ',p,np.array(n)/Q,np.array(r)/Q,complex(round(v.real,8),round(v.imag,8)))
assert abs(rho_pattern(a)[1,2])<TOL
assert maxdiff(close(a),s)<TOL
print(' reduced pattern coherence at intermediate cut:',abs(rho_pattern(a)[1,2]))
print(' full inverse error:',maxdiff(close(a),s))
print(' same gate, initially equal amounts: expectation shift from first rotation (q units)')
shift=means(gate(s,0,1,pi/4))[0]-means(s)[0]
print(' ',shift)
assert np.allclose(shift,[-.5,.5,0])
print(' bare P1 at the initial equal pair: zero net flux')
print()

print('2. Interference & monotone local record: identical split / inverse')
print(' case                         P(S) phi=0, pi/2, pi ; mean travel draw (q)')
cases={
 'carried coherent': [a],
 'carried classical stock':dephase(a,1),
 'sharp quarter draw':dephase(draw(a,Q//4),2),
 'weak full-q draw, p=1/4':dephase(draw(a,Q,.25),2),
 'distributed quarter draw':[distributed_draw(a)]
}
for name,ens in cases.items():
    pp=[prob_ens([close(phase(x,phi)) for x in ens],0) for phi in (0,pi/2,pi)]
    re=sum(sum(means(x)[1]) for x in ens)
    expected={'carried coherent':[1,.5,0],'carried classical stock':[.5,.5,.5],
              'sharp quarter draw':[.5,.5,.5],'weak full-q draw, p=1/4':[.875,.5,.125],
              'distributed quarter draw':[1,.5,0]}[name]
    assert np.allclose(pp,expected)
    for x in ens: ledger(x)
    print(f' {name:27s} '+', '.join(f'{j:.6f}' for j in pp)+f' ; {re:.6f}')
# Same expected amount at each arm for sharp vs weak draws.
sharp=cases['sharp quarter draw']; weak=cases['weak full-q draw, p=1/4']
def mean_R(ens): return sum((means(x)[1] for x in ens),np.zeros(3))
def var_R(ens):
    mean=sum(sum(means(x)[1]) for x in ens)
    return sum(abs(v)**2*(sum(k[2])/Q-mean)**2 for x in ens for k,v in x.items())
assert np.allclose(mean_R(sharp),mean_R(weak)) and np.allclose(mean_R(sharp),mean_R(cases['distributed quarter draw']))
assert np.isclose(var_R(sharp),0) and np.isclose(var_R(weak),.1875)
print('  equal mean R by arm:',mean_R(sharp))
print('  total R variances (q^2): sharp',var_R(sharp),'weak',var_R(weak))
print()

print('3. Same closed carried model with chosen final readout')
for phi in (0,pi/2,pi):
    ss=close(phase(a,phi)); rs=final_instrument(ss)
    probs={k:norm(v) for k,v in rs.items()}
    for k in (0,1,'null'): print(f'  phi/pi={phi/pi:.2f}, {k}={probs.get(k,0):.6f}',end=';')
    print()
    assert abs(sum(probs.values())-1)<TOL
# Only S monitored. On balanced phase, null changes output posterior.
ss=close(phase(a,pi/2)); rr=final_instrument(ss,ports=(0,))
pn=norm(rr['null']); p0=prob(rr['null'],0)/pn
print('  only S monitored: prior S=.5, null probability',pn,'posterior S',p0)
assert np.isclose(pn,.7) and np.isclose(p0,2/7)
print()

# Classical P1 stock comparator on pair S,A: q units; symmetric gross traffic
# b=0.2 if both above floor; otherwise zero. Chosen auxiliary continuous
# parameter; not a derivation from counts. No draws during P1 passing.
print('4. Classical P1 + budget-controlled catalyst + same final instrument')
xs=np.arange(2,7); G=np.zeros((len(xs),len(xs)))
for ix,x in enumerate(xs):
    y=8-x; J=log(x/y); b=.2 if min(x,y)>2 else 0
    plus=b+max(J,0); minus=b+max(-J,0)
    if ix>0: G[ix-1,ix]=plus
    else: assert plus==0
    if ix<len(xs)-1: G[ix+1,ix]=minus
    else: assert minus==0
    G[ix,ix]=-G[:,ix].sum()
    assert np.isclose(xs@G[:,ix],-J)
W=expm(G*1.0)
assert W.min()>=-TOL and np.allclose(W.sum(axis=0),1)
print('  exact generator conditional drift at n=(5,3):',xs@G[:,3])
print('  P1 initial equal n=(4,4): resulting distribution',np.round(W[:,2],8))
outs=defaultdict(float); before=0.
for x,p in zip(xs,W[:,2]):
    z=start(n=(int(x)*Q,int(8-x)*Q,4*Q))
    # feed-only catalyst, no stock transfer by coherent gate
    z=close(phase(split(z,'catalyst'),pi/2),'catalyst')
    assert abs(prob(z,0)-.5)<TOL
    before+=p*prob(z,0)
    for k,v in final_instrument(z).items(): outs[k]+=p*norm(v)
assert np.isclose(before,.5) and np.isclose(sum(outs.values()),1)
expected=.6*.5*(1-W[0,2])
assert np.isclose(outs[0],expected) and np.isclose(outs[1],expected)
print('  before readout: S probability',before)
print('  after readout:',{k:float(v) for k,v in outs.items()})
# Same gate optionally needs one spare q beyond floor at both ends.
# Compare stock distribution prior to gate vs after: order matters on shared stock.
theta=pi/4; prob_first=0.; prob_after=0.
for x,p in zip(xs,W[:,2]):
    z=start(n=(int(x)*Q,int(8-x)*Q,4*Q))
    prob_first+=p*prob(gate(z,0,1,theta,'catalyst',FLOOR+Q),1)
    prob_after+=p*prob(gate(s,0,1,theta,'catalyst',FLOOR+Q),1)
print('  shared-resource order: stock-update first P(A)',prob_first,'gate first P(A)',prob_after)
assert prob_after>prob_first
print()
print('  joint cycle: one P1 gross jump -> catalyst -> distributed draw -> receipt')
# Conditional on the next jump of the equal-stock pair, rates both .2,
# so directions have probability 1/2. No duration is asserted.
for base,third in [(4,4),(4.5,3)]:
    # Same total 12q; the second case has enough spare stock at both readouts.
    # The first case loses A eligibility in one branch because its draw uses .125q.
    fA=.5 if base==4 else 1.
    for phi in (0,pi/2,pi):
        outp=defaultdict(float); travel=0.; r_final=0.
        for x in [base-1,base+1]:
            z=start(n=(int(x*Q),int((2*base-x)*Q),int(third*Q)))
            z=split(z,'catalyst')
            z=distributed_draw(z)
            z=close(phase(z,phi),'catalyst')
            travel+=.5*sum(means(z)[1])
            for k,v in final_instrument(z).items():
                outp[k]+=.5*norm(v)
                if norm(v)>TOL: r_final+=.5*sum(means(v)[1])
        expectedS=.6*cos(phi/2)**2; expectedA=.6*fA*sin(phi/2)**2
        expected_null=1-expectedS-expectedA
        assert np.isclose(sum(outp.values()),1)
        assert np.isclose(outp['null'],expected_null) and np.isclose(outp[0],expectedS)
        assert np.isclose(outp[1],expectedA)
        assert np.isclose(travel,.25) and np.isclose(r_final,.25+.25*(expectedS+expectedA))
        print(f'    pair initial {base}q, phi/pi={phi/pi:.2f}, S={outp[0]:.6f}, A={outp[1]:.6f}, null={outp["null"]:.6f}, mean R={r_final:.6f} q')
print()

print('5. Disjoint vs overlapping event composition')
s4=start(n=(4*Q,)*4); s4=gate(s4,0,2,pi/4)
ab=gate(gate(s4,0,1,.37),2,3,.41)
ba=gate(gate(s4,2,3,.41),0,1,.37)
ledger(ab,total=16*Q); ledger(ba,total=16*Q)
assert maxdiff(ab,ba)<TOL
ab=gate(gate(s,0,1,.37),0,2,.41)
ba=gate(gate(s,0,2,.41),0,1,.37)
assert maxdiff(ab,ba)>1e-3
print('  distinct overlapping operations difference',maxdiff(ab,ba))
print('  disjoint operations commute (checked); supplied actual dependencies still required')
print()
print('6. Test a universal sharp amplitude-weighted classical record')
# Equal density matrix, two different ensembles; deterministic record per pure
# state of R_A = epsilon |psi_A|^2 is nonlinear as a record distribution.
z=[np.array([1.,0.]),np.array([0.,1.])]
x=[np.array([1.,1.])/sqrt(2),np.array([1.,-1.])/sqrt(2)]
def rho(ens): return sum(np.outer(v,v.conj()) for v in ens)/len(ens)
assert np.allclose(rho(z),rho(x))
epsilon=.25
for name,ens in [('basis',z),('superposition',x)]:
    record_values=np.array([epsilon*abs(v[0])**2 for v in ens])
    assert np.isclose(record_values.mean(),epsilon/2)
    print(' ',name,'R_A values',record_values,'mean',record_values.mean(),'variance',record_values.var())
assert np.isclose(np.var([epsilon*abs(v[0])**2 for v in z]),epsilon**2/4)
assert np.isclose(np.var([epsilon*abs(v[0])**2 for v in x]),0)
print('  same density operator, same mean, different classical record statistics')
print('\nAll desk checks passed.')
