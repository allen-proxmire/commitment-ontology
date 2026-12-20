# What can unresolved possibilities carry, and what can a detector read?

20 December 2026 · Conditional research following [record memory](../record_memory/RECORD_MEMORY.md), [relations without a ring](../relations_without_ring/RELATIONS_WITHOUT_RING.md) and the [commitment instrument](../commitment_instrument/COMMITMENT_INSTRUMENT.md). No change to official rules, grades, tunings or falsifiers.

**Plain answer.** One charged particle can share its momentum with light in many ways. Their relative phases can hold a selected part of the required history. A prepared reference lets an ideal detector see the difference even when the completed records are identical. The selection of energies and the detector interaction were supplied here. There is a more serious problem with the previous cancellation of extra charged contributions. Taken as a complete thermal model in a small box, it assigns a negative weight to a possible charge outcome. This rules out that interpretation under the assumptions in §3. The same construction still gives different speed corrections for light and charged matter.

## 1. Which part of the history fits in existing modes?

Use cutoff units, $M=1/2$, $t(k)=1-\cos k$, $B_C(t)=t/2$ and $B_Q(t)=2t^2/9$. Distinguish the **target** spacetime overlap response from the **carrier** made of ordinary C6 or Q44 matter and light. Take $p=0.4$, $\lambda=\sin p$, $w=B(t(p))-M$ and $\Omega^2=\lambda^2+w^2$. Select a positive-frequency part of the previous free kernel,

$$
F(y)=\sqrt{\Omega^2+y^2},\qquad
\rho(y)=\frac{y^2(1+\lambda/F(y))}{2\pi M(w^2+y^2)}
\left(1-y^2/L^2\right)^4,\qquad 0\le y\le L=1.4 .
$$

The upper limit and taper are preparation choices. For a photon of momentum $(0,u,0)$ and energy $u$, let the charge recoil with momentum $(p,-u,0)$. The pair has energy

$$
H(u)=u+\sqrt{\lambda^2+\sin^2 u+[B(t(p))+B(t(u))]^2}.
$$

On $[0,1.5]$ the derivative is positive. Use the portion with $H(u)=F(y)$ and populate its modes with squared amplitude per unit $u$

$$
|f(u)|^2=\rho(y(u))\,H'(u)H(u)/y(u),\qquad
y(u)=\sqrt{H(u)^2-\Omega^2}.
$$

Take the lower endpoint by continuity and zero outside the band. Changing variables makes $\int |f|^2 e^{-iH\tau}du=\int \rho e^{-iF\tau}dy$ exactly. Normalize by the integral at zero for a state. Numerical checks at $\tau=0,1,5,20,80$ give absolute errors below $4\times10^{-14}$.

| Carrier | Photon interval | Target edge | Weight before normalization |
| --- | --- | ---: | ---: |
| C | .174250 to .732536 | .603104 | .088932 |
| Q | .196876 to .750665 | .632664 | .081320 |

This is a continuum of unresolved alternatives at fixed total charge and momentum. It uses an ideal one-dimensional family of photon modes, as in a guide, with the stated dispersion and measure. It introduces additional joint states within the existing particle content. It requires no new charged species. It recovers one band at one momentum. The ordinary charged pole differs from the target, and the opposite branch, full high-frequency response and interacting dynamics remain open.

A finite list of oscillators cannot reproduce even this band exactly for all times. For distinct times the kernel Gram form is the integral of $\rho$ times $|\sum_j c_j e^{-iF(y)\tau_j}|^2$. Vanishing on an interval forces every coefficient to vanish by linear independence of exponentials. The rank can therefore grow without bound. For 120 sampled times over spans 10, 40 and 160, the Q example needs 4, 8 and 23 modes respectively for 99.99% of the sampled trace. These are illustrative compression results.

