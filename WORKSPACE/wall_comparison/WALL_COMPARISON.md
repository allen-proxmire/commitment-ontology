# Do mass walls protect speed as well as mass?

20 December 2026. Research comparison following [the Q44 review](../q44_review/Q44_REVIEW.md). Starting points are the B4–B7 and D2 results in the [matter paper](../../PHYSICS/MATTER.md) and [method record](../../RECORD_OF_METHOD/MATTER_record.md), and the P7d and P7f candidates in the [appendix](../../TECHNICAL_APPENDIX.md). Existing rules, grades and falsifiers stand.

**In plain language.** Two opposite parts of one light particle live on different sides of an inner ring. Moving the sides farther apart greatly reduces their unwanted mixing. With the squared rule it also sharply reduces the quantum speed correction proportional to the particle's mass. But an effect that can act on either side separately survives. Even a particle with its mass set to zero can have its speed changed. CO still needs an explanation for why different particles and light agree on a limiting speed.

**Decision.** Keep C6 as the reference. Advance Q44 with the ring as a competing construction. It improves several weak-field tests but brings some heavy states closer, and neither construction removes the preferred frame. This is evidence of a useful cascade in a specified model. It supplies no independent derivation of an inner ring, an elementary two-hop law or a physical particle mass.

## 1. Putting both rules on the same ring

Set the spacing, light speed and $\hbar$ to one. Use $2L$ periodic inner sites, $L$ per half, with diagonal mass $M_s=+1/2$ on the first half and $-1/2$ on the second. Keep the sine kinetic term in every direction. With $t=1-\cos k$ the lifting terms per direction are $B_C(t)=t/2$ and $B_Q(t)=2t^2/9$. Compare three choices.

| Code | Ordinary space | Inner direction | Purpose |
| --- | --- | --- | --- |
| C | C6 | C6 | Existing B4 reference |
| H | Q44 | C6 | Change ordinary space alone |
| Q | Q44 | Q44 | Use one rule throughout |

The hybrid H checks whether we have to change the inner rule to get the benefit. All three keep the same halves, boundary conditions, ordinary link phases, fields and mass targets. No inner conductance was fitted.

For inner translation $T$, set $D_s=(T-T^\dagger)/2$, $t_s=1-(T+T^\dagger)/2$ and $F:s\mapsto L-1-s\bmod 2L$. Reflection preserves the two mass regions and reverses the derivative. Write

$$
A=(M+B_{\rm inner}(t_s)+D_s)F,\qquad b(k)=\sum_j B_{\rm space}(1-\cos k_j).
$$

$A$ is real symmetric. Reflecting the inner coordinates of one chirality turns the two off-diagonal blocks of the Dirac Hamiltonian into the same matrix $A+bF$. If $\lambda_a,u_a$ are its signed eigenvalues and normalized eigenvectors, then

$$
E_a^2=\sum_j\sin^2 k_j+\lambda_a^2.
$$

