# Calculation details and scope

[Plain-language results](COMPARISON.md) · [Prior one-state solver](../local_beat/size.py) · [CO rules](../../TECHNICAL_APPENDIX.md)

## Local readout

Use $c=\hbar=\ell=1$, static $N=1-h$, $W=1/N$, zero shift and a periodic one-dimensional lattice. This extrapolates the prescribed static stretch for the stress tests. It does not establish the exterior solution. In each internal channel the Hamiltonian consists of the free operator

$$
H_0=N\left[\frac{\sin k}{W}X+\left(m+\frac{r(1-\cos k)}{W}\right)Z\right]
$$

and an upper-component attraction $-NgW^{-p}$ at site zero. Here $X,Z$ are Pauli matrices and $r=1/2$. The two channels form one block diagonal Hamiltonian. For scale $s$ the two clocks have parameters

| Device | $m$ | Channel strengths |
|---|---:|---|
| A | $s$ | 0.35, 0.50 |
| B | $2s$ | 0.50, 0.70 |

The two binding laws are $p=1$ and $p=0$. The integrated strength in $H/N$ is $gW^{1-p}$. Each channel has a positive mode in the gap for the cases tested. With $a=m+r(1-\cos k)/W$, $b=\sin k/W$ and $e=E/N$, its equation is

$$
1=gW^{-p}\left\langle\frac{a+e}{a^2+b^2-e^2}\right\rangle_k.
$$

It follows by applying the free resolvent to the one-site source and matching the upper amplitude at zero. The two-component mode is the normalized inverse transform with numerators $(a+e,b)$ over the same denominator. Choose its upper center amplitude $z_i$ positive. In an equal coherent preparation of the orthogonal channels, projection onto the upper component at the center in the symmetric channel gives

$$
P(t)=\frac14\left|z_1 e^{-iE_1t}+z_2 e^{-iE_2t}\right|^2.
$$

For sampling interval $D$, the first differences $d_j$ obey $d_{j-1}+d_{j+1}=2\cos(\omega D)d_j$. We estimate the coefficient by least squares and take the principal arccosine. This requires nonzero contrast and $0<\omega D<\pi$. We take 8,193 readings at $D=10$ and check against $|E_1-E_2|$. The direct test applies a sparse real-space matrix exponential to both initial vectors on a 512-site ring for 61 times up to 600. It agreed with the reconstructed probabilities within $7\times10^{-16}$ for $m=0.05,N=0.9,p=1$.

The local check finds 64 successive maxima of B by parabolic interpolation on a fine grid. It reads A at those times and fits the same recurrence with interval one B cycle. The comparison uses prior knowledge that A is slower than half the rate of B. Otherwise sampling once per B period would alias some frequencies. Halving the interpolation grid step from 4 to 2 changed the inferred ratios by less than $2\times10^{-10}$. The numerical peak finder uses a time grid. Only the ordered A readings enter the ratio estimator. This ideal calculation omits statistical projection noise, preparation errors and detector dynamics.

Each channel has mean square proper radius $L_i^2=W^2\sum_j \min(j,n-j)^2\|\psi_i(j)\|^2$. Orthogonality gives the device width $L=\sqrt{(L_1^2+L_2^2)/2}$ independent of relative phase. The coordinate speed used for the light comparison is $N/W$, so the reference time to cross $L/W$ sites is $L/N$. The dimensionless product is $\omega L/N$.

## Why one binding law has the desired limit

The finite matrix satisfies the exact rescaling

$$
H(N,W,m,g,p)=\frac{N}{W}H(1,1,mW,gW^{1-p},p).
$$

We tested the energy, normalized vector and width under this change separately. The maximum discrepancy was below $6\times10^{-15}$. Write $M=mW$ and $G=gW^{1-p}$. In the broad-state limit the flat energy in the expression above is proportional to $M$, and the width in sites is proportional to $1/M$. For $p=1$, $G$ stays fixed, so the frequency is proportional to $N$ and the proper width stays fixed. For $p=0$, $G$ changes and both observables can change.

### Evaluating the limiting coefficients

Take the ring to infinity before sending $M$ to zero. Write the flat energy as $Mx$ with $0<x<1$ and $d=1-\cos k$. The matching integral in flat variables is

$$
G^{-1}=\int_{-\pi}^{\pi}\frac{M(1+x)+rd}{\sin^2 k+(M+rd)^2-M^2x^2}\frac{dk}{2\pi}.
$$

