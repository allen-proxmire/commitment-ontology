# Can the squared Wilson term replace C6?

20 December 2026 · Research comparison following [two routes, one detector](../shared_detector/SHARED_DETECTOR.md). The [matter paper](../../PHYSICS/MATTER.md), [rules](../../TECHNICAL_APPENDIX.md), grades and falsifiers remain unchanged.

**Decision. Keep C6 as the reference and Q44 as a competing candidate.** Q44 uses the same links. It changes what can happen through those links in one infinitesimal interval. That one change removes several leading errors in a free or externally driven particle. It also makes two astronomical tests harder to pass. In two explicit quantum models a smaller version of the unwanted term returns. Neither model settles how CO must quantize its fields.

The key distinction for the cascade criterion is between **several useful consequences** and **several independent reasons to believe a rule**. Most benefits here share a mathematical cause. The magnetic response, high energy tests and quantum calculation give separate opportunities for the rule to fail.

## 1. Can neighboring relationships supply the whole rule?

Use $\hbar=c=1$, spacing $\ell$, $\Lambda=1/\ell$, $k_j=p_j/\Lambda$, $\mu=m/\Lambda$, $t_j=1-\cos k_j$. In flat space the positive band is

$$
(E/\Lambda)^2=\sum_j\sin^2 k_j+(\mu+B)^2,\qquad
B_C=\tfrac12\sum_j t_j,\qquad B_Q=\tfrac r2\sum_j t_j^2,\quad r=4/9 .
$$

The Wilson term $B$ makes unwanted low-energy copies of a particle heavy. Q44 is the squared alternative at the largest coefficient allowed by the [previous free group-speed test](../shared_detector/SHARED_DETECTOR.md) over all nonnegative masses within that family. Saturating that bound is an extra criterion. Smaller positive coefficients also work for the speed test.

### What follows, given a restricted design

In one direction any real, reflection-even, translation-invariant scalar stencil of range one with zero at the origin is proportional to $1-\cos k$. Removing the quadratic part kills that whole term, leaving the unwanted zero at $\pi$. At range two write it as $a(1-\cos k)+b(1-\cos 2k)$. Canceling the quadratic part gives $a+4b=0$, hence exactly $(a/2)(1-\cos k)^2$. This also applies axis by axis if the three contributions add independently with cubic symmetry.

This is a limited uniqueness result for the **shape**. Axis additivity, the sine kinetic term, a scalar lifting term, cancellation at small momentum and shortest axial range were supplied. Mixed terms such as $t_x t_y$, more components and other kinetic operators enlarge the search. Neither the two primitives nor P1 by themselves supply these choices or the number $4/9$.

### Existing link data versus successive physical passages

Let $T_j$ carry a field back from the neighboring site with its P7d phase, and $L_j=1-(T_j+T_j^\dagger)/2$. For unitary shifts,

$$
B_Q=\tfrac r2\sum_j L_j^\dagger L_j,\qquad
\tfrac r2 L_j^2=r\left[\tfrac34-\tfrac12(T_j+T_j^\dagger)
+\tfrac18(T_j^2+T_j^{\dagger 2})\right].
$$

Every link phase on the two-hop route is already available. Under a change of local phase $G$, $T_j\to G T_jG^\dagger$ and the intermediate phase cancels. One can calculate a difference at each site, then take a difference of those differences. This requires no independent distant link. The positive quadratic form concerns $B_Q$ alone. The Hamiltonian contains $\beta B_Q$.

A physical passage test is stricter. In $e^{-iH\Delta t}$, propagation over two sites under a bounded nearest-neighbor generator starts at second order in $\Delta t$. Q44 has a direct matrix element $r\beta T_j^2/(8\ell)$ already in $H$. Halving a short interval divided the measured two-site amplitude by 4.0000 for C6 and 2.0000 for Q44. This concerns short-time amplitudes. Neither exponential gives a strictly compact signal front.

A possible rescue uses one auxiliary spinor per direction with energy block $-\Delta\beta$ and coupling $g L_j$ in lattice units. Eliminating it gives $g^2 L_j(z+\Delta\beta)^{-1}L_j$. At $g^2/\Delta=r/2$ this agrees exactly at energy $z=0$. At $z/\Delta=.1$ the relative matrix error is 10.15%. The approximation adds states and a scale. A constraint that sets the auxiliary variable instantly to $L_j\psi$ would simply impose the composition rule. The test leaves the physical meaning of the intermediate site open.

## 2. What the observations require

