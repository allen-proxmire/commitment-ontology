# Can CO's record supply the memory of the protected particle?

20 December 2026. Follows [relations without a physical ring](../relations_without_ring/RELATIONS_WITHOUT_RING.md), the [wall and light comparison](../wall_light/WALL_LIGHT.md) and the [physical record tests](../physical_record/PHYSICAL_RECORD.md). Conditional research only. The official rules, grades, tunings and falsifiers stand.

**Answer in plain language.** The missing information includes relative phases that can later make two possibilities reinforce or cancel. The amount of action left in a record does not specify these phases. CO already puts phase on unresolved possibilities. It gives no rule yet that supplies the full set of amplitudes found below. A conservative model for those amplitudes exists, but counting them all as physical charged degrees of freedom brings back the earlier electromagnetic problem. There is a different mathematical prescription that cancels the large contribution. It still leaves charged matter and light with different speed corrections.

## 1. Exactly what the history must supply

Keep the previous spacetime overlap comparison, with cutoff units and $M=1/2$. Write $t_j=1-\cos k_j$, $s_j=\sin k_j$, $w=\sum_j B(t_j)-M$, using $B_C=t/2$ or $B_Q=2t^2/9$. C and Q here are **inputs to the overlap construction**, distinct from bare C6, bare Q44 and the physical rings. At each ordinary momentum let $\lambda=\pm |\mathbf s|$ be an eigenvalue of $T=\alpha\cdot\mathbf s$, and $\Omega^2=\lambda^2+w^2$.

Use the retarded resolvent convention $(z+i\mathcal H)^{-1}$. In the preceding Euclidean formula this amounts to evaluating $-i[D^{-1}(p_0=-z)-1/(2M)]\beta$ in the free sector, with the local Euclidean contact removed. The causal transfer in the Laplace half-plane $\Re z>0$ on the branch positive for real positive $z$ is

$$
F_\lambda(z)=\frac{\sqrt{z^2+\Omega^2}-w}{2M(z+i\lambda)} .
$$

Its retarded kernel, with a unit impulse at zero in the causal convention, is

$$
K_\lambda(t)=\frac{\delta(t)}{2M}
+\frac{\Theta(t)e^{-i\lambda t}}{2M}
\left[-w-i\lambda+\int_0^t e^{i\lambda u}
\frac{\Omega J_1(\Omega u)}{u}\,du\right].
$$

This follows from the Laplace transform of $\Omega J_1(\Omega t)/t$, which is $\sqrt{z^2+\Omega^2}-z$. A source contributes by convolution with its **complex** past amplitudes in each momentum and spin sector. A nonempty initial state also requires the corresponding free solution. The impulse here is the instantaneous part of this transfer, distinct from the subtracted Euclidean contact.

An equivalent description carries a pole of weight $Z=\max(-w/M,0)$ and a continuum. Put $E_y=\sqrt{\Omega^2+y^2}$,

$$
F_\lambda(z)=\frac{Z}{z+i\lambda}+
\int_0^\infty \frac{y^2\,dy}{\pi M(w^2+y^2)}
\frac{z-i\lambda}{z^2+E_y^2}.
$$

The two frequency weights in the last factor are $(1\pm\lambda/E_y)/2$ at $\pm E_y$. Both are nonnegative. The continuum dephases, with an oscillatory threshold tail generically of order $t^{-3/2}$ for $w\ne0$, and $t^{-1/2}$ at the merging edge $w=0$ when $\Omega>0$. These powers follow from the small-$y$ weights and the stationary phase at $y=0$. The isolated pole, when present, does not fade. No finite exact lookback time emerged. There is no requirement to keep a literal list of past events if the current coherent state contains equivalent information.

**Normalization limit.** The total spectral weight through $y=Y$ is

$$
Z+\frac{Y-|w|\arctan(Y/|w|)}{\pi M}
$$

with the continuous limit at $w=0$. It grows without bound. For Q at axial $k=.4$ it is 1.85, 5.61 and 20.88 at $Y=2,8,32$. A matrix element of a unitary group in a fixed normalized state has finite total spectral weight. The unfiltered boundary field is a distribution, not a normalized single-particle amplitude. A smeared detector or a cutoff gives finite weights. Normalizing a different detector at each cutoff changes the readout. This matters before identifying a boundary modulus squared with CO's engagement probabilities.

