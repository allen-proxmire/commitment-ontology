"""One birth, every link at once, mode by mode (desk model).
Before: places joined at length 2 (coarse wave number K). After: a place born at each midpoint, joined at length 1
(fine wave numbers k = K/2 and k + pi). The field before is in its lowest state (negative-energy states filled).
A birth rule = an isometry V (old places -> new places) plus a rule for the new freedom W (the part V does not reach).
Count: pairs per born place measured against the lowest state after, = 2 - Tr(P_filled P_negative) averaged over K."""
import numpy as np
r=0.5
def negspinor(k,scale=1.0):
    a=np.sin(k); c=r*(1-np.cos(k)); E=np.hypot(a,c)
    if E<1e-14: return np.array([0,1.0],complex)
    v=np.array([E+c,a],complex); v/=np.linalg.norm(v); return np.array([-v[1],v[0]])
def filt(name):
    s3=np.sqrt(3)
    if name=='own state (F13-like)': return None
    if name=='copy (2 places)': return np.array([1,1])/np.sqrt(2)
    if name=='4 places': return np.array([1+s3,3+s3,3-s3,1-s3])/(4*np.sqrt(2))
    if name=='6 places': return np.array([0.33267055295008,0.80689150931109,0.45987750211849,-0.13501102001025,-0.08544127388203,0.03522629188571])
    if name=='8 places': return np.array([0.23037781330889,0.71484657055291,0.63088076792986,-0.02798376941686,-0.18703481171909,0.03084138183556,0.03288301166689,-0.01059740178507])
def run(name,rotate):
    h=filt(name); Ks=np.linspace(-np.pi,np.pi,4001)[1:-1]; out=[]
    for K in Ks:
        k=K/2; kp=k+np.pi
        if h is None: lo=np.array([1,1])/np.sqrt(2); hi=np.array([1,-1])/np.sqrt(2)          # old places only / new places only
        else:
            n=np.arange(len(h)); H=lambda q: np.sum(h*np.exp(-1j*q*n))/np.sqrt(2)
            lo=np.array([H(k),H(kp)]); g=(-1)**n*h[::-1]; Gf=lambda q: np.sum(g*np.exp(-1j*q*n))/np.sqrt(2); hi=np.array([Gf(k),Gf(kp)])
        Nf=np.zeros((4,4),complex)                                   # basis: (k, k+pi) x spinor
        for i,q in enumerate((k,kp)):
            u=negspinor(q); e=np.zeros(4,complex); e[2*i:2*i+2]=u; Nf+=np.outer(e,e.conj())
        uc=negspinor(K)
        if rotate:        # V turns each old state to the new state of the same sign, wave number by wave number; the new freedom likewise
            f1=np.concatenate([lo[0]*negspinor(k),lo[1]*negspinor(kp)]); f2=np.concatenate([hi[0]*negspinor(k),hi[1]*negspinor(kp)])
            f1/=np.linalg.norm(f1); f2/=np.linalg.norm(f2); assert abs(f1.conj()@f2)<1e-12
            v=2-(f1.conj()@Nf@f1).real-(f2.conj()@Nf@f2).real; out.append((v,v,1-(f1.conj()@Nf@f1).real)); continue
        f1=np.kron(lo,uc); f1/=np.linalg.norm(f1)
        Wb=[np.kron(hi,np.array([1,0])),np.kron(hi,np.array([0,1]))]; Wb=[w/np.linalg.norm(w) for w in Wb]
        A=np.array([[w1.conj()@Nf@w2 for w2 in Wb] for w1 in Wb]); best=np.linalg.eigvalsh(A)[-1]; sz=A[1,1].real
        base=(f1.conj()@Nf@f1).real
        out.append((2-base-best,2-base-sz,1-base))
    out=np.array(out); small=np.abs(Ks)<0.05
    return out.mean(0), out[small].mean(0), out
print("%-22s %-9s | pairs per born place: new freedom best-filled / sigma_z=-1 filled | of which old waves | same for long waves |K|<0.05"%("rule","spinor"))
for name in ('own state (F13-like)','copy (2 places)','4 places','6 places','8 places'):
    for rot in (False,True):
        m,s,_=run(name,rot); print("%-22s %-9s | %.4f / %.4f | %.4f | %.2e"%(name,"turned" if rot else "kept",m[0],m[1],m[2],s[0]))

# how far the turned rule reaches: the weight with which an old place n new places away enters, F(k) = h(k) Rot((theta_new(k) - theta_old(2k))/2)
kk=np.linspace(-np.pi,np.pi,16384,endpoint=False)
th=lambda q: np.arctan2(r*(1-np.cos(q)),np.sin(q))
for name in ('copy (2 places)','4 places','8 places'):
    h=filt(name); n=np.arange(len(h)); Hk=(h[None,:]*np.exp(-1j*kk[:,None]*n[None,:])).sum(1)/np.sqrt(2); d=(th(kk)-th(2*kk))/2
    c=np.sqrt(np.abs(np.fft.ifft(Hk*np.cos(d)))**2+np.abs(np.fft.ifft(Hk*np.sin(d)))**2)
    print("reach of the turned rule, %-16s weight n places away: "%name+", ".join("n=%d: %.1e"%(m,max(c[m],c[-m])) for m in (4,8,16,32,64)))