These are conditional estimates for **bare dispersions** under the assumptions of [the matter record](../../RECORD_OF_METHOD/MATTER_record.md). Use straight light, ordinary additive momentum in the low band, a common frame and no extra interaction corrections. For $\hat n$ along the momentum put $S_4=\sum n_j^4$ between $1/3$ and $1$. For $m\ll p\ll\Lambda$ keep terms competitive near $p^2\sim m\Lambda$,

$$
E\simeq p+\frac{m^2}{2p}+s\frac{mp}{\Lambda}-A\frac{p^3}{\Lambda^2},
\quad (s,A)_C=(1/4,S_4/6-1/32),\quad(s,A)_Q=(0,S_4/6).
$$

The table gives upper spacings in metres. Use the most permissive direction for each photon and Crab row. An actual common grid orientation could be more restrictive. The field is the transverse component. No rows are independent measurements of $\ell$.

| Test and input | C6 | Q44 |
| --- | ---: | ---: |
| Photon survival at 3.32 PeV | $2.38\times10^{-31}$ | $9.51\times10^{-32}$ |
| Same at 3.73 PeV | $1.88\times10^{-31}$ | $7.53\times10^{-32}$ |
| Neutrino oscillations, old dimension-four reading | $1.04\times10^{-32}$ | Leading term absent |
| Crab, original maximum-speed proxy, 125 μG | $3.18\times10^{-32}$ | $7.26\times10^{-33}$ |
| Crab, maximize critical frequency, 125 μG | $3.94\times10^{-32}$ | $5.59\times10^{-33}$ |
| Same frequency method, 1 mG | $3.15\times10^{-31}$ | $4.47\times10^{-32}$ |

With the inherited $\delta=4\pi(\ell_P/\ell)^2\le1$ assumption the floor is $5.73\times10^{-35}$ m. The illustrative Q44 frequency ceiling at 125 μG leaves room above it and implies $\delta\gtrsim1.05\times10^{-4}$. The magnetic field uncertainty alone moves that ceiling eightfold across these examples. This is no joint confidence interval.

### Photon survival

