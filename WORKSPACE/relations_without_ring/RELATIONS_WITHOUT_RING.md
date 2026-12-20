# Can the relationships protect mass without a physical ring?

20 December 2026 · Research comparison following [light on the mass ring](../wall_light/WALL_LIGHT.md). This continues the [D2 and D3 chirality work](../chiral_lattice.md). The [matter paper](../../PHYSICS/MATTER.md), [appendix](../../TECHNICAL_APPENDIX.md), grades and falsifiers remain unchanged.

**Plain answer.** Removing the extra sites from the description of the existing ring leaves their physical effects in the equations. Changing the rule for combining the ordinary links gives two more interesting possibilities. A rule that works entirely at one time loses its mass protection under the electromagnetic fluctuations tested here. A rule that also uses relations across time protects a zero mass in the tests without introducing a growing number of charged variables. Its free particle has a continuous high-energy contribution, and the rule has yet to be realized as CO's step in real time.

**Gravity.** A closed, stationary particle carries its full rest-energy weight in a uniform field under the stated conservation assumptions. A field with tidal variation can distinguish internal stresses even at identical total mass. The two findings are compatible.

| Construction | Mass check | Cost | Status |
| --- | --- | --- | --- |
| Exact reduction of the physical ring | Inherits the ring result | Retains the heavy determinant and a frequency-dependent interaction | Identity for the same theory |
| Spatial overlap Hamiltonian | Fixed-link symmetry passes. Dynamical one-loop test fails | Nonlocal spatial operator, no inner tower | Rejected as automatic protection in this coupling |
| Spacetime overlap action | Chiral identity and perturbative scalar cancellation pass | Dependence across time and a high-energy continuum | Candidate mathematical comparison only |

## 1. What follows from the existing relations?

All tests start with the same ordinary shifts and spin matrices as the [previous comparison](../wall_comparison/WALL_COMPARISON.md). In units of one spacing let $s_j=\sin k_j$, $t_j=1-\cos k_j$, $b=\sum_j B(t_j)$ with either $B_C=t/2$ (C6) or $B_Q=2t^2/9$ (Q44). In a field use the covariant shifts made from P7d phases. The real-time tests retain continuous Hamiltonian evolution as in C6. The spacetime test below uses an auxiliary Euclidean time regulator.

The two overlap constructions are established ideas in lattice physics applied here to CO's kernels. Their input can be built from the existing links. Choosing a matrix sign or polar normalization adds a mathematical rule. Neither the two primitives nor the P1 ratio law have been shown to require it. A strictly positive gap of the input kernel matters. A matrix sign can be evaluated by polynomials in the shifts when the spectrum stays away from zero, so successive approximations read longer paths on the same graph. A uniform locality bound for arbitrary CO link configurations is open. See [Hernández, Jansen and Lüscher](https://arxiv.org/abs/hep-lat/9808010) for locality results with hypotheses on the gauge background.

### Exact elimination keeps the heavy response

In the reflected ring basis at a fixed axial momentum, keep the zero-momentum light profile $u$ and both spinor components of one reduced block. Split the Hamiltonian into retained $X$, eliminated $Y$ and coupling $V$. The exact retained inverse and full determinant obey

$$
G_P^{-1}(z)=z-X-V(z-Y)^{-1}V^\dagger,\qquad
\det(z-H)=\det(z-Y)\det G_P^{-1}(z).
$$

The first equation explains why a smaller description can require knowledge of the past. The second explains why deleting rows and columns cannot delete the electromagnetic response of the eliminated states. The determinant of $z-Y$ depends on the gauge field. Changing the projection as a field changes also requires transforming its dynamics and couplings.

At zero ordinary momentum the fixed profile is invariant. Away from it the exact mixing norm is $b\sqrt{1-(u^TFu)^2}$ with $F$ the reflection of the preceding study. In the Q ring at $L=24$, the change of the induced term between $z=.2i$ and $.51i$ has norm $2.25\times10^{-9}$ at $p=.2$, $.000448$ at $p=1$ and $.0399$ at $p=2$. A low-momentum approximation can look excellent where the high-momentum contributions to a loop remain unresolved. The code verifies both identities directly.