**Failure of automatic selection.** At $u=.02$ the Q pair energy is .409934, well below .632664. Yet the ordinary transverse current $j_x=\alpha_x\cos p+\beta_{\rm D} B'(t(p))\sin p$ gives $\mathrm{tr}(P_+(u)j_xP_+(0)j_x)/2=.847874$ with the positive-energy recoil projectors. This tests coupling to an intermediate state, without claiming a free particle can decay into it. The bare vertex allows unwanted modes. An analytic finite-range form factor along this connected analytic branch cannot vanish throughout an open subinterval and then turn on. A dynamical threshold or more structure would be needed. The change of variables alone supplies no such rule.

## 2. Can an interference difference become a record?

Let $a$ be the lone charge with $E_0=H(0)$ and $b$ the pair with $H(u)=F(1)$. In Q, $u=.539010$ and $\Delta=F(1)-E_0=.793907$. Compare two unresolved inputs

$$
|\psi_\pm\rangle=e^{\mp i\pi/4}(|a\rangle\pm i|b\rangle)/\sqrt2 .
$$

They can share the same completed C3 record, branch counts, populations, energy distribution and projection on $(a+b)/\sqrt2$. Their relative phases differ. Under the C5 phase convention a differential evolution of $\pi/(2\Delta)$ against the reference changes the relative factors to $+1$ and $-1$. This uses the comparison's common time convention. The calculation does not derive a clock.

Prepare a neutral reference with levels $r=1,\ldots,d$ of spacing $\Delta$ and zero momentum, for example ideal opposite photon pairs. Keep the unoccupied endpoints available. Within each equal-energy pair use the map

$$
(|a,r+1\rangle\pm|b,r\rangle)/\sqrt2
\longmapsto |\text{recoil, photon of polarization }\pm,r\rangle .
$$

Each output carries the same total charge, momentum and energy as its inputs. At the edges retain the single populated input column and both outputs. The code checks the isometry, energy conservation, total probability and invariance under a common time shift. This is a prescribed coherent mixer. Its local implementation has yet to be derived from CO.

For equal priors and real aligned reference amplitudes $a_r$, success is $(1+\sum_r a_r a_{r+1})/2$. The symmetric tridiagonal matrix with off-diagonal entries $1/2$ has largest eigenvalue $\cos(\pi/(d+1))$ with sine eigenvector. Thus eight occupied levels give **96.9846%** before the record process. A flat eight-level reference gives 93.75%. Dephasing the reference or delaying it a quarter period gives 50%. A half-period reverses the ports.

For a packet, replace $b$ by the normalized band of §1 with its phases aligned for the analyzer. Take a pure reference uniform in energy over $[0,W]$. At total energy $E_0+z$ the two branch norms per square root of energy are $1/\sqrt W$ and $\sqrt{\Pr(F(y)-E_0\le z)/W}$ for $0\le z\le W$. Outside that range the first branch is absent. Optimal interference of the two normalized directions in each energy shell therefore gives

$$
2P_{\rm success}-1=\frac1W\int_0^W \sqrt{\Pr(F(y)-E_0\le z)}\,dz .
$$

For Q the success rates at widths .1, 1, 2, 3 and 8 are 50%, 81.03%, 90.51%, 93.68% and 97.63%. This is an ideal energy-resolved bound with a matched analyzer. It assumes access to the stated reference bandwidth.

**C8 readout.** As an illustrative downstream process take $\Gamma=1$, $|V|=.05<\Gamma/4$, unit resonance factor and conditional transfer rate $4|V|^2/\Gamma=.01$. Assume 50 successive autonomous electromagnetic transfers with identical independent exponential waiting times. Exclude preparation and reference energy transfers from the count. The completion probability by time $T$ is the regularized lower gamma function $P(50,.01T)$. At 6000 the eight-level example gives .887985 correct, .027609 wrong and .084407 still pending. The autonomous cascade, its energy supply and these rates are assumptions. No physical detector efficiency or value of the commitment threshold follows from this example.

## 3. Does the normalized electromagnetic response describe physical charge?

**Necessary test.** Suppose the previous normalized spacetime overlap determinant by itself is the complete thermal partition function of a positive Hilbert space with conserved integer charge $Q$, with a flat external temporal phase coupled in the usual way. For a fixed spatial background,