[LHAASO's Cygnus X-3 report](https://arxiv.org/pdf/2512.16638) gives $3.73\pm0.41$ PeV. The first row follows CO's one-quoted-error-low convention. Assume pair decay would be rapid if open. For leading collinear shares $x,1-x$, let $y=x(1-x)$ and $z=E_\gamma^2/(m_e\Lambda)$. The photon excess energy times $E_\gamma/m_e^2$ is

$$
F=A(1-3y)z^2-sz-1/(2y).
$$

Transverse opening costs positive energy at leading order. Maximize $F$ over $0<y\le1/4$. At threshold $y=1/(\sqrt{6A}z)$ and $z=(s+\sqrt{6A})/A$, interior in both cases. Q44 gives $z=6/\sqrt{S_4}$ and a 21.13% / 78.87% split. The C6 body diagonal gives 11.36% / 88.64%. Equal splitting misses the first opening. Restore units with $\ell_{\max}=m_e(\hbar c)z/E_\gamma^2$ for mass in energy units. No decay rate has been calculated.

A nearest-plaquette photon instead has $\omega/\Lambda=2\sqrt{\sum_j\sin^2(k_j/2)}$. Subtract $S_4 z^2/24$ from $F$, replacing only the denominator of the threshold formula by $A-S_4/24$. At 3.32 PeV the diagonal ceilings become $5.55\times10^{-31}$ m and $1.27\times10^{-31}$ m. This is a sensitivity check. CO's straight-light choice is used in the table.

### Neutrinos

At fixed common momentum compare two masses, $\Delta m=.041$ eV and $\Delta m^2=.0025$ eV² (difference of squares), near maximal two-flavor mixing. Subtract the exact continuum splitting. C6 leaves $\Delta m\,p/(4\Lambda)$ to leading order. In Q44 the common cubic piece cancels, while expanding the mass dependence gives

$$
\Delta E_{\rm extra}\simeq
\frac{S_4\Delta m^2 p}{12\Lambda^2}+
\frac{r S_4\Delta m\,p^3}{8\Lambda^3}.
$$

The off-diagonal magnitude is half this times $|\sin 2\theta|$. At $\ell=10^{-32}$ m, the largest Q44 coefficients multiplying $p$ and $p^3$ are $2.68\times10^{-55}$ and $1.48\times10^{-61}$ GeV$^{-2}$. At 18 TeV the splitting changes by at most $2.51\times10^{-23}$ fractionally in this approximation. C6's linear coefficient is $2.60\times10^{-28}$.

[IceCube Table I](https://arxiv.org/pdf/1709.03434) gives separate 90% isotropic off-diagonal limits of $2.7\times10^{-28}$ and $9.1\times10^{-37}$ GeV$^{-2}$. Dividing out the old C6 coefficient reproduces its conditional estimate. Equating each Q44 axis coefficient separately to the corresponding sensitivity gives scales $3.18\times10^{-19}$ and $1.83\times10^{-24}$ m. **These are scale comparisons only.** Q44 has correlated, direction-dependent terms. A real bound would require refitting propagation, directions and mixing. This also assumes neutrinos use that free step. A charged-particle loop cannot establish their weak interactions.

### Crab radiation

For comparison with the existing calculation require $\gamma_{\max}^2=[2(m_e/\Lambda)(\sqrt{6A}-s)]^{-1}$ to reach $2E_{\rm syn} B_c/(3m_e B_\perp)$ at 100 MeV, $B_c=4.414\times10^9$ T. That uses the ordinary relation between electron energy and beaming at the very point where it can change.

I prefer maximizing the radiation frequency directly, following the trajectory argument of [Jacobson, Liberati and Mattingly](https://arxiv.org/pdf/astro-ph/0212190), applied here to CO's dispersion. Take the local curvature radius $p/(eB_\perp)$, $\gamma=(1-v_g^2)^{-1/2}$ and $E_c\simeq3 e B_\perp\gamma^3/(2p)$. With $u=p^2/(m_e\Lambda)$,

$$
E_c\simeq\frac32\frac{B_\perp}{B_c}\Lambda
\frac{u}{(1-2su+6Au^2)^{3/2}},\qquad
u_*=\frac{s+\sqrt{s^2+48A}}{24A}.
$$

The fastest electron and the one with highest critical frequency generally differ. The estimate assumes standard radiation formation, locally transverse motion, straight photons and emission near the characteristic cutoff. The full anisotropic orbit, source spectrum and field distribution remain unmodeled. The new C6 estimate does not overwrite the record. High-precision checks use the exact electron band along an axis and both diagonal types, including optimization of the frequency and asymmetric decay threshold.

## 3. Sharing gravity and electromagnetism

### External fields

Keep P7f's $v=N/W$, lapse $N$, stretch $W$ and symmetric ordering. Replace $K$ by the sine kinetic term plus $\beta B_Q$ and carry P7d phases through every spatial shift. In a locally constant static patch at zero shift the small momentum expansion at $m>0$ is

$$
E=mN+\left(\frac{v^2}{2mN}+\frac{v r_C}{2\Lambda}\right)p^2+O(p^4),\qquad r_C=1/2
$$

for C6. Q44 drops the second contribution in parentheses. At release from rest in a smooth weak field, Hamilton's equations give $\dot p=-m\nabla N$. Near $N=W=1$ the resulting acceleration relative to $-\nabla N$ is $1+r_C m/\Lambda$ for C6 and 1 for Q44 to this order. This is a local band argument. Wave packet gradients, higher speeds, backreaction and quantum effects can change it. The [previous spin comparison](../shared_detector/SHARED_DETECTOR.md) tests a finite layer.

There is an ordering choice in a varying field. For each axis the inherited endpoint prescription and one intermediate-site prescription give spatial Wilson operators

$$
B_e=\tfrac r4\{v,L^2\},\qquad B_m=\tfrac r2 LvL,\qquad
B_e-B_m=\tfrac r4[L,[L,v]].
$$

They agree in flat space. Both are Hermitian and gauge covariant. On a 13-site ring with $v=1+.1\cos(2\pi x/13)$ their ordered eigenvalues differ by up to $1.39\times10^{-4}$ in lattice units. In a concrete mixed background the P7f endpoint version with nonuniform lapse, stretch, longitudinal shift, scalar potential and spatial phases satisfies local charge continuity to $2.3\times10^{-12}$ for both kernels. The current is the derivative of the energy with respect to each oriented phase. Both links in a two-hop term contribute. This checks charge accounting on a prescribed background. It leaves dynamic gravity, stress exchange and the curl of a shift untested.

A second test uses one flux quantum through a periodic $n\times n$ square, $|eB|\ell^2=b=2\pi/n^2$, $p_z=0$, $\mu=.4$. Diagonalize the two spin blocks $\sigma_x\sin k_x\pm\sigma_y\sin k_y+\sigma_z(\mu+B_{\rm Wilson})$ with covariant shifts. Reversing flux exchanges the sectors. At weak field the ordinary orbital and spin energies cancel in the lowest branch. C6 adds $\langle\pi_x^2+\pi_y^2\rangle/4=b/4$ there. Q44 adds $r\langle\pi_x^4+\pi_y^4\rangle/8=b^2/12$ using the lowest oscillator moments. The sine correction is off-diagonal and has zero expectation in that polarized lowest state at first order.

| $n$ | C6 $\mu$ times spin gap / $b$ | Q44 same | C6 lowest shift / $b$ | Q44 lowest shift / $b^2$ |
| ---: | ---: | ---: | ---: | ---: |
| 10 | .7864 | .8312 | .24808 | .08287 |
| 14 | .8729 | .9020 | .24901 | .08307 |
| 20 | .9314 | .9479 | .24951 | .08320 |
| Weak-field expectation | 1 | 1 | .25 | .08333 |

The leading spin splitting survives. The unwanted common shift of the lowest orbital level loses its linear term. This is a bare magnetic test, with no anomalous magnetic moment calculated.

### Quantum check

**Scope.** Supply a continuous Euclidean time, spatial lattice, one charged Dirac field without inner walls, noncompact Gaussian photons and minimal links $U_j=\exp(i e A_j)$. This is a test of protection in two explicit completions. CO does not yet uniquely specify that quantum theory. Related higher-derivative lattice actions and radiative corrections are studied by [Hashimoto and Okamoto](https://arxiv.org/pdf/hep-lat/0302012). The numbers below are our calculation for the stated kernels.

Work in lattice units. For photon momentum $k$ use $\hat k_j=2\sin(k_j/2)$ and either $f_j^2=1$ or $f_j^2=1+\sin^2(k_j/2)/3$. Take the free Maxwell action on rescaled spatial potentials $A'_j=f_j A_j$ with derivative symbols $i f_j\hat k_j$ and ordinary time derivative. The gauge transformation of the original links is unchanged. In Feynman gauge the original fields have diagonal propagator $w_\nu/(k_0^2+\omega^2)$, $w_0=1$, $w_j=f_j^{-2}$, $\omega^2=\sum f_j^2\hat k_j^2$. The first choice is the usual nearest plaquette. The second cancels the cubic photon energy error and matches the straight-light prescription through that order. Its high-momentum behavior is an input.

For external momentum $p$, inverse fermion propagator $D(p)=i\gamma_0p_0+i\sum_j\gamma_j\sin p_j+\mu+B_Q(p)$ and $a_j=p_j+k_j/2$, set

$$
C_j=\cos a_j,\quad S_j=r\sin a_j-\tfrac r2\cos(k_j/2)\sin(2a_j),\quad
V_j=i\gamma_j C_j+S_j,\quad V_0=i\gamma_0 .
$$

These derivatives of the links obey $k_0 V_0+\sum\hat k_jV_j=D(p+k)-D(p)$. The inverse correction divided by $e^2$ is the contracted quadratic link vertex minus the exchange $V D^{-1} V$. The scalar part of the quadratic vertex after integrating frequency is

$$
\sum_j w_j\, r[\cos p_j-\cos^2(k_j/2)\cos(2p_j)]/(4\omega).
$$

This term matters because the two links fluctuate together. Dropping the contact or the cross contraction changes the result.

To reproduce the exchange put $q=p+k$, $M=\mu+B_Q(q)$, $E^2=\sum\sin^2 q_j+M^2$ and use the normalized spatial integral $d^3 k/(2\pi)^3$ over the Brillouin zone. After integrating $k_0$ the common factor is

$$
I(p_0)=\frac{\omega+E}{2\omega E[(\omega+E)^2+p_0^2]}.
$$

The scalar numerator multiplying $I$ is $-M+\sum w_j[M(S_j^2-C_j^2)+2 S_j C_j\sin q_j]$. Define $T=1-\sum w_j(S_j^2+C_j^2)$. The coefficients of $i\gamma_0$ and $i\gamma_x$ in the exchange numerator after frequency averaging are $T p_0 E/(\omega+E)$ and $(T-2+2w_x C_x^2)\sin q_x+2 w_x M S_x C_x$. The vector contact term has no mass derivative.

Let $a_s,a_t$ multiply spatial $|\mathbf p|^2$ and Euclidean $p_0^2$ in the scalar inverse correction per $e^2$ at zero mass. Subtract the additive mass and match the mass-independent speed. On the leading massless shell $p_0^2=-|\mathbf p|^2$, the surviving scalar coefficient is $C=a_s-a_t$. The vector inverse corrections multiply $i\gamma_x p_x$ and $i\gamma_0 p_0$ by $Z_x,Z_t$ per $e^2$. Primes denote bare mass derivatives at zero. Expanding the pole equation to first order in mass gives the local matching coefficient

$$
D_1=C+Z'_x-Z'_t,\qquad
E_{\rm pole}^2\supset [1+2 e^2 D_1\mu]\,|\mathbf p|^2 .
$$

This isolates the analytic term linear in mass, before imposing any mass-dependent improvement. The vector derivatives are taken directly under the integral. Differentiating the zero-mass scalar and vector combination in this order avoids interpreting individual infrared-divergent wavefunction constants. External legs, vertices in a field, inner walls, other interactions and further counterterms are outside this comparison.

| Photon | Additive mass / $e^2$ | $a_s$ contact | $a_s$ exchange | $a_t$ | $C$ | $Z'_x-Z'_t$ | $D_1$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nearest | .119373 | .031676 | −.001853 | −.004140 | .033963 | −.007110 | .026852 |
| Improved | .093054 | .028926 | −.002469 | −.003114 | .029570 | −.006864 | .022706 |

At illustrative $e^2=4\pi/137.036$, $e^2D_1$ is .00246 or .00208 compared with C6's **bare** $s=.25$. This compares the regenerated term to the size of the original problem. It is no prediction of a 120-fold improvement in a measured speed. The charge at the cutoff, photon action and renormalization conditions matter. CO already contemplates speed adjustments per species. A fit at a fixed mass could absorb this change in that observable. It would leave open the action in spatially varying fields. Neither calculation demonstrates an all-orders obstruction or a necessary new tuning for every CO realization.

The check includes both diagrams, gamma traces, vertex and contact identities, two momentum routings, three derivative spacings, and 16 through 80 Gauss nodes per octant axis. A separate spin-matrix frequency integration at one generic spatial momentum checks the reduction and mass derivatives. The last two grids differ in $D_1$ by less than $10^{-8}$. Convergence checks arithmetic within a model. A different symmetry or quantum completion remains a substantive alternative.

## 4. Decision under the same standard

| Criterion | C6 | Q44 |
| --- | --- | --- |
| Status in CO | Existing chosen candidate | Research alternative |
| Extra free zeros | Removed, one-axis corner lift 1 | Removed, one-axis corner lift 8/9 |
| Local input | Nearest links, sine term, scalar lift, chosen coefficient | Same link variables and sine term, squared axial lift, chosen saturation criterion |
| Generator range | One hop | Two hops through a fixed product |
| Leading bare mass-dependent speed, release, spin and lowest magnetic level errors | Present in the comparisons above and in the earlier layer | Leading Wilson contribution removed in those tests |
| Kinematic price | Strong conditional neutrino test | Stricter photon and Crab ceilings, old neutrino test largely lost |
| Quantum protection | Existing mass and relative speed issues | No protection in the two charged models tested |
| Geometry | Cubic frame and supplied gravity coupling | Same frame and inherited ordering, composition also admits a distinct ordering |

Both use one scalar coefficient once the functional form is chosen. Q44 adds no fitted continuous link variable. It costs a more extensive generator and a criterion for preferring the endpoint of the speed-allowed family. Choosing the endpoint maximizes the corner lift within that family. Keeping the shortest possible generator favors C6. These preferences are additional assumptions. There is no neutral way to count them as experimental support.

**Cascade verdict.** Q44 earns further work. The magnetic and release calculations explain why the same modification can pay more than once. Most gains follow from the missing quadratic term. They supply less evidence for necessity than several unrelated successful predictions would. Neither candidate explains why the underlying grid or preferred frame should exist.

**Next decision test.** Put both kernels through CO's existing mass-wall construction with identical boundary conditions. Measure unwanted light copies, wall mixing and the mass-dependent dispersion as the wall separation changes. Then project the gauge coupling onto those modes and test whether the same suppression protects both mass and speed. If it does, repeat the magnetic and gravity comparisons on the protected light modes. If it does not, retain C6 as the reference and price the extra adjustment explicitly.

## Reproduction

From this directory, using Python 3 with NumPy, SciPy and mpmath, run

```sh
export OPENBLAS_NUM_THREADS=1
python checks.py
python limits.py
python loop.py
```

[Links and fields](checks.py) · [Kinematics](limits.py) · [Quantum integrals](loop.py) · [Recorded output](results.txt)