### A stronger charge obstruction

Could a linear combination of inner sites carry the charge, even though assigning different charges to individual sites failed? Test a Hermitian generator identical at each ordinary site, independent of momentum and link fields, commuting with the original free ring for all ordinary momenta. Commutation with all $\alpha_j$ and $\beta$ forces identity on the four spin components, since these matrices act irreducibly. In unreflected variables its inner matrix must commute with both

$$
D=M_s+B(t_s)+D_s\quad\text{and}\quad D^\dagger,\qquad D_s=(T-T^\dagger)/2 .
$$

Here $M_s$ is the half-positive, half-negative mass on the original periodic ring. No contact or calibration has been inserted in this test.

**For every even half-size $L$ only a scalar works.** Commutation with $D_s$ allows mixing only among equal sines of the inner momentum. In index units modulo $2L$ the possible distinct pair is $n,L-n$. Their difference is even. The Fourier transform of the half-step mass has zero mean, vanishes at all even harmonics and is nonzero at every odd harmonic. Thus inside an equal-sine pair the Hermitian part of $D$ is diagonal, with distinct lifting values since the cosines are opposite and nonzero. Both lift functions are strictly increasing on $[0,2]$. The charge must be diagonal in momentum. The nonzero odd harmonics then force neighboring diagonal entries equal around the entire ring. Direct null-space tests at $L=4,6,8$ give dimension one for both kernels.

This closes the fixed internal projection shortcut for these even rings. A field-dependent or spatially nonlocal charge, an altered hopping rule or new gauge degrees of freedom would require a separate construction.

## 2. A rule using only spatial links at one time

