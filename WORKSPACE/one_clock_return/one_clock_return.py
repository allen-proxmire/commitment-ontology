"""One-site return experiments on the periodic three-dimensional C6 walk.

From the repository root:
OPENBLAS_NUM_THREADS=1 python WORKSPACE/one_clock_return/one_clock_return.py
"""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_d_reciprocal"))
from three_d_checks import ALPHA, BETA

R = .5
norm = np.linalg.norm


def site(x, n):
    return (np.arange(n) == x).astype(float)


def ops(n, ky, kz, m, twist=0.):
    # Link x runs from x to x+1. The seam twist is only for winding analysis.
    T = np.roll(np.eye(n, dtype=complex), -1, axis=0)
    T[-1, 0] = np.exp(1j*twist)
    C = (T+T.conj().T)/2
    S = (T-T.conj().T)/(2j)
    eye = np.eye(n)
    M = m*eye + R*((3-np.cos(ky)-np.cos(kz))*eye-C)
    H = np.kron(S,ALPHA[0]) + np.kron(M,BETA) + np.kron(
        eye, np.sin(ky)*ALPHA[1]+np.sin(kz)*ALPHA[2])
    J = np.kron(S @ (C+R*M),np.eye(4))
    return H, S, J


def anti(a,b):
    return (a@b+b@a)/2


def variations(H,S,J,b):
    # b is an x-link profile invariant in the transverse planes.
    # Site averaging and centered curl for P7f. Curl vanishes here.
    V = np.kron(anti(S, np.diag((b+np.roll(b,1))/2)), np.eye(4))
    # b = mean(b) + forward gradient of a, with a(0)=0.
    a = np.r_[0.,np.cumsum(b-b.mean())[:-1]]
    assert norm(np.roll(a,-1)-a-(b-b.mean())) < 1e-12
    Q = anti(H, np.diag(np.repeat(a,4)))
    G = J*b.mean()+1j*(H@Q-Q@H)
    return V,G,Q


def ports(n):
    w = np.zeros((4*n,2), complex)
    w[0] = [1,1]
    w[3] = [1,-1]
    w /= np.sqrt(2)
    assert norm(ALPHA[0]@w[:4]-w[:4]*np.array([1.,-1.])) < 1e-12
    return w


def exact_moments(n=12):
    H,S,J = ops(n,.41,.27,.3)
    w = ports(n)
    for r in (3,4,5):
        a = site(r,n)
        V,G,Q = variations(H,S,J,np.roll(a,-1)-a)
        f = w.copy()
        df = np.zeros_like(w)
        dg = np.zeros_like(w)
        d = r-1
        for j in range(1,2*d+1):
            df = H@df+V@f
            dg = H@dg+G@f
            f = H@f
            pred = 0 if j < 2*d else ((1-R*R)/4)**(d-1)/8
            assert norm(w.conj().T@df-np.diag([pred,-pred])) < 1e-10
            assert norm(w.conj().T@dg) < 1e-10
        print(f"  clock plane {r}: first moment n={2*d}, derivative + port={pred:.12g}, minus port opposite")


def spectral(H,w,t,variations):
    # Return A, positive-band return B, and local empty-band weight g.
    # Differentiate the spectral projector as well as propagation.
    e,U = eigh(H,driver="evd")
    assert min(abs(e)) > 1e-6
    c = U.conj().T@w
    phase = np.exp(-1j*np.outer(t,e))
    step = (e>0).astype(float)
    vals = np.stack([phase,phase*step,np.broadcast_to(step,phase.shape)],axis=1)
    baseline = vals @ abs(c)**2
    if not variations:
        return baseline, []
    der = vals * np.array([-1j*x for x in t])[:,None,None]
    der[:,2,:] = 0
    delta = e[:,None]-e[None,:]
    same = abs(delta)<1e-10
    divdiff = (vals[:,:,:,None]-vals[:,:,None,:])/np.where(same,1.,delta)
    divdiff = np.where(same,der[:,:,:,None],divdiff)
    out = []
    for V in variations:
        X = U.conj().T@V@U
        Y = (c.conj()[:,None,:]*X[:,:,None])*c[None,:,:]
        out.append((divdiff.reshape(-1,len(e)**2)@Y.reshape(-1,2)).reshape(baseline.shape))
    return baseline, out