One small absolute eigenvalue gives one light Dirac species with two spin states and both energy signs. In the original coordinates the two chiral profiles are $u$ and $Fu$. This is an exact change of basis. We retain the other eigenmodes in the field and loop calculations. For general background on residual mixing in lattice domain walls see [Blum and Shamir](https://arxiv.org/abs/2603.27608). The particular ring and calculations here are CO tests.

## 2. Light states, extra copies and mass protection

### Free ring

Absolute residual mass with **no** added physical coupling, in inverse spacing units. H agrees with C at zero ordinary momentum.

| Half-ring $L$ | C | Q |
| ---: | ---: | ---: |
| 8 | .008082 | .000947 |
| 12 | .001754 | .000173 |
| 16 | .000344 | .0000303 |
| 17 | .000240 | .0000529 |
| 24 | .0000116 | .000000861 |
| 25 | .00000774 | .00000105 |
| 32 | $3.67\times10^{-7}$ | $2.30\times10^{-8}$ |
| 48 | $3.43\times10^{-10}$ | $1.47\times10^{-11}$ |

The Q signed eigenvalue changes sign between even and odd examples. In particular the absolute residual increases from 16 to 17. Do not extrapolate a single suppression ratio from even sizes. The bulk equation at $k=0$ is $m+B_{\rm inner}(1-(z+z^{-1})/2)+(z-z^{-1})/2=0$. The smallest $|\log |z||$ in the positive and negative regions is .43734 and .54931 for C, .48405 and .47644 for Q. These are decay scales. The finite-ring splitting combines several tails, including alternating ones. At $L=48$ more than 99.7% of each light profile's probability lies within six sites of its peak. The opposite profile has less than $5\times10^{-17}$ there.

A zero energy needs every ordinary sine to vanish. At a noncentral corner $b\ge1$ for C and $b\ge8/9$ for H and Q. The Hermitian part of the unreflected inner operator is bounded below by $b-1/2$, so even its smallest singular value is at least $1/2$ or $7/18$ respectively. At the center the next absolute eigenvalue at $L=24$ is .510 for C and .401 for Q. The corresponding numerical corner minima are .516 and .405. The extra corners are safely massive in this test, with less margin for Q.

In a homogeneous half the complex bulk symbol is $m+b+B_{\rm inner}(1-\cos s)+i\sin s$. Its winding changes by one across the walls for $b<1/2$ because the real signs at $s=0,\pi$ differ only in the negative half. At $b=1/2$ that half closes its gap. The ordinary axis boundary moves from $|k|=\pi/2$ to $2\pi/3$ for H and Q. The winding diagnoses the net protected mode count. Finite spectra check for additional low pairs beyond that count. The finite ring itself has small residual mixing.

### Speed bound for the free bands

Negative wall masses require a check beyond the earlier nonnegative-mass argument. Put $q=\lambda_a u_a^T F u_a$. Differentiating $\lambda_a$ with respect to $b$ gives $u_a^T F u_a$. Thus $|q|\le|\lambda_a|$ and, from the symmetric part of $(A+bF)F$, $q\ge b-1/2$. The velocity numerator in direction $j$ is $\sin k_j[\cos k_j+q B'_{\rm space}(t_j)]$.

For C, Cauchy bounds its square by $\sin^2 k_j+q^2/4$. For H and Q with $q\ge0$, apply the [three-direction bound](../shared_detector/SHARED_DETECTOR.md) with $q$ in place of the positive scalar mass and $\lambda_a^2\ge q^2$ in the denominator. If $q<0$, then $b<1/2$, $t_j<3/2$ and $q\ge-1/2$. The bracket $1-(1-4q/9)t_j$ stays between $-1$ and $1$. Hence all these free branches have ordinary-space group speed at most one, with one-sided slopes at crossings. This argument excludes explicit wall contacts, interactions and signal-front claims.

### Perturbations and giving the particle a mass

For each of eight sizes we perturbed the local inner mass by 128 common independent uniform draws per site in $[-.12,.12]$. Singular values allow broken reflection here. At $L=24$ the median residual was $1.17\times10^{-5}$ for C and $1.47\times10^{-6}$ for Q. The largest Q residual was $6.30\times10^{-6}$. The next singular value stayed above .35 in all Q samples. These are static inner disturbances uniform in ordinary space. An arbitrary direct link between the walls can defeat this protection.

For the controlled speed and applied-field comparisons, label the original light eigenpair at zero momentum by $\lambda_0,u$, and let $P=uu^T$. We explicitly subtract $\lambda_0 P$ to put each finite ring at the same massless comparison point. **This is a calibration.** The untreated residuals appear above. Add a spin-turning mass coupling in the reflected representation by either of two prescriptions.

- The profile prescription adds $mP$. This gives the chosen light mass exactly at rest while keeping its profile fixed.
- The site prescription couples the peak site to its reflected partner in the original basis. Choose the coefficient to match the same rest mass. For derivatives at zero the source is $|i\rangle\langle i|/|u_i|^2$.

Both couple opposite chiralities. The profile prescription uses knowledge of the mode. Neither supplies an origin for physical masses. If $w$ is the resulting normalized light state at rest, the coefficient of $p^2$ in $E^2$ is $1+m w^T Fw/2$ for C and exactly 1 for H and Q. This follows from the first derivative of the signed mass with respect to $b$. It concerns the small-momentum dispersion coefficient, **not** a massive particle's velocity at rest.

## 3. Does the quantum correction come back?

Use the [previous Euclidean one-loop model](../q44_review/Q44_REVIEW.md) with a common electromagnetic field on every inner site. The two parts have the same charge. Include the full spectrum on the internal fermion line, both link vertices, the quadratic contact term and the vector corrections. A projection keeping only the light mode in the loop would remove possible paths through the heavy states by assumption.

Parameterize the analytic low-momentum coefficient after rest mass calibration as

$$
E^2=m^2+\left[1+2e^2 D_0+2m(b_2+e^2D_1)+\cdots\right]p^2+\cdots .
$$

$D_0$ is the mass-independent fermion kinetic correction before matching the speed to light. $b_2$ is the bare term, $u^TFu/4$ for C and zero for H and Q. $D_1$ is the regenerated mass-linear coefficient. Mass subtraction uses the fixed profile $P$. The mass-independent spatial correction can be subtracted using the sine term. No separately fitted mass-linear speed term was used.

Baseline results per $e^2$ use the improved photon of the previous review, with a small frequency gap .12 as an infrared regulator, and the profile coupling. The additive column measures the radiative mass shift **before** its subtraction. These numbers are model coefficients, not measured speeds or particle masses.

| Rule | $L$ | Additive mass | $D_1$ | $D_0$ |
| --- | ---: | ---: | ---: | ---: |
| C | 8 | .02247 | −.000428 | −.0906 |
| C | 12 | .005109 | −.003202 | −.0906 |
| C | 16 | .001072 | −.001629 | −.0906 |
| C | 24 | .0000433 | −.000157 | −.0906 |
| H | 8 | .01111 | .002566 | −.0819 |
| H | 24 | .0000206 | .00000532 | −.0819 |
| Q | 8 | .009151 | .002033 | −.0819 |
| Q | 12 | .002000 | .000439 | −.0819 |
| Q | 16 | .000389 | .0000845 | −.0819 |
| Q | 17 | .000408 | .0000964 | −.0819 |
| Q | 24 | .0000124 | .00000265 | −.0819 |

Increasing $L$ from 8 to 24 cuts Q's additive correction by about 740 and its mass-linear correction by about 768. The hybrid cuts the latter by about 483, so replacing the inner stencil is optional for much of this benefit. C's small value at 8 reflects competing terms. It **failed** the initial numerical check for a tenfold fall in $|D_1|$ from 8 to 24. Its decrease is about 2.7-fold between those endpoints and about 20-fold from 12 to 24. The recorded sweep retains the original comparison.

Changing the Q mass source to a peak-site contact gives $D_1=.002029$ and $.00000268$ at 8 and 24. Removing the photon gap gives .002044 and .00000266 with the profile source. Without a ring the corresponding ungapped Q44 check returns .022706, reproducing the earlier result. The suppression is robust in these examples. No all-orders or infinite-ring rate is inferred.

**What survived.** The mass-independent coefficient barely changes with wall separation. Its precise value depends on the photon model and infrared prescription. For example, at $L=20$ Q gives about −.082 with the improved regulated photon and −.103 with the nearest plaquette. This fermion calculation alone cannot give the measured difference between matter and light. Photon renormalization, matching, other species and the rest of the interacting theory remain to be specified. A simple counterexample to protection by separation alone is to multiply the ordinary sine term by 1.01 on both walls. It preserves their separation and zero-momentum mass while changing the limiting speed by 1% in the large-ring limit. An equal shift of both handednesses respects their equality.

### Reproducing the quantum projection

In the reflected basis the Euclidean inverse is $i\gamma_0 p_0+i\sum\gamma_j\sin p_j+A_{\rm calibrated}+bF$. In the notation of the [bare calculation](../q44_review/Q44_REVIEW.md), the spatial vector vertex carries the identity on the ring and its scalar part carries $F$. Let $v$ be the external light eigenvector at $p$ and $u_a$ the full internal eigenbasis at $q=p+k$. Set $x_a=v^T u_a$ and $z_a=v^T F u_a$. For each mode replace the scalar mass by its **signed** $\lambda_a$ and use $E_a^2=\sum\sin^2 q_j+\lambda_a^2$. With $x,z,\lambda$ denoting that mode, the exchange numerators are

$$
N_s=-\lambda x^2+\sum_j w_j[\lambda(S_j^2 z^2-C_j^2 x^2)+2 S_j C_j xz\sin q_j],
$$

$$
T=x^2-\sum_j w_j(S_j^2 z^2+C_j^2 x^2),\qquad
N_x=[T+2(w_x C_x^2-1)x^2]\sin q_x+2w_x S_x C_x xz\lambda .
$$

Here $w_j$ is a photon weight, $C_j=\cos(p_j+k_j/2)$ and $S_j$ is the change of the axial lifting term across the link divided by $2\sin(k_j/2)$, i.e. $[B(t(q_j))-B(t(p_j))]/[2\sin(k_j/2)]$. Multiply by the frequency integral from the previous review, with $E_a$ for each internal mode. For the temporal vector numerator use $T p_0 E_a/(\omega+E_a)$. The photon regulator adds the square of the specified gap to $\omega^2$. Sum over modes before integrating momentum. The contact scalar carries $v^T Fv$ and its momentum derivative. The vector contact is independent of mass.

In the inverse correction per $e^2$, write $a_s,a_t$ for the scalar coefficients of $p_x^2,p_0^2$ and $Z_x,Z_t$ for the coefficients of $i\gamma_xp_x,i\gamma_0p_0$. Divide the inverse by its temporal coefficient and use $p_0^2=-p_x^2$ at leading order on the massless shell. To the retained order,

$$
D_0=Z_x-Z_t,\qquad D_1=a_s-a_t+\partial_m(Z_x-Z_t)-b_2 Z_t .
$$

The fixed-profile mass subtraction has no quadratic spatial derivative since $|u^T v(p)|^2=1+O(p^4)$ at zero mass. Different mass renormalization prescriptions must be compared with their respective field couplings. Do not read an isolated self-energy coefficient as an observable.

The direct control constructs the unreflected chiral matrix, inverts it and integrates time numerically at a generic momentum. Its three exchange projections agree with the spectral reduction within $2\times10^{-15}$ in all three kernels. Varying 14 to 18 quadrature nodes per axis at $L=20$ changes Q's $D_1$ by about $1.1\times10^{-9}$ and $D_0$ by about .00020. Halving both finite difference steps, halving the gap and using a second photon action are separate checks in the output. The zero-gap vector difference is sensitive to the order of the infrared limits. Only the regulated matching is used for the baseline. The common photon and fixed mass sources are choices. No dynamical inner gauge field, weak sector, fluctuating geometry or closed fermion correction to the photon has been included.

## 4. Applied gravity and magnetic fields on the light particle

These tests return to external fields at tree level. They retain the inner spectrum. They do not assume that the one-loop vacuum coefficient also controls an interacting vertex in a field.

### Weak static gravity

Use a dimensionless potential $\phi$, $N=1+\phi$ and $v=N/W=1+2\phi$ to first order. Take the P7f symmetric ordering for ordinary spatial terms, with the entire zero-momentum inner block $A_m$ (including calibration and mass source) weighted by $N$. This treats inner energies as rest energies. With no shift, the energy in a constant patch is the positive band of $v\boldsymbol\alpha\cdot\sin k+\beta(NA_m+vbF)$.

For release at rest the force is $-m\nabla\phi$. Multiplying by the band curvature gives the acceleration relative to $-\nabla\phi$. It is $1+m w^T Fw/2$ for C and 1 for H and Q. Independent energy differences checked this to $10^{-8}$. At $m=.04,L=16$ the C excess was .000114 for the profile mass and .000525 for the site mass. At $L=24$ these became .00000476 and .000413. The site implementation can leave a finite-mass effect even when the untreated residual is small.

For a nonuniform test, scatter a spin-up plane wave of momentum $p=.6m$ along $x$ into one along $y$ using a static Fourier component of $\phi$. Compare complex matrix elements of the linearized Hamiltonian between equal-energy positive states. Both axial momenta have the same inner eigenvector $v_p$. In the conventional upper-spinor phase convention let $\eta=\sin p/(E+\lambda)$, $J=v_p^T(A_m+2bF)v_p$. The matrix element per potential amplitude is

$$
\frac{J(1+i\eta^2)+2\sin p\,\eta(1-i)}{1+\eta^2}.
$$

Use $J=m$ and $p$ in place of $\sin p$ for the continuum reference. At $L=16,m=.04$ the relative complex errors for the profile mass are $3.65\times10^{-5}$ for C and $4.55\times10^{-5}$ for Q. **Q does not win every comparison.** At $L=24$ they are $4.48\times10^{-5}$ and $4.55\times10^{-5}$. The common sine kinetic term remains.

There is a choice that matters more. If the calibrated inner block scales like spatial motion and only the explicit mass contact scales with $N$, replace $A_m$ in $J$ by $2A_m-\text{contact}$. At $L=16,m=.04$ this changes Q's matrix element by about .247% with a peak-site coupling and by less than $10^{-12}$ with a profile coupling. The earlier release conclusion assumes the first gravitational assignment. This ambiguity needs a physical resolution. These are weak, prescribed static fields and a single scattering matrix element, not a derivation of general covariance or a full spin interferometer.

### Uniform magnetic field

Use one periodic magnetic cell of $n$ sites in $x$, with $k_y=k_z=0$, $T_y=\exp(i B x)$, $B=2\pi/n$ in unit-charge lattice units. All inner sites see the same phase. Diagonalize the covariant Hamiltonian with the full inner ring. In the $\beta\Sigma_z$ sectors one block is unitarily equivalent to the negative of the other, so absolute eigenvalues of one block give the combined positive spectrum. The lowest branch cancels the leading ordinary orbital and spin contributions. Its leading lifting shift is $w^TFw$ times $B/4$ for C or $B^2/12$ for H and Q.

| $L=16$, profile mass .04 | C lowest shift | Q lowest shift | Q $(E_1^2-E_0^2)/(2B)$ |
| --- | ---: | ---: | ---: |
| $n=120$ | $5.74\times10^{-5}$ | $8.38\times10^{-7}$ | .9740 |
| $n=240$ | $3.30\times10^{-5}$ | $2.12\times10^{-7}$ | .9870 |
| $n=480$ | $1.76\times10^{-5}$ | $5.31\times10^{-8}$ | .9935 |

As the field halves the Q residual approaches a quarter and the ordinary level spacing approaches the expected value. The $n=240$ site-mass Q shift is larger, $2.56\times10^{-6}$, still much smaller than the corresponding C shift of $.000164$. These are deliberately large lattice fields for numerical comparison.

At the strongest field $n=60$, Q's **next energy** gives a spacing ratio of .760. Its energy .401 has only 11.4% projection on the zero-field light profile. A state at .415 has negligible projection. The level at .44747 has over 99.99% and gives a ratio near .95. Some heavy levels enter below the expected excitation. H shows a similar effect. C's next level at .446 has 98.9% light projection. Counting the next eigenvalue as the same particle's excitation at every field would give a misleading result. This finding does not introduce a new massless copy at zero field.

## What this buys and what to test next

- **Conditional cascade.** Separation suppresses residual mass, additive radiative mass and the mass-linear speed term in Q. The two last quantities use distinct projections of the same quantum calculation. They should not be counted as independent observations.
- **Costs.** Q keeps the two-hop prescription and sacrifices part of the heavy-state gap. H gets much of the suppression while keeping the original inner ring, at the cost of distinguishing inner and ordinary directions. C remains the shorter-range control.
- **Main unresolved issue.** Compute the photon kinetic response with the same ring and charge assignments. Check how the whole tower of charged states contributes as $L$ grows and what, if anything, subtracts its bulk contribution in CO. Then compare the limiting speeds of a charged light mode, a neutral control and the photon under one shared calibration. Separately derive which gravitational weighting of the inner motion is compatible with the energy that sources gravity.

The earlier astronomical estimates concern the plain kernels. A wall particle has a different dispersion. Using those ceilings for a wall construction requires a new calculation.

## Reproduction

From this directory with Python 3, NumPy and SciPy, run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python walls.py > free.txt
python controls.py > controls.txt
python sweep.py > loops.txt
python fields.py > field.txt
```

[Free ring](walls.py) · [Free output](free.txt) · [Matrix and disorder checks](controls.py) · [Check output](controls.txt) · [One-loop calculation](radiative.py) · [Sweep](sweep.py) · [Loop output](loops.txt) · [Fields](fields.py) · [Field output](field.txt)