## 2. Can the current rules provide it?

The [appendix](../../TECHNICAL_APPENDIX.md) distinguishes the C1 count and C3 retained action from C5 phase carried by an amplitude. P3 does not return retained record to free stock. C10 explicitly gives unresolved alternatives one count with a phase for each and says renewal alone does not mark the way. C8 engagement can resolve an alternative. This is a reason to look first at **unresolved possibility** for reversible memory. A permanent amount of retained action and the coherent state of a system that holds information are different quantities.

### Equal visible data, different futures

Take two normalized modes and read their equal superposition $v=(1,1)/\sqrt2$. In Q at $k=.4$ choose the pole and a positive-frequency bin centered at $y=1$. Prepare

$$
\psi_\pm=e^{\mp i\pi/4}(1,\ \pm i)/\sqrt2 .
$$

They have identical mode populations, norm, total charge, mean energy and even the same complex visible amplitude $v^\dagger\psi_\pm=1/\sqrt2$. Allow a reversible interval with the same scalar commitment history, for example no resolving engagement and no new record. All population-based counts are identical. After $\pi/[2(E_1-\lambda)]\simeq1.97856$ the detector probabilities are 1 and 0. Replacing the ideal bin by a normalized continuum packet of half-width .02 gives .999814 and $8.94\times10^{-9}$ in the same packet readout.

This counterexample concerns a projection onto one readout and a scalar ledger. The two full C5 states differ. No claim is made that C3 forbids every possible encoding of information in matter. A proposal to turn record into a phase-sensitive reversible register needs a carrier, its dynamics and a reason why it does not settle or decohere the alternatives. A record-only update given the same input cannot predict both outcomes. The finite-state rational-resolvent obstruction in the previous note also remains for a fixed finite number of time-local linear amplitudes per momentum. Nonlinear or infinite relational dynamics have not been excluded.

## 3. A causal realization and its cost

### A reversible auxiliary coordinate

There is an explicit way to generate the entire free kernel. Introduce a mathematical coordinate $x\ge0$ and two amplitudes $a(x),b(x)$ per spinor. Here $x$ labels memory, not a fourth ordinary spatial coordinate in CO. In real time set

$$
i\partial_t\binom{a}{b}=
\mathcal H\binom{a}{b},\qquad
\mathcal H=\begin{pmatrix}T&-\partial_x-W\\ \partial_x-W&-T\end{pmatrix},
\qquad b(0)=0.
$$

$W$ has symbol $w$. The free upper block of $\mathcal H^2$ is $-\partial_x^2+\Omega^2$ with $a'(0)=w a(0)$. Its Robin Green function at the endpoint is $1/(\sqrt{z^2+\Omega^2}+w)$. The upper resolvent of $z+i\mathcal H$ therefore has endpoint value $(z-i\lambda)/(\sqrt{z^2+\Omega^2}+w)=2M F_\lambda(z)$. The bound profile for $w<0$ is proportional to $e^{wx}$. Oscillatory scattering states supply the remaining spectrum. The sign of the boundary condition is essential.

This makes the past dependence a present state of a larger reversible system. It does not explain why CO should contain those states. The half-line and the original finite two-wall ring have different boundary conditions and spectra.

### Checks on causality, probability, charge and energy

- **Time ordering.** The explicit kernel vanishes before an impulse. Numerical Laplace transforms of the retarded expression and the spectral integral agree with the analytic transfer within $10^{-8}$ at the tested real and complex frequencies. A finite-element half-line with a distant endpoint at 60 reduces the boundary resolvent error by about four on each mesh halving.
- **Spatial propagation.** A strictly empty region outside the continuum light cone is absent on this spatial lattice. For a plane source uniform in two transverse directions at $t=4$, Q gives an axial response magnitude .00384 at separation 8 and $5.97\times10^{-10}$ at 16. Keeping the pole alone gives $.000191$ at 16. The continuum cancels much of that far tail. These are response amplitudes, not detection probabilities. At fixed positive time the full Bessel expression is analytic in the spatial trigonometric symbols, in contrast to the truncated pole with an abrupt edge. Temporal retardation alone does not establish relativistic microcausality.
- **Conservation.** With zero endpoint flux and Hermitian $T,W$, integration by parts makes the closed evolution self-adjoint on the reflecting domain. The inner current is $2\,\mathrm{Im}(a^\dagger b)$. Its boundary term vanishes. The full norm $\int dx\,(\|a\|^2+\|b\|^2)$ and, for time-independent fields, the expectation of $\mathcal H$ are constant. Equal electric charge on all components makes the charge current the probability current times that charge. Covariant ordinary shifts give the associated link currents. The signed one-particle Hamiltonian has both energy signs. The calculation does not construct the fully interacting vacuum.
- **Numerical control.** In a closed 120-cell discretization the maximum norm, energy and local continuity residuals over four examples were below $3\times10^{-14}$. Rephasing the states and conjugating the links left the currents unchanged. In the Q low-momentum example the probability in the first ten cells ranged from .016 to nearly 1. A subsystem can exchange probability with the rest. An externally imposed time-varying field can do work, so matter energy alone then need not be conserved.