Use the spatial overlap construction of [Creutz, Horváth and Neuberger](https://arxiv.org/abs/hep-lat/0110009). Put $\beta^2=1$, $\gamma_5$ commuting with $\alpha_j$ and anticommuting with $\beta$, and choose the kernel offset $M=1/2$,

$$
K=\alpha\cdot s+\beta(b-M),\quad S=\operatorname{sign}K,\quad
H=M(\beta+S),\quad Q_5=\gamma_5(1-\beta H/(2M)).
$$

In a fixed spatial gauge field the scalar shifts in $b$ and the sine shifts need not commute. Use the Hermitian matrix sign of the whole $K$. For invertible $K$, $S^2=1$, $\{\beta,H\}=H^2/M$, $[Q_5,H]=0$ and $Q_5^2=1-H^2/(4M^2)$. The last two identities use the spin structure of $K$. The free zero requires all sines to vanish and $b<M$. Only the central corner qualifies for the tested offsets. The small-momentum slope is one. Changing a link changes $Q_5$ itself. A conserved quantity at each frozen configuration is insufficient for conservation as the gauge field evolves. This is the electric-field issue identified by the original authors. See also [Clancy](https://arxiv.org/abs/2312.08647).

### Dynamical mass check

We calculate the zero-external-momentum scalar inverse correction per $e^2$ before any mass counterterm. Use the [same two photon completions](../q44_review/Q44_REVIEW.md) as before, minimally gauging the spatial sign kernel and using the usual time component $i e A_0$. All formulas concern this Hamiltonian and coupling. No claim about all possible chiral Hamiltonians follows.

For an internal momentum $k$, let $\hat k_j=2\sin(k_j/2)$, $\omega^2=\sum f_j^2\hat k_j^2$ with $f_j^2=1$ or $1+t_j/6$ for nearest or improved Maxwell. Write $R=|K(k)|=\sqrt{s^2+(b-M)^2}$ and $E=|H(k)|$. For the transition from zero to $k$, set

$$
J_j=\alpha_j\cos(k_j/2)+\beta B(t_j)/\hat k_j,\qquad
V_j=\frac{M}{M+R}(J_j+\beta J_j S(k)),\qquad
P=\sum_j\frac{\operatorname{tr}V_j V_j^\dagger}{4 f_j^2}.
$$

Use the continuous limit on a vanishing component. Differentiating the sign gives the vertex above and $\sum\hat k_j V_j=H(k)$. From $S^2=1$ at second order, the scalar trace of the quadratic contact at zero momentum is $P/(2M)$ before frequency integration. In particular, the second derivative of a link cannot be discarded arbitrarily. The first derivative obeys $\beta V_j=V_j S(k)$. Consequently tracing the exchange numerator with $\beta$ gives $E^2 P/(2M)$ after the spatial sum. The temporal exchange uses $\operatorname{tr}(\beta H)/4=E^2/(2M)$.

In Feynman gauge the spatial contact, spatial exchange and time exchange combine to give the following integrand, integrated over $d^3k/(2\pi)^3$,

$$
\frac{P}{4M\omega}
-\frac{PE}{4M\omega(\omega+E)}
+\frac{E}{4M\omega(\omega+E)}
=\frac{P+E/\omega}{4M(\omega+E)}.
$$

There is a useful sign check. The weighted longitudinal vertex has squared norm $E^2/\omega^2$ by the identity above. In Coulomb gauge the transverse and instantaneous terms give the same answer,

$$
\frac{P-E^2/\omega^2}{4M(\omega+E)}+\frac{E}{4M\omega^2}.
$$

The transverse weight is nonnegative and the second term is positive away from zeros. For this prescription the failure of exact mass protection is structural. It is not a residual obtained by subtracting two nearly equal numerical answers.

| Spatial kernel | Improved photon | Nearest photon |
| --- | ---: | ---: |
| C6 input | .102666 | .118329 |
| Q44 input | .102453 | .117933 |

These are additive mass coefficients in cutoff units per $e^2$, **not measured masses**. They are comparable to the earlier plain Q44 improved result .093054. The gauged sign operator differs from the plain kernels. Both the ordinary-link and improved photon tests fail to keep a zero bare mass at zero. A counterterm could impose that outcome.

The spatial code tests static gauge covariance and the two charge identities on a $3^3$ lattice. It checks the vertex and contact against direct finite differences of an eight-dimensional sign matrix connecting zero and $k$, and integrates the loop frequency numerically at 14 momenta per rule. It also varies $M$ and the integration grid. The two gauge decompositions agree. This is a conditional one-loop calculation. In particular, a compensating coupling to the electric field has not been supplied.

## 3. Treating time and space together

### A protected comparison without a physical fifth direction

Take the spacetime polar operator of [Neuberger](https://arxiv.org/abs/hep-lat/9707022), with the spatial lift chosen here. The [Ginsparg–Wilson identity](https://arxiv.org/abs/hep-lat/9801031) and [Lüscher symmetry](https://arxiv.org/abs/hep-lat/9802011) concern an action. They are stronger than conservation of the spatial charge at each frozen field. With Hermitian Euclidean gamma matrices, in the free continuous-time limit,

$$
X=i\gamma_0 p_0+i\boldsymbol\gamma\cdot s+b-M,\qquad
D=M[1+\gamma_5\operatorname{sign}(\gamma_5 X)].
$$

The regulated tests use covariant time shifts with sine derivative and a temporal Wilson lift $(1-\cos k_0)/a_t$, $a_t=6/N_t$. All links are gauged before taking the sign. This imaginary-time lattice is a calculation device, not a proposed new CO clock. For invertible $\gamma_5 X$,

$$
\{\gamma_5,D\}=D\gamma_5 D/M,\qquad
\{\gamma_5,D^{-1}-1/(2M)\}=0
$$

where the inverse exists. The sign calculation uses only the original coordinate and spin labels. No coordinate for an inner ring occurs.

**Scalar test with varying links.** Expand $D=D_0+aD_1+a^2D_2+\cdots$ in a weak link amplitude. Let $P$ project on the free zero-momentum spinors and let $G_0$ be the free inverse on their complement. For the zero-mean probes $PD_1P=0$. At second order the effective inverse on this subspace is

$$
C=P(D_2-D_1 G_0 D_1)P .
$$

Projecting the chiral identity gives $\{\gamma_5,PD_2P\}=PD_1\gamma_5 D_1P/M$. Using $\{\gamma_5,G_0\}=(1-P)/M$ and the first-order identity between $P$ and its complement gives the same right side for $PD_1G_0D_1P$. Hence $\{\gamma_5,C\}=0$. In particular its scalar trace vanishes. This cancellation uses the time links as well as space. It is independent of a subsequent photon average of these second-order terms.

In a periodic six-time-slice, three-site $x$ test at zero transverse momentum, the Q transverse wave gave +.04679949 and −.04679949. A time link varying with position gave +.13397460 and −.13397460. A mixture gave +.24642164 and −.24642164. The largest absolute scalar residual across both kernels and all six probes was below $7\times10^{-10}$. Separate antiperiodic-time checks of the two chiral identities and gauge covariance had residuals below $3\times10^{-14}$. These tests concern the perturbative additive scalar. They do not derive a nonzero particle mass, address spontaneous breaking or establish an anomaly-free chiral gauge sector.

### Does a more accurate calculation add charged states?

For a spectral value $x$ of $\gamma_5 X$, approximate its sign with $\epsilon_n(x)=\tanh[n\,\operatorname{atanh}(x/c)]$, $c$ larger than the spectral radius. This is the normalized difference of $(1+x/c)^n$ and $(1-x/c)^n$ divided by their sum. At a fixed nonzero gap the error falls exponentially in $n$. The depth $n$ is numerical accuracy. The matrix dimension and number of integrated fermion variables stay fixed. An implementation with uncancelled determinants of extra fields would be a different theory. [Brower, Neff and Orginos](https://arxiv.org/abs/1206.5214) discuss the related distinction in domain-wall algorithms.

Use antiperiodic time, a periodic $3^3$ spatial box and $A_y=a\cos(2\pi x/3+2\pi t/6)$ in physical Euclidean time. At $N_t=6$ and $a=.12$ measure the centered second difference of $-\log|\det D|$ divided by the four-volume. The chiral residual is the maximum operator norm over momentum blocks and the three amplitudes.

| Depth | Q chiral residual | Q response | C response |
| ---: | ---: | ---: | ---: |
| 8 | .3965 | +.018505 | −.032058 |
| 32 | .03788 | +.005102 | −.038487 |
| 64 | .000775 | −.001171 | −.044528 |
| 128 | $3.01\times10^{-7}$ | −.00139824 | −.04477570 |
| 256 | $4.52\times10^{-14}$ | −.00139840 | −.04477589 |
| Exact sign | 0 analytically | −.00139840 | −.04477589 |

Unlike adding physical ring sites, increasing numerical depth converges to a fixed determinant. There is no term growing linearly with the depth here. The early sign change shows why low precision can mislead.

**Limit of this check.** This is one finite-momentum susceptibility, not the photon limiting speed. Its value depends strongly on the box and time regulator. The independent momentum calculation differentiates $S^2=1$ and $[S,\gamma_5X]=0$ twice between the sidebands, then takes the log-determinant curvature. It agrees with direct small-amplitude extrapolation within $2\times10^{-10}$ at $N_t=6$. For Q at $N_t=384$ it gives +.01795 in a $3^3$ box and −.00875 in a $5^3$ box, with different spatial wave numbers. No universal sign, infinite-volume result, common speed or absence of all heavy spectral weight follows. The fixed-depth-variable test and the physical spectrum question must be separated.

### Why this cannot just replace C6

Let $w=b-M$, $z=p_0^2$ and $s^2=\sum_j\sin^2 k_j$. The free contact-subtracted propagator in the continuous Euclidean time limit is

$$
D^{-1}-1/(2M)=-i(\gamma_0p_0+\boldsymbol\gamma\cdot s)\,g(z),\qquad
g(z)=\frac{\sqrt{z+s^2+w^2}-w}{2M(z+s^2)} .
$$

Its exact spectral decomposition is

$$
g(z)=\frac{\max(-w/M,0)}{z+s^2}
+\int_{s^2+w^2}^{\infty}
\frac{\sqrt{t-s^2-w^2}}{2\pi M(t-s^2)}\,\frac{dt}{z+t}.
$$

Rationalization, or the substitution $t=s^2+w^2+y^2$, gives the identity. Direct quadrature verifies it at representative momenta. This describes the scalar factor of the free two-point function. Counting the continuous part as a set of independently charged physical particles would require additional evidence.

Three consequences matter for CO.

1. The isolated light pole has $E=|s|$ where $b<M$, with weight $1-b/M$. For $M=.5$ the axial edge is $\pi/2$ for C and $2\pi/3$ for Q. Both match the corresponding large-ring light region and dispersion. No extra zero-energy corner appears. Matching the pole does not match the complete ring operator or its determinant.
2. A high-energy continuum begins at $\sqrt{s^2+w^2}$. At the axial corner it starts at .5 for C and $7/18$ for Q. The continuum remains even after the numerical sign approximation is exact. This is why the claim that all heavy charged physics disappeared would be too strong.
3. At each fixed spatial momentum a translation-invariant finite-component free Hamiltonian with a time-local linear equation has a rational resolvent in frequency. Projecting a finite number of components still gives a rational function. The square root above gives a branch cut. Therefore this exact continuum-time propagator cannot come from just a finite set of free amplitudes per momentum with a time-local CO Hamiltonian and ordinary time-local linear readout. A history-dependent rule, infinite auxiliary system, nonlocal readout or a different propagator changes the question.

The Euclidean test thus supplies a useful counterexample to the claim that a **physical** ring is the only mathematical way to obtain the chiral cancellation. It supplies no real-time CO replacement yet. Established free reflection-positivity results such as [Kikukawa and Usui](https://arxiv.org/abs/1005.3751) should not be assumed to establish positivity of these interacting anisotropic variants.

## 4. Rest energy in a varying gravitational field

### Conditional proposition

Consider a closed stationary localized source with conserved symmetric total stress, finite moments and sufficiently fast decay to drop surface terms. Include all binding stresses. At linear order on flat space adopt P6's integrated energy plus spatial stress trace and P7e's identification of the same response with the coupling to a prescribed field. Write $\rho=T^{00}$, $S=T^{ii}$ with the repeated spatial index summed. Then

$$
\int (\rho+S)d^3x=E_{\rm rest},\qquad
\int x^a S\,d^3x=0.
$$

Consequently the response to an affine static potential is fixed by the energy and its centroid. For a smooth weak potential varying on a much longer scale than the source, the first undetermined stress contribution is tidal,

$$
\int\phi S\,d^3x=\tfrac12\partial_a\partial_b\phi(0)
\int x^a x^b S\,d^3x+\text{higher moments}.
$$

**Proof.** Integrate $\partial_i(x^j T^{ik})$ and use $\partial_iT^{ik}=0$ to get $\int T^{jk}=0$. Integrating $\partial_i(x^a x^b T^{ic})$ makes $M^{abc}=\int x^a T^{bc}$ antisymmetric in its first two indices. Symmetry of the stress makes it symmetric in the last two. Cycling these identities gives $M^{abc}=-M^{abc}$, hence zero. Taylor expansion gives the remaining statement. This extends the [uniform rest test](../wall_light/WALL_LIGHT.md) and the [G4 stress analysis](../g4_stock_response/G4_STOCK_RESPONSE.md). It is a continuum argument conditional on conservation. A supported, open or time-dependent subsystem need not satisfy it.

### A counterexample to extending the conclusion to every field

Take a unit-energy Gaussian $\rho=(2\pi)^{-3/2}\exp(-r^2/2)$ and $f=\pi^{-3/2}\exp(-r^2)$. Compare zero stress with

$$
T_{ij}=a\,\epsilon_{ikz}\epsilon_{jlz}\,\partial_k\partial_l f,\qquad a=.04 .
$$

The tensor is symmetric and divergence-free. Its trace is $a(\partial_x^2+\partial_y^2)f$. The largest absolute principal stress is bounded by $.428\rho$, so the example does not rely on arbitrarily large stresses relative to the energy. It is a mathematical conserved-source comparison, with no claim that CO yet builds these two bodies.

For $\phi=\cos(qx)$ the energy part is $e^{-q^2/2}$ and the stress part $-a q^2 e^{-q^2/4}$. At $q=.1$ the extra contribution is −.000399. At $.2$ it is −.001584. A constant or linear field cannot distinguish these sources through their stress. For the local vacuum tidal profile $\phi=x^2-z^2$, the identical energy distributions contribute zero by symmetry while the stressed source contributes $2a=.08$ per unit tidal amplitude. Treat this polynomial as a local Taylor coefficient. Numerical Gaussian integration checks the formulas.

### A direct test on the earlier CO Hamiltonian

Use the physical ring here as a benchmark. This test does not assign a real-time dynamics to the spacetime polar action. Set $L=8$, matched rest mass .04, the localized site contact and a periodic ordinary direction of $n$ sites. Use the [P7f endpoint ordering](../../TECHNICAL_APPENDIX.md) with $\phi(x)=\varepsilon\cos(2px)$, $p=2\pi/n$, $N=1+\phi$, $N/W=1+2\phi$. Couple the whole rest matrix $A_m$ with $N$. For comparison let an extra $\phi J$ act on the inner block, with $J$ the calibrated ring excluding the mass contact. That would make this part scale like ordinary travel.

The two equal-energy waves at $\pm p$ mix in this field. The odd sine terms cancel between opposite momenta. If $u_p$ is the normalized inner eigenvector at $p$, the predicted magnitude of the level splitting divided by $|\varepsilon|$ is

$$
\left|u_p^T[A_m+2b(p)F+J]u_p\right|.
$$

For the full rest choice use $J=0$. The factor of two from the two-level splitting cancels the Fourier coefficient $1/2$. Direct sparse diagonalization with all inner modes and two amplitudes verifies the prediction. The table gives this response divided by the rest mass. It is a matrix-element test, not an acceleration measurement.

| Ordinary sites | C full rest | Q full rest | Q ring as travel except contact |
| ---: | ---: | ---: | ---: |
| 32 | 1.063931 | 1.000540 | 1.004126 |
| 64 | 1.016149 | 1.000034 | 1.003701 |
| 128 | 1.004048 | 1.000002 | 1.003674 |
| 512 | 1.000253 | 1.000000008 | 1.003673 |
| Long wavelength | 1 | 1 | 1.003673 |

The full rest prescription has the required limit here. The alternative retains a discrepancy with this contact. Q approaches the limit faster because its lifting term starts at fourth order in momentum. Internal structure, tidal response, additional binding fields and full lattice stress conservation are separate questions. The continuum proposition fixes the total under its hypotheses, without uniquely specifying the microscopic coupling of every link.

## Recommendation

Keep the existing reference and grades. The next useful comparison is a **causal real-time realization test**. Start from the measured pole and the analytic continuous spectral weight. Determine whether a positive, causal memory equation for the retained amplitude can conserve charge and norm with CO's available variables. Check the electromagnetic response of the memory term itself. An approximation that adds a new physical charged state for each pole risks recreating the ring cost. Separately derive the reciprocal stress of the same candidate and compare its tidal term with the conserved-source test above. No new rule earns adoption from the present evidence.

## Reproduction

Use Python 3 with NumPy and SciPy, from this directory with the preceding wall_comparison directory present.

```sh
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in reduction spatial spacetime response gravity; do
    python "$t.py" > "$t.txt"
done
```

[Ring reduction](reduction.py) · [Output](reduction.txt) · [Spatial test](spatial.py) · [Output](spatial.txt) · [Spacetime test](spacetime.py) · [Output](spacetime.txt) · [Determinant check](response.py) · [Output](response.txt) · [Gravity](gravity.py) · [Output](gravity.txt)