$$
R(\theta)=\frac{Z(\theta)}{Z(0)}
=\frac{\mathrm{Tr}(e^{-\beta H}e^{i\theta Q})}{\mathrm{Tr}(e^{-\beta H})}
=\sum_q p_q e^{iq\theta}.
$$

Then $p_q\ge0$ and $|R|\le1$. In particular $R(\pi)$ is the probability of even charge minus that of odd charge. This necessary condition precedes any attempt to derive causal dynamics. We test a matter response to an external field, without projecting onto a neutral sector by integrating over the gauge field. See [canonical Fourier projection](https://arxiv.org/abs/hep-lat/0507020) for related methodology.

### Continuous time at fixed spatial cutoff

Use a cubic box of side $n$ with spatial boundary phases $(\pi,0,0)$ and antiperiodic thermal time twisted by $\theta$. At each momentum put $s=|\sin\mathbf k|$ (norm of componentwise sines), $w=\sum_j B(t(k_j))-M$, $\Omega^2=s^2+w^2$. The four-spin determinant per frequency is proportional to $(1+w/\sqrt{\omega^2+\Omega^2})^2$. Define

$$
\ell(E)=\log\left[1-\frac{4\sin^2(\theta/2)e^{-\beta E}}{(1+e^{-\beta E})^2}\right].
$$

The contribution of one momentum to $\log R$ for $w\ne0$ is

$$
2{\bf1}_{w<0}\ell(s)-\ell(\Omega)+
\mathrm{sgn}(w)\frac{2}{\pi}\int_0^{\pi/2}
\ell\left(\sqrt{\Omega^2+w^2\tan^2 v}\right)\,dv .
$$

At $w=0$ the contribution vanishes. To check the reduction, put $A=\sqrt{\omega^2+\Omega^2}$. For $w>0$ the derivative of $2\log(1+w/A)$ with respect to $\omega^2$ is $-1/A^2+1/[A(A+w)]$. The second term is the average of $1/(A^2+y^2)$ with density $2w/[\pi(w^2+y^2)]$ on the positive half-line. Substitute $y=w\tan v$ and integrate the derivative back, fixing the constant by the large-frequency limit. For the opposite sign use the sum of the two logarithms, $2\log(\omega^2+s^2)-2\log(\omega^2+\Omega^2)$. The antiperiodic frequency product of a quadratic factor relative to zero twist is $(\cosh\beta E+\cos\theta)/(\cosh\beta E+1)$, giving $\ell(E)$ after taking the log.

### A counterexample for every fixed offset in the single-species interval

Take $n=3$, $\theta=\pi$ and $0<M<B(2)$. Each positive $w$ gives a positive contribution since $\ell$ is strictly increasing. The momentum $(\pi,0,0)$ has $s=0$, $w_X=B(2)-M>0$. Its contribution at large $\beta$ is

$$
4e^{-\beta w_X}\left[1+O((\beta w_X)^{-1/2})\right].
$$

Indeed the integral term here involves $w_X\sec v$, with a quadratic minimum at zero. If any $w<0$, necessarily $M>B(1/2)$ since $k_x=\pi,\pm\pi/3$. Then $w_X<B(2)-B(1/2)$, which is $3/4$ for C and $5/6$ for Q. Both are below $\sqrt3/2$. All negative-$w$ momenta have $s\ge\sqrt3/2$ and their contributions decay at least as fast as $e^{-\beta\sqrt3/2}$. Thus **$R(\pi)>1$ at sufficiently low temperature** for either lift and each fixed offset in the interval. This is a finite-volume counterexample to the stated trace interpretation.

| $n=3$, $\beta=12$, $M=.5$ | Continuous $\log R(\pi)$ | Charge-one Fourier weight | Direct spin matrices, 1536 time sites, $\log R(\pi)$ |
| --- | ---: | ---: | ---: |
| C | +.00671784 | −.00168510 | +.00678714 |
| Q | +.02476125 | −.00626712 | +.02490707 |

The last column diagonalizes the regulated Hermitian sign kernel directly. A separate scalar product over temporal frequencies converges toward the integral result on $n=5$ as the time resolution increases from 48 to 6144. At $n=5,\beta=24$ the ordinary charged free trace passes the bound, and both normalized candidates violate it even at spatial phases $.95\pi$ and $1.05\pi$.

**Larger boxes.** At $\beta=24$ the total charge-one weight turns positive at $n=7$ in the sample. Resolve the commuting translation as well. For odd $n$, $U_x e^{-i\pi Q}$ has order dividing $n$ since $U_x^n=e^{i\pi Q}$. Insert its $l$th power by replacing $\theta$ at each momentum by $\theta+l(k_x-\pi)$. The joint Fourier coefficient at charge one and residual momentum zero corresponds to $P_x=\pi$ for charge one. It stays negative at every tested size 3, 5, 7, 9, 13, 17 and 21. At 21 the C and Q entries are $-5.42\times10^{-6}$ and $-7.54\times10^{-5}$. Discrete angle sampling groups charges modulo the sample count, which also requires nonnegative weights. Doubling 64 angles to 128 and increasing quadrature order changes the tested entries by less than $10^{-9}$.

**Scope.** This excludes a positive causal completion required to reproduce this entire twisted thermal trace in these boxes. A twist-independent normalization or a local correction built only from the vanishing field strength cannot fix the ratio. A different prescription for the phase around the time circle, additional charged contributions or a different physical sector would need its own justification and tests. The result does not establish real-time acausality, an infinite-volume obstruction, or a failure of the previous free retarded kernel. [Free reflection positivity](https://arxiv.org/abs/1005.3751) concerns a different question. The construction is optional in CO.

## 4. Does the same choice restore a common speed?

Vary only $M$ in the [previous one-loop calculation](../record_memory/matching.cpp) with the improved Maxwell kernel. Keep the neutral comparison and no relative speed tuning. For $.15,.25,.35,.50,.65,.75,.83$ the finer grid gives the following ranges of derivatives of speed ratios with respect to $e^2$ at zero coupling.

| Lift | Light / neutral | Charged / neutral | Charged / light |
| --- | ---: | ---: | ---: |
| C | +.00156 to +.00266 | −.09177 to −.08779 | −.09333 to −.09033 |
| Q | −.00083 to +.00282 | −.08249 to −.08167 | −.08531 to −.08084 |

The Q photon correction changes sign between .65 and .75 while the charged correction remains large on this scale. These are sampled slopes, neither measured speeds nor an exclusion of every intervening offset. The failure in §3 applies throughout the interval independently of this sweep.

As a control, treat all four axes identically, including a discrete time lift. If the full action and renormalization preserve axis exchange in infinite volume, symmetry equates the leading temporal and spatial kinetic coefficients within each species. This changes CO's continuous time construction. Even this variant has positive $\log R(\pi)$ on the $3^3\times12$ test, +.012468 for C and +.026520 for Q. Symmetry alone does not pass both tests.

## Decision and next tests

Keep the distinction between C3's completed record and C5's unresolved phases. Retain the finite band as a conditional example. Set aside the unmodified quotient as a complete thermal matter model. No new rule earns promotion here.

1. Start with an explicit local interaction and a finite reference. Calculate its actual spectrum, including unwanted soft modes, before choosing the target filter. Track the energy and autonomous transfers into a C8 record.
2. Require any proposed replacement for the cancellation to pass the charge and translation tests as well as the existing protected-mass check. Include the full response of any added physical carriers.
3. Only then repeat the common-speed comparison for that same model. A rule that supplies the threshold and independently protects another observable would meet a stronger test than a fitted filter.

## Reproduction

Run from this directory with Python 3, NumPy, SciPy and g++ supporting C++17. Keep the sibling directories record_memory and relations_without_ring. The sweep compiles a temporary copy of the existing matching source. Each script has an accompanying output file.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for test in detector encoding twist sector speed; do
  python "$test.py" > "$test.txt" || exit 1
done
```

[Detector](detector.py) · [Output](detector.txt) · [Band](encoding.py) · [Output](encoding.txt) · [Thermal test](twist.py) · [Output](twist.txt) · [Joint sectors](sector.py) · [Output](sector.txt) · [Speeds](speed.py) · [Output](speed.txt)