The numerical test is a closed auxiliary system. It does not prove a positive Hilbert-space realization of the gauge-dependent determinant ratio below. In particular an irreversible engagement and a gravitational energy ledger for that ratio were not assumed.

### The boundary equivalence survives noncommuting gauge fields

There is a useful identity beyond the free solution. Let $D_\tau$ be the anti-Hermitian Euclidean time derivative, $T$ the covariant Hermitian ordinary kinetic term and $W$ the Hermitian lifting term minus $M$. They need not commute. A temporal Wilson regulator can be included in $W$. Set $X=W+\beta(D_\tau+T)$ and $V=X(X^\dagger X)^{-1/2}$ on a gapped finite regulator. The Euclidean equation $(D_\tau+\mathcal H)\Psi=0$ along the auxiliary coordinate, in variables $c=(a+\beta b)/\sqrt2$, $d=(a-\beta b)/\sqrt2$, reads

$$
\partial_x\binom c d=\begin{pmatrix}0&X\\ X^\dagger&0\end{pmatrix}\binom c d .
$$

The decaying subspace has $c=-Vd$. At the near end this gives, wherever the inverse exists,

$$
a=-2M\left[D^{-1}-\frac{1}{2M}\right]\beta b,\qquad D=M(1+V).
$$

Here $b$ is an applied boundary source. The homogeneous closed boundary has $b=0$. The decaying-subspace argument uses the Euclidean field over the full interval. It is not a retarded algorithm for a changing real-time gauge field. In a mixed-link test with a nonzero commutator of the lift and kinetic terms the matrix identity holds within $2\times10^{-14}$. Related prior work on boundary fields and overlap operators includes [Kikukawa and Noguchi](https://arxiv.org/abs/hep-lat/9902022). This calculation uses the specific operator above.

## 4. Electromagnetic response and preferred frame

### Two different theories with the same free boundary calculation

**A physical charged half-line.** Assign a common charge to every amplitude and one ordinary gauge field independent of the auxiliary coordinate. Far from the end, a plane wave of inner momentum $y$ has energy squared $s^2+w^2+y^2$. Its current in ordinary direction $j$ includes the derivative of the lift. Use the occupied-to-empty trace and frequency integral from the [previous photon calculation](../wall_light/WALL_LIGHT.md) with $y$ as an additional anticommuting component. Integrate $dy/\pi$ for $y>0$. The explicit two-block realization with four spin components per block doubles the four-component bulk trace. This convention matters to the numbers. The rotation of the inner derivative and lift on a mesh of width $h$ replaces $y$ by $2\sin(hy/2)/h$ and the lift including offset by $w\cos(hy/2)$, with $y\le\pi/h$.

| Input | Electric coefficient per unit inner length | Magnetic coefficient per unit inner length | Light speed coefficient per unit length |
| --- | ---: | ---: | ---: |
| C | .0921624 | .0653784 | −.0133920 |
| Q | .118430 | .0797030 | −.0193633 |

Mesh refinement and direct integration of the continuum bulk agree on the trend. This is an extensive contribution under the stated charge assignments. The continuum of memory amplitudes cannot be declared ordinary, independently charged physical states without accounting for this cost. A formal first-order coefficient growing with length cannot be extrapolated into a physical speed at infinite length.

**A quotient defining an auxiliary construction.** At finite length $L$ impose $c(L)=0$. Write $C_L$ and $S_L$ for the upper left and upper right blocks of the transfer exponential. For near-end data $c(0)=d(0)$ the far condition involves $C_L+S_L$. For reference data $d(0)=0$ it involves $C_L$. Up to field-independent normalizations their boundary determinant ratio is

$$
\frac{\det(C_L+S_L)}{\det C_L}
=\det[1+V\tanh(L\sqrt{X^\dagger X})]\ \longrightarrow\ \det(1+V).
$$

This is an identity between transfer determinants. It follows by singular-value decomposition of $X$. The numerator and denominator are field dependent. In particular the denominator is not a constant vacuum-energy subtraction. Using the ratio as the matter determinant defines the normalized overlap comparison. It is not forced by eliminating variables from a physical system. See [Neuberger](https://arxiv.org/abs/hep-lat/9707022) and the [domain-wall determinant discussion](https://arxiv.org/abs/1206.5214).

Changes in log absolute determinant from zero field to the same mixed, time-dependent field on the small Q regulator are shown below. Length is an auxiliary transfer parameter here.

| Length | Numerator change | Reference change | Difference |
| ---: | ---: | ---: | ---: |
| 8 | 2.489064 | 2.628499 | −.139434 |
| 16 | 5.116657 | 5.255186 | −.138530 |
| 32 | 10.371842 | 10.510372 | −.138529 |
| 64 | 20.882214 | 21.020743 | −.138529 |

The reference cancels the growing term. This is why the normalized comparison avoids the specific large-length problem. The numerical check uses the mixed links of the preceding spacetime test and independently exponentiates the full transfer matrix at short lengths. This test alone does not give a photon speed.

### Actual small-momentum calculation for the normalized comparison

We now take infinite ordinary volume and continuous Euclidean time. The earlier finite-box susceptibility could not determine the two limiting-speed coefficients. The calculation below separates external temporal from spatial momentum and evaluates the charged-particle correction too. Use the same bare Maxwell normalization as in the wall comparison. All results below are conditional on the overlap action, its covariant links and the chosen Maxwell kernels. They are Euclidean matching coefficients. Interpreting them as physical pole speeds presupposes a satisfactory real-time continuation.

For the photon response give the loop a small infrared mass using $D_m=(1-m/(2M))D+m$. Use the Euclidean Clifford direction $G=\gamma_5$ and $H=GX$. Put $S=H/|H|$, $c=(M+m/2)/(M-m/2)$ and $T=(cG+S)^{-1}$. The irrelevant constant in the determinant drops out. Write $H=H_0+aJ+a^2J_2+\cdots$ for a link perturbation. At free momenta $p,b$ let $r_p=|H_0(p)|$. With $S_1,S_2$ the Taylor coefficients of the sign,

$$
(S_1)_{pb}=\frac{J_{pb}-S_p J_{pb} S_b}{r_p+r_b},
\quad
(S_2)_{pp}=\tfrac12 S_p\left[-(S_1^2)_{pp}
+\frac{[S_0,J_2]_{pp}+[S_1,J]_{pp}}{r_p}\right].
$$

These follow by expanding $S^2=1$ and $[S,H]=0$. The transverse inverse photon kernel is the integral of $\operatorname{tr}[T S_1 T S_1-2T S_2]$ with the two momentum orientations averaged. For a transverse $y$ field take $p,b=k\mp q/2$, with $q$ along time or $x$. The vertex is $G[i\gamma_y\cos k_y+\partial_{k_y}B_y]$. The direct $J_2$ term is independent of transverse external momentum and disappears from its derivatives. The $q_0^2$ and $q_x^2$ coefficients are $Z_E,Z_B$. Then $D_\gamma=(Z_B-Z_E)/2$ with a unit bare kinetic term in each channel. Differentiate at zero external momentum with nonzero $m$ before decreasing $m$. Each $Z$ grows logarithmically, while their difference stabilizes.

For a massless charged field take $c=1$. Project $M(S_2-S_1 T S_1)$ onto $G i\gamma_\mu$ and differentiate in the external $p_\mu$. Contract both vertices and the contact with the same photon propagator. Here $J_2$ must be retained. For a spatial link $j$ with internal photon momentum $k$ the first vertex carries the sine derivative $\cos(p_j+k_j/2)$ and the scalar divided difference $[B(t(p_j+k_j))-B(t(p_j))]/[2\sin(k_j/2)]$. The second vertex has kinetic part $-\sin(p_j)/2$ and scalar part $\cos(p_j)/4$ for C or $2[\cos p_j-\cos^2(k_j/2)\cos(2p_j)]/9$ for Q. The continuous time link has a linear derivative only. The Feynman-gauge propagator weights are $1,f_j^{-2}$ over $k_0^2+\sum_j4 f_j^2\sin^2(k_j/2)$, with $f_j^2=1+t_j/6$ for improved or 1 for nearest Maxwell. The difference of spatial and temporal projections gives $D_c$. Combine in the same integral before removing any photon gap. The massless calculation uses symmetric low-momentum integration. The photon gap checks its infrared prescription.

The C++ implementation reduces the traces by Clifford multiplication and carries Taylor coefficients through second order. The independent Python implementation uses explicit four-by-four matrices and finite differences. Six generic momentum cases check the electric, magnetic, temporal and spatial projections within $2\times10^{-10}$. The quadrature partitions the positive momentum hypercube by its largest coordinate, with a separate temporal tail to infinity. The final two photon mass halvings give log slopes within .06% of $1/(6\pi^2)$. At $m=.02$ the 16-by-40 and 20-by-48 angular and radial grids agree on the coefficients within $2\times10^{-7}$. A small photon gap .002 changes the charged coefficient by less than $2\times10^{-7}$. The convergence estimates cover the numerical calculation, not the choice of completion.

### One clock

Compare to an otherwise identical uncharged free copy, without additional interactions. All three tree-level coefficients are one in the massless limit. The entries below are slopes of speed ratios with respect to $e^2$ at zero coupling, with the photon loop mass reduced to .0003125 as a check on its limiting difference. They are not percentages, empirical bounds or a fit to particular particle species.

| Input and Maxwell kernel | Light / neutral | Charged / neutral | Charged / light |
| --- | ---: | ---: | ---: |
| C, improved | +.002444 | −.089533 | −.091977 |
| Q, improved | +.001745 | −.082044 | −.083790 |
| C, nearest | +.002444 | −.111722 | −.114166 |
| Q, nearest | +.001745 | −.103540 | −.105286 |

The fermion determinant's low-momentum correction to the photon is the same in both Maxwell variants. Changing the Maxwell kernel affects the virtual photon inside the charged self-energy. For orientation, Q on the previous physical ring at $L=24,m=.02$ gave −.42034 for light and −.08238 for charged matter relative to neutral. The normalized construction at the same photon regulator mass gives +.001749 for light. It removes the large ring term, while the charged correction in the small-mass comparison stays near −.082. This is a comparison of different theories and limits. It provides no universal improvement factor. Indeed the physical C ring could give a smaller charged/light mismatch at selected short lengths. The neutral comparison remains decisive. A common change of clock does not close the gap.

## Decision and remaining tests

1. **Keep C3 as written.** The interference test requires reversible phase information about unresolved alternatives. Test whether a detector constructed from C5 and C8 can read a finite normalized combination of the existing amplitudes without assigning a separate commitment to each auxiliary mode.
2. **The decisive open question is the physical status of the quotient.** Test positivity and charge conservation for the normalized, gauge-dependent theory under real-time evolution. The free retarded solution and the Euclidean boundary identity are separate successes. Combining them into a positive interacting CO model would need a causal prescription for the electromagnetic field too. Known [free reflection-positivity results](https://arxiv.org/abs/1005.3751) do not certify this interacting anisotropic variant.
3. **Retain the speed issue.** Require the same physical rule that fixes the quotient to determine the photon and matter kinetic terms. Neither a shared time unit nor the suppression of additive mass by itself enforces equal speeds. The previous choice to allow relative speed adjustments remains in force.

## Reproduce

Use Python 3 with NumPy and SciPy and a C++17 compiler named g++. Run in this directory with the sibling relations_without_ring directory present. The sweep builds its executable in a temporary directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python memory.py > memory.txt
python boundary.py > boundary.txt
python charged_bulk.py > bulk.txt
python sweep.py > matching.txt
```

[Free history](memory.py) · [Output](memory.txt) · [Boundary relation](boundary.py) · [Output](boundary.txt) · [Bulk calculation](charged_bulk.py) · [Output](bulk.txt) · [Matching integrals](matching.cpp) · [Matrix checks and sweep](sweep.py) · [Output](matching.txt)
