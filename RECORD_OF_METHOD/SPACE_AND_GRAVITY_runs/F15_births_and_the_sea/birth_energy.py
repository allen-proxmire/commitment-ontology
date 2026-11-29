"""Energy a birth leaves in the sea, per born place (desk; the one-birth model of F13's folder, one dimension, two components).
Rules: the born place takes the mean of its neighbours (the appendix's clause for a passing pattern), old places unchanged,
normalised wave number by wave number; 'copy'; and the turned rule. New freedom filled in its best state.
Energy above the lowest state after the birth: dE = Tr[(P_filled - P_negative) H_new], in units of hbar c / l, mean over K."""
import numpy as np
r=0.5
def Hk(k): return np.array([[r*(1-np.cos(k)),np.sin(k)],[np.sin(k),-r*(1-np.cos(k))]])
def neg(k):
    w,v=np.linalg.eigh(Hk(k)); return v[:,0]
def run(rule):
    Ks=np.linspace(-np.pi,np.pi,4001)[1:-1]; pairs=[]; en=[]
    for K in Ks:
        k=K/2; kp=k+np.pi
        if rule=='mean of neighbours': lo=np.array([1+np.cos(k),1-np.cos(k)],complex)        # old places f, new = mean: components at k and k+pi
        elif rule=='copy': lo=np.array([(1+np.exp(-1j*k))/2,(1+np.exp(-1j*kp))/2])
        elif rule=='own state': lo=np.array([1,1],complex)
        lo=lo/np.linalg.norm(lo); hi=np.array([-lo[1].conj(),lo[0].conj()])
        Hn=np.zeros((4,4),complex); Hn[:2,:2]=Hk(k); Hn[2:,2:]=Hk(kp)
        w,v=np.linalg.eigh(Hn); PN=v[:,w<0]@v[:,w<0].conj().T
        f1=np.kron(lo,neg(K)); Wb=[np.kron(hi,[1,0]),np.kron(hi,[0,1])]
        A=np.array([[a.conj()@PN@b for b in Wb] for a in Wb]); ev,evec=np.linalg.eigh(A); f2=evec[0,-1]*Wb[0]+evec[1,-1]*Wb[1]
        PF=np.outer(f1,f1.conj())+np.outer(f2,f2.conj())
        pairs.append(2-np.trace(PF@PN).real); en.append(np.trace((PF-PN)@Hn).real)
    return np.mean(pairs),np.mean(en)
res={}
for rule in ('own state','mean of neighbours','copy'):
    p,e=run(rule); res[rule]=e; print("%-20s pairs per born place %.3f, energy left per born place %.3f hbar c / l"%(rule,p,e))
# what the expansion allows
hbarc=3.1615e-26; lP=1.616e-35; H0=2.2e-18; rho_cmb=4.2e-14; rho_c=7.7e-10
for mult in (6.5,10.0):
    l=mult*lP; u=hbarc/l**4
    print("l = %.1f l_P: hbar c / l^4 = %.1e J/m^3; births 3H per place per unit time, each leaving eps hbar c/l per kind, n kinds:" % (mult,u))
    print("     steady density (3/4) n eps hbar c / l^4; to stay under the microwave background (%.1e J/m^3): n eps < %.1e; with eps = %.2f (mean of neighbours), one kind: %.0e times the critical density" % (rho_cmb, rho_cmb/(0.75*u), res['mean of neighbours'], 0.75*res['mean of neighbours']*u/rho_c))