def run(n, m, t, profiles, twist=0., finite=False, ny=None):
    # Localized transverse ports require a coherent average over ALL transverse
    # momenta before squaring the amplitudes. No one-dimensional truncation.
    ny = n if ny is None else ny
    w = ports(n)
    base = np.zeros((len(t),3,2),complex)
    deriv = np.zeros((2*len(profiles),*base.shape),complex)
    eps = 1e-4
    check = np.zeros((2,2,*base.shape),complex)
    for ky in 2*np.pi*np.fft.fftfreq(ny):
        for kz in 2*np.pi*np.fft.fftfreq(ny):
            H,S,J = ops(n,ky,kz,m,twist)
            variations_ = []
            for b in profiles:
                V,G,Q = variations(H,S,J,b)
                variations_.extend([V,G])
                if abs(b.sum())<1e-12:
                    assert norm(Q@w)<1e-12
            b0,d0 = spectral(H,w,t,variations_)
            base += b0
            deriv += np.array(d0)
            if finite:
                for i,V in enumerate(variations_[:2]):
                    for j,sign in enumerate([1,-1]):
                        check[i,j] += spectral(H+sign*eps*V,w,t,[])[0]
    base /= ny**2
    deriv /= ny**2
    if finite:
        err = np.max(abs((check[:,0]-check[:,1])/(2*eps*ny**2)-deriv[:2]))
        print(f"  independent central difference, max amplitude derivative error={err:.3e}")
        assert err<1e-7
    return base,deriv


def probabilities(base,deriv):
    A = base[:,0,:]
    dA = deriv[:,:,0,:]
    return abs(A)**2, 2*(A.conj()*dA).real


def local_switches():
    """Verify both pulse formulas in an explicit occupied-band calculation."""
    n=9
    H,S,J = ops(n,.15,-.13,.3)
    a=site(3,n)
    V,G,Q=variations(H,S,J,np.roll(a,-1)-a)
    w=ports(n)[:,0]
    t=7.
    H=H+.02*V
    e,u=eigh(H)
    evolution=(u*np.exp(-1j*t*e))@u.conj().T
    occupied=u[:,e<0]@u[:,e<0].conj().T
    positive=np.eye(4*n)-occupied
    A=w.conj()@evolution@w
    B=w.conj()@evolution@positive@w
    g=w.conj()@positive@w
    from scipy.linalg import block_diag, expm
    mixing=np.zeros((4*n+1,4*n+1),complex)
    mixing[:-1,-1]=w
    mixing[-1,:-1]=w.conj()
    def detect(theta,z,load):
        pulse=expm(-1j*theta*mixing)
        W=pulse@block_diag(evolution,z)@pulse
        rho=block_diag(occupied,load)
        return (W@rho@W.conj().T)[-1,-1].real
    full=detect(np.pi/2,1,1)-detect(np.pi/2,1,0)
    # Difference of empty-port probabilities for detector phases 0 and pi.
    theta=.12
    c=np.cos(theta)
    phase=detect(theta,-1,1)-detect(theta,1,1)
    expect=4*np.sin(theta)**2*c*(B+(c-1)*A*g).real
    err=max(abs(full-abs(A)**2),abs(phase-expect))
    print(f"  explicit filled-band detector, two pulse-identity errors <= {err:.2e}")
    assert err < 1e-12


