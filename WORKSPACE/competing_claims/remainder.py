"""Can one local extra comparison hide the newcomers' joint outcome?"""
from paths import walk,run,np,feed
from privacy import span,I
import carry
from setup_pair import S,U
from fractions import Fraction as Q

def groups(pulses):
    old=carry.step
    def step(t):
        return ((-1j*S if t==pulses[0] else 1j*S)@U if t in pulses else U)
    try:
        carry.step=step
        rows=walk(12,False)
    finally:
        carry.step=old
    return [(h,x,req,V.conj().T@V,run(h,feed)) for h,x,req,V in rows]

def classify(rows,threshold):
    B,L,H,T,Lt,Ht=[0j*I for i in range(6)]
    for h,x,req,E,y in rows:
        matched=len(req)>=4 and req[3]==10
        if matched:
            T+=E
        if y['bank'] is not None:
            B+=E
        elif y['waiting'][0] is not None:
            if x<threshold:
                L+=E
                if matched:
                    Lt+=E
            else:
                H+=E
                if matched:
                    Ht+=E
    return B,L,H,T,Lt,Ht

def axis(E):
    return [E[0,0].real-E[1,1].real,2*E[0,1].imag]

def fit(B,L,H,*args):
    return np.linalg.solve(np.array([axis(L),axis(H)]).T,-np.array(axis(B)))

def score(weights,data):
    l,h=weights
    B,L,H,T,Lt,Ht=data
    one=B+l*L+h*H
    P=I-one/2
    u,v=np.linalg.eigh(T)
    inv=(v/np.sqrt(u))@v.conj().T
    inside=I-inv@(l*Lt+h*Ht)@inv/2
    return [np.trace(P).real/2,span(P),span(I-one),span(inside),span(l*L+h*H)]

def fmt(row):
    return [round(float(x),11) for x in row]

def main():
    rows=groups((1,4))
    print('post hoc threshold sweep, A win weights and feasibility')
    for t in (Q(1,20),Q(1,10),Q(1,8),Q(1,5),Q(1,4),Q(3,10),Q(2,5)):
        w=fit(*classify(rows,t))
        print(str(t),*fmt(w),bool(min(w)>=0 and max(w)<=1))
    data=classify(rows,Q(1,10))
    w=fit(*data)
    assert min(w)>0 and max(w)<1
    B,L,H=data[:3]
    # Verify each of the joint effects for the newcomers, including real
    # off-diagonal terms omitted from the two-equation fit.
    exactly_one=B+w[0]*L+w[1]*H
    for E in (exactly_one/2,exactly_one/2,I-exactly_one):
        assert np.linalg.norm(E-I*np.trace(E)/2)<1e-12
        assert np.linalg.eigvalsh(E).min()>0
    print('pulse dates, mean P win, P span, both span, P conditional span (A4 at 10), A win span')
    for pulse in [(1,4),(2,5),(3,6),(1,5),(2,4),(1,3),(2,6)]:
        g=classify(rows if pulse==(1,4) else groups(pulse),Q(1,10))
        print(pulse,*fmt(score(w,g)))
    for digits in (2,3,4,6):
        print('digits, P span',digits,fmt(score(w.round(digits),data))[1])
if __name__=='__main__':
    main()
