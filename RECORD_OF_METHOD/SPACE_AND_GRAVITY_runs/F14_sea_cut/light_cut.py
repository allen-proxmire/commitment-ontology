"""What a field on the relations adds to the entropy of a flat cut (desk).
(a) One real component with nearest-neighbour hops, w^2 = sum 4 sin^2(k_i/2), lowest state: entropy per hop^2 of a cut.
(b) Light as a U(1) link field with charge in whole units: H = (e^2/2) sum n^2 + (1/2e^2) sum (curl A)^2, n whole numbers on links.
    If the flux through each severed relation is read as a label of the cut (the 'electric centre' reading), the cut carries the
    entropy of the distribution of those fluxes. In the Gaussian estimate, per hop^2:
        h = (1/2) < ln( 2 pi e Sigma(q) ) >_q ,  Sigma(q) = (1/2e^2) Int dk_x/2pi (kt_y^2 + kt_z^2)/|kt| ,  kt_i = 2 sin(k_i/2)."""
import numpy as np
def S_bos(w2,L):                       # w2: array over q3 of omega^2 on the chain's ring; block of L/2; two cuts
    nb=L//2; K=np.fft.ifft(np.sqrt(w2)); Ki=np.fft.ifft(1/np.sqrt(w2))   # complex for a tilted cut (the chain is then not mirror-symmetric)
    idx=(np.arange(nb)[:,None]-np.arange(nb)[None,:])%L
    X=0.5*Ki[idx]; P=0.5*K[idx]; nu=np.sqrt(np.clip(np.linalg.eigvals(X@P).real,0.25,None))
    f=lambda v: np.where(v>0.5+1e-12,(v+0.5)*np.log(v+0.5)-(v-0.5)*np.log(np.clip(v-0.5,1e-300,None)),0.0)
    return f(nu).sum()/2
cuts={'(100)':(lambda q1,q2,q:(q,q1,q2),1.0),'(110)':(lambda q1,q2,q:(q,q-q1,q2),np.sqrt(2)),'(111)':(lambda q1,q2,q:(q,q-q1,q-q1-q2),np.sqrt(3))}
def scalar(name,n,L):
    kmap,area=cuts[name]; qs=-np.pi+(np.arange(n)+0.37)*2*np.pi/n; q3=2*np.pi*np.arange(L)/L; tot=0
    for a in qs:
        for b in qs:
            kx,ky,kz=kmap(a,b,q3); tot+=S_bos(4*np.sin(kx/2)**2+4*np.sin(ky/2)**2+4*np.sin(kz/2)**2,L)
    return tot/n**2/area
print("(a) one real component, per hop^2:")
for name in cuts: print("   %s: %.4f (grid 16, ring 64)  %.4f (grid 24, ring 128)"%(name,scalar(name,16,64),scalar(name,24,128)),flush=True)
def edge(alpha,n=400,nx=2000):
    e2=4*np.pi*alpha; q=(np.arange(n)+0.5)*np.pi/n; kx=(np.arange(nx)+0.5)*2*np.pi/nx
    ty=4*np.sin(q/2)**2; T=ty[:,None]+ty[None,:]                                   # kt_y^2 + kt_z^2 on a quarter zone
    Sig=np.array([[ (T[i,j]/np.sqrt(T[i,j]+4*np.sin(kx/2)**2)).mean() for j in range(n)] for i in range(4,n,8)])/(2*e2)
    return 0.5*np.mean(np.log(2*np.pi*np.e*Sig)), Sig.mean(), (Sig<0.25).mean()
print("(b) light, flux through the severed relations as labels, Gaussian estimate, cut along a lattice plane:")
for name,al in (("1/137",1/137.036),("1/60",1/60.),("1/40",1/40.)):
    h,sm,frac=edge(al); print("   alpha = %-6s: h = %.3f per hop^2 (mean flux variance %.2f whole units^2; share of modes with variance < 1/4: %.3f)"%(name,h,sm,frac),flush=True)

# (c) Link fields with more than one component (colour's, the weak one's), one severed relation at a time.
# A severed relation is labelled by a representation R (dimension d, Casimir C). For the weak-coupling lowest state
# the labels are distributed as p_R ~ d^2 exp(-2 t C), and the cut gains  -sum p ln p  (which label)  +  sum p ln d
# (the label's own d states, shared across the cut): Donnelly 2012's two boundary terms.
# t is set by the same flux variance as light's: <C> = (number of components) x v, v = c0/(8 pi alpha), so t = 1/(4 v).
c0=8*np.pi*(1/137.036)*edge(1/137.036)[1]                       # v = c0/(8 pi alpha), from (b)
def link(group,alpha):
    v=c0/(8*np.pi*alpha); t=1/(4*v)
    if group=='U(1)':
        n=np.arange(-400,401); p=np.exp(-n**2/(2*v)); p/=p.sum(); p=p[p>0]; return -(p*np.log(p)).sum(),0.0,v
    if group=='SU(2)':
        j=np.arange(0,400)/2; d=2*j+1; C=j*(j+1)
    if group=='SU(3)':
        P,Q=np.meshgrid(np.arange(0,160),np.arange(0,160)); d=((P+1)*(Q+1)*(P+Q+2)/2).ravel(); C=((P*P+Q*Q+P*Q)/3+P+Q).ravel()
    p=d*d*np.exp(-2*t*C); p/=p.sum(); nz=p>0
    return -(p[nz]*np.log(p[nz])).sum(), (p*np.log(d)).sum(), (p*C).sum()
print("(c) one severed relation, label entropy + shared-states entropy (and the mean Casimir or variance):")
for g,al,nm in (('U(1)',1/55.,'1/55'),('U(1)',1/105.,'1/105'),('SU(2)',1/49.,'1/49'),('SU(3)',1/52.,'1/52'),('SU(2)',1/25.,'1/25'),('SU(3)',1/25.,'1/25'),('SU(2)',1/100.,'1/100'),('SU(3)',1/100.,'1/100')):
    a,b,c=link(g,al); print("   %-5s alpha = %-5s: %.2f + %.2f = %.2f   (%.1f)"%(g,nm,a,b,a+b,c))