def exact_gradient():
    """Check G4 from the independent Fourier vertex including endpoint changes."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relation_variation"))
    from relation_variation import analytic
    from scipy.linalg import expm
    n=9
    ky,kz=.31,.16
    H,S,J=ops(n,ky,kz,.3)
    w=ports(n)
    a=np.sin(2*np.pi*np.arange(n)/n)
    b=np.roll(a,-1)-a
    _,G,Q=variations(H,S,J,b)
    k=2*np.pi*np.fft.fftfreq(n)
    F=np.kron(np.exp(-1j*np.outer(k,np.arange(n)))/np.sqrt(n),np.eye(4))
    def by_vertex(profile):
        out=np.zeros_like(H)
        for i,x in enumerate(k):
            for j,y in enumerate(k):
                flux=analytic(np.array([x,ky,kz]),np.array([y,ky,kz]),.3,R)[1][0]
                coeff=np.mean(profile*np.exp(-1j*(x-y)*(np.arange(n)+.5)))
                out[4*i:4*i+4,4*j:4*j+4]=coeff*flux
        return F.conj().T@out@F
    err=max(norm(G-by_vertex(b)),norm(variations(H,S,J,site(3,n))[1]-by_vertex(site(3,n))))
    U=expm(-1j*6*H)
    D=expm(-1j*.14*Q)
    shifted=expm(-1j*6*(D@H@D.conj().T))
    same=norm((D@w).conj().T@shifted@(D@w)-w.conj().T@U@w)
    fixed=norm(w.conj().T@(shifted-U)@w)
    print(f"  independent G4 vertex error={err:.2e}, transformed endpoint error={same:.2e}, "
          f"incorrectly fixed ports={fixed:.7g}")
    assert err<1e-11 and same<1e-11 and fixed>1e-5


def positive_readout(base,ds,theta=.12):
    A,B,g=base.transpose(1,0,2)
    dA,dB,dg=ds.transpose(2,0,1,3)
    c=np.cos(theta)
    fac=4*np.sin(theta)**2*c
    return fac*(B+(c-1)*A*g).real,fac*(dB+(c-1)*(dA*g+A*dg)).real


def independent_cube():
    """Real-space single-site evolution without momentum blocks or spectral sums."""
    from scipy import sparse as sp
    from scipy.sparse.linalg import expm_multiply
    n=12
    size=n**3
    eye=sp.eye(size,format="csr")
    H=sp.kron(eye,(.3+3*R)*BETA,format="csr")
    for axis in range(3):
        neighbor=np.roll(np.arange(size).reshape((n,)*3),-1,axis=axis).ravel()
        T=sp.csr_matrix((np.ones(size),(np.arange(size),neighbor)),shape=(size,size))
        sin=(T-T.T)/(2j)
        if not axis:
            sin_x=sin
        H+=sp.kron(sin,ALPHA[axis])-sp.kron((T+T.T)*.5,R*BETA)
    x=np.arange(size)//(n*n)
    a=site(3,n)
    b=np.roll(a,-1)-a
    speed=sp.diags(((b+np.roll(b,1))/2)[x])
    V=sp.kron(anti(speed,sin_x),sp.eye(4),format="csr")
    init=np.zeros(8*size,complex)
    init[:4]=ports(1)[:,0]
    gen=sp.bmat([[H,None],[V,H]],format="csr")
    result=expm_multiply(-22j*gen,init,traceA=0)
    return 2*(np.conj(init[:4].conj()@result[:4])*(init[:4].conj()@result[4*size:4*size+4])).real


def continuous_receiver():
    """Autonomous source at tag 0, continuous absorption at tag 1.

    Work in real space on a ring of doubled length, which unfolds the tag.
    One localized source excitation versus an empty source, same bath.
    """
    from scipy import sparse as sp
    from scipy.sparse.linalg import expm_multiply
    n=12
    size=2*n**3
    sites=np.arange(size).reshape((2*n,n,n))
    H=sp.kron(sp.eye(size),(.3+3*R)*BETA,format="csr")
    for axis in range(3):
        neighbor=np.roll(sites,-1,axis=axis).ravel()
        T=sp.csr_matrix((np.ones(size),(np.arange(size),neighbor)),shape=(size,size))
        sin=(T-T.T)/(2j)
        if not axis:
            sin_x=sin
        H+=sp.kron(sin,ALPHA[axis])-sp.kron((T+T.T)*.5,R*BETA)
    x=(np.arange(size)//(n*n))%n
    a=site(3,n)
    b=np.roll(a,-1)-a
    V=sp.kron(anti(sp.diags(((b+np.roll(b,1))/2)[x]),sin_x),sp.eye(4),format="csr")
    Q=anti(H,sp.diags(np.repeat(a[x],4)))
    G=(1j*(H@Q-Q@H)).tocsr()
    dim=4*size+1
    rate=.1
    def local(port,j):
        return sp.kron(sp.csr_matrix(([1.],([j],[0])),shape=(size,1)),
                       sp.csr_matrix(port[:,None]),format="csr")
    def evaluate(port,variation):
        launch=local(port,0)
        read=local(port,size//2)
        assert norm((Q@launch).data)+norm((Q@read).data)<1e-12
        K=sp.bmat([[H-.5j*rate*(read@read.conj().T),.35*launch],
                   [.35*launch.conj().T,sp.csr_matrix([[1.]])]],format="csr")
        W=sp.block_diag((variation,sp.csr_matrix((1,1))),format="csr")
        gen=sp.bmat([[K,None],[W,K]],format="csr")
        state=np.zeros(2*dim,complex)
        state[dim-1]=1
        series=expm_multiply(-1j*gen,state,start=0.,stop=24.,num=13,traceA=-2j-rate)
        y,dy=series[:,:dim],series[:,dim:]
        loss=1-np.sum(abs(y)**2,axis=1)
        slope=-2*np.sum(y.conj()*dy,axis=1).real
        assert min(np.diff(loss)) > -1e-12
        if variation is V and port[3].real>0:
            # Compare the derivative against direct evolution with both signs.
            eps=1e-3
            def final_loss(sign):
                amp=expm_multiply(-24j*(K+sign*eps*W),state[:dim],traceA=-24j-12*rate)
                return 1-np.vdot(amp,amp).real
            err=abs((final_loss(1)-final_loss(-1))/(2*eps)-slope[-1])
            print(f"  continuous receiver, count 12 central-difference error={err:.3e}")
            assert err<1e-9
        return loss,slope
    wp,wm=ports(1).T
    print("Autonomous source and continuous odd-winding receiver (m=.3)")
    p,dp=evaluate(wp,V)
    m,dm=evaluate(wm,V)
    g,dg=evaluate(wp,G)
    for tick in [8,10,11,12]:
        print(f"  count {tick}, cumulative loss={p[tick]:.10g}, "
              f"slopes P7f +/-, G4={dp[tick]:.10g}, {dm[tick]:.10g}, {dg[tick]:.3e}")
    assert max(abs(p-m))<1e-11 and max(abs(p-g))<1e-11
    assert max(abs(dp+dm))<1e-10 and max(abs(dp))>1e-9 and max(abs(dg))<1e-11


def main():
    print("Local controls")
    exact_moments()
    local_switches()
    exact_gradient()
    n=12
    # One rest clock at rate .5 in the chosen units.
    ticks=np.array([4,8,9,10,11,12])
    t=2.*ticks
    a=site(3,n)
    grad=np.roll(a,-1)-a
    loop=site(3,n)
    # A smoother, asymmetric label profile with zero and flat endpoints.
    smooth=np.zeros(n)
    smooth[2:9]=np.sin(np.arange(7)*np.pi/6)**4
    b2=np.roll(smooth,-1)-smooth
    profiles=[grad,loop,b2]
    assert abs(sum(grad))<1e-14 and abs(sum(b2))<1e-14 and sum(loop)==1
    assert all(norm(b[[0,-1]]) < 1e-14 for b in profiles)
    for m in [.3,.1,.01]:
        print(f"12^3 localized single port, m={m}, r={R}")
        base,ds=run(n,m,t,profiles,finite=(m==.3))
        P,D=probabilities(base,ds)
        ram,dr=positive_readout(base,ds)
        assert np.max(abs(P[:,0]-P[:,1])) < 1e-12
        assert np.max(abs(D[:,:,0]+D[:,:,1])) < 1e-11
        assert np.max(abs(ds[[1,5]]))<1e-10
        print("  count, baseline contrast, + direction slopes: gradient P7f/G4, winding P7f/G4")
        for i,count in enumerate(ticks):
            print(f"  {count:2d}  {P[i,0]:.10g}  "+"  ".join(f"{v:.9g}" for v in D[:4,i,0]))
        i=4
        print(f"  count 11, minus direction gradient P7f={D[0,i,1]:.9g}, "
              f"direction-difference slope={D[0,i,0]-D[0,i,1]:.9g}")
        print(f"  smooth gradient at count 11, P7f/G4={D[4,i,0]:.9g}/{D[5,i,0]:.3e}")
        print(f"  occupied-port phase contrast at 11={ram[i,0]:.9g}, "
              f"gradient slopes P7f/G4={dr[0,i,0]:.9g}/{dr[1,i,0]:.3e}")
        assert min(abs(D[0,i,0]),abs(D[2,i,0]),abs(D[3,i,0]),abs(dr[0,i,0])) > 1e-9
        if m==.3:
            sparse_slope=independent_cube()
            print(f"  independent 6912-component real-space check error={abs(sparse_slope-D[0,i,0]):.3e}")
            assert abs(sparse_slope-D[0,i,0]) < 1e-10
        # Odd winding from a coherent two-valued seam marker.
        anti_base,anti_ds=run(n,m,t,profiles,twist=np.pi)
        odd,do=probabilities((base-anti_base)/2,(ds-anti_ds)/2)
        print(f"  marked odd return at 11={odd[i,0]:.10g}, gradients P7f/G4="
              f"{do[0,i,0]:.9g}/{do[1,i,0]:.3e}, winding P7f/G4="
              f"{do[2,i,0]:.9g}/{do[3,i,0]:.9g}")
        assert abs(do[0,i,0])>1e-8 and abs(do[1,i,0])<1e-10
        assert np.max(abs(do[:,:,0]+do[:,:,1]))<1e-10
    continuous_receiver()
    print("All checks passed. Derivatives are per unit profile amplitude.")


if __name__ == "__main__":
    main()