The $rd$ term has a bounded integrand for $r>0$. At $M=0$ it reduces almost everywhere to $r/[1+\cos k+r^2(1-\cos k)]$, whose mean is $1/2$ by the tangent half-angle substitution. This short-distance contribution survives even for broad states.

In the term with numerator $M(1+x)$, the part away from zero vanishes. Near zero set $k=Mq$. The limiting integral of $(1+x)/(q^2+1-x^2)$ with measure $dq/(2\pi)$ gives $\tfrac12\sqrt{(1+x)/(1-x)}$. The limit holds on compact subintervals of $0<x<1$ by comparison with an integrable multiple of $1/(1+q^2)$. The positive-gap matching function is increasing in energy, and for the tested $0<G<1$ the limiting root is interior. Bracketing that root gives

$$
t=2/G-1,\qquad x=(t^2-1)/(t^2+1).
$$

The broad tail decays in amplitude as $\exp[-M\sqrt{1-x^2}|j|]$ to leading order. This follows from the nearby pole of the same denominator at imaginary $k$. The other pole for $r=1/2$ remains at lattice scale. The broad tail has nonzero coefficient and dominates the norm and second moment. Squaring the tail and integrating gives the leading proper width $1/[m\sqrt{2(1-x^2)}]$. Each energy in reference units tends to $Nm x$ at leading order. Device frequencies use the difference between the two such energies.

At $N=0.9$ the resulting limiting ratios for integrated binding are 0.9 for each rate and 1 for each proper width. For fixed per-site binding the limiting rate ratios are 1.166605 and 1.149568, and the width ratios are 0.891658 and 0.904399. The scale sweep checks these asymptotics by growing the ring as $160/s$ and decreasing $s$ to 0.000625. It does not imply that arbitrary extended interactions have this limit.

For the weak perturbation check we differentiate $\ln(\omega_A/\omega_B)$ with respect to $h$ at zero using $N=1\pm\epsilon$ as mathematical probes. The $N>1$ side is an analytic continuation for differentiation only. The change in slope between $\epsilon=0.001$ and 0.0005 was below $10^{-6}$. Direct spectral gaps avoid cancellation in the sampled time estimator. The ratios are properties of these models. The lattice scale and atomic couplings required for an experimental prediction have not been supplied.

## Threshold and memory

A common shift $H\mapsto H+C I$ multiplies the whole projected amplitude by $\exp(-iCt)$, which leaves its probability unchanged. This is an isolated-sector comparison holding the background fixed. No claim is made that changing a physical gravitational source leaves its field unchanged. A detector referencing another sector would need its coupling and phase reference specified. The threshold examples take one period $T=2\pi/\omega$ and a separate resting chain with zero initial residue and count $\lfloor NmT/\lambda\rfloor$. None of these counts enter the device Hamiltonian.

## A single processing slot

There are four states, ready or busy with a remembered label free or held. From either ready state a free contact sets busy-free at rate $kF$ and a held contact sets busy-held at rate $kH$. A busy state becomes ready at rate $\mu=1$ with the label unchanged. The remembered free indicator is the output. At constant offers its mean is $F/(F+H)$ because the race between contacts selects that fraction and service duration is label independent.

For each constant interval, exponentiate the row generator augmented with a last column for the output and a zero last row. The extra column integrates mean exposure. Multiply the matrices in order and solve for the stationary distribution at the start of the cycle. At very short dwell times the product has the time-averaged generator to first order. With (1,3) and (6,2) the limiting fraction is $7/12$ at any fixed finite $k$. In contrast, at fixed dwell and $k$ tending to infinity each release immediately refreshes the label according to that instant's free fraction. The mean then satisfies $\dot u=\mu(f-u)$ and the closed-cycle exposure error vanishes. The order of these two limits matters.

The exposure variance over time $T$ uses $2\int_0^T(T-t)\mathrm{Cov}(Y_0,Y_t)\,dt$ in stationarity. At $F=H=4,k=1/8,\mu=1$ the probability of no new contact by time $t$ is $e^{-t}(1+t/2)$. Multiplying by $1/4$ gives the covariance, independently checking the matrix calculation. Service time, memory, and their uncharged maintenance are assumptions. This gate test is separate from the prescribed static wave calculation.

## Reproduction

Run from this directory with assertions enabled. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Last digits can depend on the numerical libraries.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
set -eo pipefail
for s in clock beside threshold slot scale; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
