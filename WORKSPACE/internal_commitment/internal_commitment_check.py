# Desk check: does a commitment inside a body touch the body's interference?
# A body of two parts on a line, its centre in two packets (two arms), its inside in a bound state.
# Update A: resolve in a basis that depends on the parts' separation only (commutes with the body's shift). No evolution: an illustration, not a test.
# Update B: resolve one part's own place on the line (what an outside engager fixed in place resolves).
# Read: the fringe visibility in the body's total momentum, outcomes unread (summed). Expected with no update: the overlap of the two arms' insides, exp(-shift^2/(4 w^2)).
import numpy as np
n=256; L=40.0; x=(np.arange(n)-n/2)*L/n; X1,X2=np.meshgrid(x,x,indexing='ij'); Xc=(X1+X2)/2; R=X1-X2
a=5.0; s=1.0; w=0.6
def state(shift):                       # shift: how far the inside differs between the arms (0: alike)
    g=lambda u: np.exp(-u**2/(2*s*s)); phi=lambda r,c: np.exp(-(r-c)**2/(2*w*w))
    psi=g(Xc-a)*phi(R,1.5+shift/2)+g(Xc+a)*phi(R,1.5-shift/2)
    return psi/np.sqrt((abs(psi)**2).sum())
def PK(parts):                          # total-momentum distribution of a mixture of unnormalised pure parts
    out=np.zeros(2*n-1)
    for p in parts:
        f=abs(np.fft.fftshift(np.fft.fft2(p)))**2
        for d in range(-(n-1),n): out[d+n-1]+=np.trace(f[:, ::-1],offset=d).real   # sum over k1+k2 = const
    return out/out.sum()
def contrast(P):                        # fringe visibility V in P(K) = env(K)(1 + V cos(2aK)): V = 2|sum P exp(2iaK)|
    K=(np.arange(len(P))-(n-1))*2*np.pi/L; return 2*abs((P*np.exp(2j*a*K)).sum())
def bins(coord,width):
    lab=np.floor(coord/width).astype(int); return [lab==k for k in np.unique(lab)]
print(f"{'inside differs by':>18} {'no update':>10} {'A: separation':>14} {'B: one part place':>18}")
for shift in (0.0,0.6,1.2):
    psi=state(shift)
    c0=contrast(PK([psi]))
    cA=contrast(PK([psi*m for m in bins(R,0.3)]))
    cB=contrast(PK([psi*m for m in bins(X1,2.0)]))
    print(f"{shift:18.1f} {c0:10.4f} {cA:14.4f} {cB:18.4f}   (overlap {np.exp(-shift**2/(4*w*w)):.4f})")
