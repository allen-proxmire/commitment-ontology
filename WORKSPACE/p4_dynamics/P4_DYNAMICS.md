# Does the flow always point toward greater engagement?

20 December 2026 · Research audit following [stock feedback](../stock_feedback/STOCK_FEEDBACK.md). No change to P4, the core papers, grades, bounds or falsifiers. The tests below concern equations and constructed sources. None is an observation of nature.

**Verdict.** The written P4 is a claim about the direction of the whole current on each link. P1 and P3 already give the current, including a contribution that always points toward greater engagement. They do not require the whole current to point that way at unequal stock. P4 then restricts allowed states. The familiar static weak-field calculation needs no independent direction postulate. The written linear field update does not by itself protect the stronger rule.

**What works.** A small, causal spherical disturbance can coexist with the stronger P4, exact stock accounting and the static inverse-radius field. There the inward field gradient stays larger than the opposing stock gradient. A second, plane-symmetric calculation has no such protection. We give the two tests so that the issue can be decided by what the physical dynamics allows rather than by a preference for one reading.

![Flow opposed to the field on a slab link, and outward propagation of the radial metric response](flow.svg)

## 1. What the repository commits to

| Source | Consequence for this audit |
| --- | --- |
| [Plain introduction](../../CO_INTRO_PLAIN_LANGUAGE/CO_PLAIN_LANGUAGE.md) and [Space and Gravity](../../PHYSICS/SPACE_AND_GRAVITY.md) | State the intuitive direction toward greater taking-in. The gravity paper distinguishes material flow from the propagation of geometry. |
| [Method record](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_record.md), 7 November, “Rewordings” | Makes the statement local to each relation. A result about total inflow through a sphere cannot settle the claim on every link. |
| [Technical Appendix](../../TECHNICAL_APPENDIX.md), P1, P3, P4 and the dependency table | P4 explicitly concerns net flow. Its equal-stock case follows. The unequal-stock claim is posited. No static-only qualifier appears in P4 itself. |
| Method record, 5 December, “Free for a commitment”, and appendix §1 | The held share depends on the commitment's motion and the field. Compare both ends using the same specified family of observers. A comparison of unrelated moving clocks would be ambiguous. |
| Appendix §2 and [One Page](../../ONE_PAGE.md) | In the static calculation, the imposed profile, draw balance, reference stock identification and clock/route readings do the work. P4 supplies no further coefficient or speed. |
| [Open Directions](../../OPEN_DIRECTIONS_notes/OPEN_DIRECTIONS.md), “What carries the field” and “The update rule” | Diffusion of stock was rejected as the carrier of gravity. The linear geometry update is a separate object. Its static operator, signal support and relation to the ledger all require checks. |

Three things that can diverge are the local held fraction $h$, the instantaneous draw $d$ and the amount of retained record $R$. In particular, an exterior link can have a field gradient where both ends have zero local material draw. Below we use the explicit $h$ reading of P4. Outside the stationary setting, using the instantaneous lapse as a rest-clock reading is an additional test convention. The common-tick river velocity is not identified with a stock current.

### The exact dependency

Let $P_i>0$ be total stock, $N_i=1-h_i>0$ the free fraction, $x_i=\ln(P_i/P_0)$ and $U_i=-\ln N_i$. Take positive $J_{ij}$ to mean motion from $i$ to $j$. P1 and P3 alone give

$$
J_{ij}/g=(x_i-x_j)+(U_j-U_i),\qquad g>0.
$$

The two terms are an algebraic decomposition of one current. They need no independent carriers. The second term always favors greater $h$. If $h_j>h_i$, strict P4 for the **net** current holds precisely when

$$
\ln(P_j/P_i)<U_j-U_i .
$$

Equality gives zero. When the two field values are equal, only the stock gradient contributes. A weak version allowing zero still fails for opposing signs. The previous illustrative unequal-stock pair establishes logical independence on unrestricted positive states. The calculations below ask whether a proposed evolution can actually reach opposed signs.

As long as this current is used, P4 adds no evolution equation. It can instead be a **compatibility requirement** on geometry, initial data and sources. Replacing net flow with the field contribution would weaken the present claim. Restricting it to the static equal-stock sector would also be a revision. Neither is silently assumed here.

## 2. Test the geometry already on record

The 11 November method entry “the update rule for all ten carriers” gives the harmonic-gauge recurrence for the trace-reversed metric. In units $c=\ell=\tau=1$ the normalized weak lapse combination $U=(\bar h_{00}+\sum_i\bar h_{ii})/4$ obeys

$$
U^{t+1}=2WU^t-U^{t-1}+d^t/g,\quad
W=\prod_i c_i-r\left[\sum_{i<j}a_i a_j-\tfrac32\prod_i a_i\right],
\quad c_i=\cos k_i,\quad a_i=1-c_i,\quad 0<r<1/2.
$$

Here $U$ is the linear approximation to $-\ln N$. We test the favorable case in which the normalized active source and positive draw coincide, with the appendix's stiffness/conductance matching. See the [source audit](../p6_source_audit/P6_SOURCE_AUDIT.md) for why that identification is not general. The later [G3 result](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G3_lattice_gauge/G3_result.md) selects staggered placement among tested costs. It explicitly leaves discrete time outside its scope. [G4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/G4_result.md) tests a matter conservation problem. Neither result proves that this particular recurrence implements every requirement of P7e or enforces the stock inequality.

### Static test on a cube

Let $L=2\sum_i a_i$ denote the positive nearest-neighbor Laplacian. Define $Y=U-x=-\ln(F/P_0)$ with $F=P(1-h)$. Stationary stock balance demands $LY=d/g$. Stationary geometry gives $KU=d/g$, with

$$
K=2(1-W)=L-2(1-r)\sum_{i<j}a_i a_j+2(1-3r/2)\prod_i a_i.
$$

Along an axis $K=L$. In more than one dimension they generally differ beginning at fourth order in wave number. Requiring $P=P_0$ exactly demands $U=Y$, which fails for general sources. Allowing $P$ to vary repairs these two balances via $P=P_0 e^{U-Y}$, but need not repair P4. It also leaves the static stretch/clock identification to check separately.

[The static calculation](static.py) uses a box pinned to the reference on every face. The source is a positive fundamental sine mode plus two small modes (2,1,1) and (2,3,1). A stationary rest density with no momentum or stress is conserved at the linear order tested. The two small modes oppose each other across the central x link. Their relative coefficient is **deliberately selected** halfway between the two gradient-zero values. The calculation is an existence test, not a generic prediction. We independently reapply both operators in real space.

| Interior size | $r$ | $\Delta U$ | $J/g=\Delta Y$ | Largest equal-stock residual / peak source |
| ---: | ---: | ---: | ---: | ---: |
| 12³ | .25 | +1.075 × 10⁻⁹ | −9.959 × 10⁻¹⁰ | 2.52% |
| 24³ | .25 | +1.373 × 10⁻¹⁰ | −1.345 × 10⁻¹⁰ | .684% |
| 48³ | .25 | +1.742 × 10⁻¹¹ | −1.733 × 10⁻¹¹ | .178% |

The source is retuned at each resolution. Scaling its amplitude down keeps the linear sign disagreement. The residual shrinks with refinement. This challenges using the two different stencils as exact lattice identities. It does not overturn their common long-wavelength limit. [Output](static.txt)

### Signal speed needs a separate check

In the same written stencil set $k_y=0$. A transverse perturbation $T_{yy}$ independent of $y$ with all other perturbations zero obeys the linear source conservation condition. It can be placed on a positive stationary background. The coefficient of $2W$ at a face diagonal in the remaining plane is $(1-r)/2$. From a unit deposited perturbation the corner at $(m,m)$ after $m$ more ticks has coefficient $[(1-r)/2]^m$, since only one sequence reaches that corner. At $r=.25$, $m=3$, this is .052734375. Even counting a tick to deposit the source, the displacement $\sqrt{18}$ exceeds four unit light steps.

Thus the recurrence has finite stencil support but **does not have a strict unit Euclidean front per tick** under that distance assignment. A group-speed scan does not establish such support. This is a statement about the computed metric variable. Establishing a measurable faster-than-light signal would require a physical source, gauge-invariant detector and a specified microscopic distance convention. [Front test](front.py) · [Output](front.txt)

## 3. Can flow reverse even where the field and stock use the same spatial operator?

Yes, under the instantaneous rest-clock and synchronous stock conventions tested here. Take a slab uniform along two axes. The recorded stencil then reduces exactly to the unit-speed axial wave equation. Only the 00 and yy trace-reversed components are needed. A transverse stress perturbation $T_{yy}(x,t)$ is divergence-free since it has no y dependence. Energy density stays constant. This is a conserved prescribed stress test. We have not generated the pulse from the full matter walk.

Use nine interior sites with reference boundaries, $g=1$, $P_0=8$ and steady normalized density $\rho=10^{-5}$. Start from $U_i=\rho i(10-i)/2$, $P_i=P_0$. With $L$ now the one-dimensional positive Laplacian use

$$
U^{t+1}=2U^t-LU^t-U^{t-1}+d^t,\quad
P^{t+1}=P^t+L(U^t-x^t)-d^t,\quad R^{t+1}=R^t+d^t .
$$

Add $a=.45\rho$ in transverse pressure at the centre for one tick. At tick 20 an opposite pulse cancels the reflected wave in this ideal box. Both total draws are positive. The result at tick 2 is independent of the later cancellation or distant boundaries.

Let the positive direction be from centre to right. At tick 1 the central stock is $P_0-a$. Put $b=-\ln(1-a/P_0)$. At tick 2 the central and right stocks are $P_0+a+2b$ and $P_0-a-b$. The wave has moved one site. Therefore

$$
\Delta U=a-\rho/2,\qquad
J/g=a-\rho/2+\ln\frac{P_0+a+2b}{P_0-a-b}.
$$

At the chosen amplitude the field term is $-.05\rho$ and the net current is $+.08359375\rho$. P4 fails on that link even though all stocks began equal and the geometry update was the recorded axial one. The sign difference persists at arbitrarily weak amplitude if $a/\rho$ is held fixed. The test carries the exterior supply explicitly and verifies arrival at one link per tick. [Slab test](slab.py) · [Output](slab.txt)

**What is and is not diagnosed.** This removes the previous one-link relaxation law as the sole explanation for the reversal. It does not remove the new assumptions about dynamic $h$, updating the stock and admitting the prescribed source. In particular, the clock convention for a changing field is open. The result rules out automatic enforcement by the tested equations together. Other P7 completions remain open.

## 4. Constructive test with conservation, causal propagation and a static exterior

For a positive control use the **continuum retarded linear tensor field in spherical symmetry** and a discrete shell ledger. This is a different realization from the three-dimensional split stencil. It tests whether the desired properties can coexist without putting the field in instant equilibrium. It is self-consistent for prescribed conserved sources to the tested order. Matter backreaction, strong fields and a microscopic derivation are outside this construction.

### Source and field

Set radial spacing, $c$, tick and reference conductance per unit area to one. Absorb the weak-field normalization into the density and stresses and omit the common $4\pi$ in shell totals. A uniform ball of density $\epsilon=10^{-6}$ has radius $a=10$. Its static field is

$$
U_0(r)=
\begin{cases}
\epsilon(a^2/2-r^2/6),&r\le a,\\
M/r,&r>a,
\end{cases}\qquad M=\epsilon a^3/3 .
$$

Here $M$ is the exterior coefficient, corresponding to $GM_{\rm phys}/c^2$ when units are restored. As in the appendix the coupling scale is supplied, not newly predicted. The static rest-clock and route identifications recover $1-U_0$ and $1+U_0$ at first order. This checks the Newtonian weak field. It is not a new derivation of higher-order tests or of the full metric.

Keep density fixed, with zero momentum density. Add radial stress $p_r=A(r)q(t)$ and equal tangential stresses $p_t=(A+rA'/2)q(t)$, where

$$
A=.12\epsilon\,[1-(r/6)^2]_+^3,\qquad
q(t)=\sin^2(\pi t/12)\quad (0<t<12)
$$

and $q=0$ otherwise. Flat-space stress conservation holds because $\partial_r p_r+2(p_r-p_t)/r=0$. The stress trace profile $S=3A+rA'$ integrates to zero with weight $r^2$ by a boundary term. The local total active source $\rho+Sq(t)$ stays nonnegative. No body is being created or moved by hand. The pressure history itself is an imposed input, without a material equation of state.

For a conserved source the harmonic linear tensor solution is the retarded integral component by component. We need only the lapse combination. Integrating over angles gives

$$
U(r,t)=U_0(r)+\frac1{2r}\int_0^6 y S(y)
\int_{|r-y|}^{r+y} q(t-u)\,du\,dy .
$$

This is the retarded metric response projected onto the chosen coordinates. The changing exterior lapse in a spherical calculation is **not evidence for scalar gravitational radiation**. The test concerns propagation of a coordinate field and the assumed clock reading. It does not compute a gauge-invariant gravitational-wave signal.

### A conservative ledger that matches the static field

At integer radii $j=1,\ldots,48$ use volume weights $v_j=j^2$ and edge conductances $g_j=j(j+1)$, the aggregate of radial links. Let $\phi_j(y)=[1-|y-j|]_+$. Project the source $D=\rho+Sq$ as

$$
d_j=j\int y\phi_j(y)D(y,t)\,dy .
$$

This placement is chosen for the radial comparison. It preserves the total because $\sum_j j\phi_j(y)=y$. In steady state $w=rU_0$ satisfies $-w''=r\rho$. Integration against the same hat gives $2w_j-w_{j-1}-w_{j+1}$. Multiplying by $j$ yields exactly the divergence of the weighted gradient, so the field and stock agree on every static shell, including inside the body.

Define $J_j=g_j[(x_j-U_j)-(x_{j+1}-U_{j+1})]$ outward, $J_0=0$. Update

$$
v_j(P_j^{t+1}-P_j^t)=J_{j-1}-J_j-d_j,\qquad
R_j^{t+1}-R_j^t=d_j .
$$

Use $P_0=8$ as reference stock per volume, pin the exterior stock at radius 49, and continue the retarded field there. The exterior supply equals minus the outer current. No interior link creates stock. The field uses only the past light cone, the ledger advances at most one shell per tick and the one-step projection is read at the start of a tick. This radial support result does not establish a three-dimensional microscopic cone.

### Checks

- In 240 ticks the total retained is .08. The exterior supplied .07999999976. The free region's stock change accounts for the difference of about $-2.42\times10^{-10}$. Conservation is checked at every tick.
- The disturbance first appears at radii 10, 20, 30 and 40 at ticks 5, 15, 25 and 35. The code tests zero response before the radial front in the field and stock. The exterior profiles of $r\,\Delta U$ agree after the corresponding propagation delay.
- Every tested current points inward. In the reference run the minimum inward field step is $1.38\times10^{-7}$, while twice the largest $|x|$ is $4.70\times10^{-8}$. Even the worst possible opposing log-stock difference is too small to reverse a link. Runs with pressure prefactors .01, .12, .25 and .5 all pass.
- Once the wave has exited, the static source and field balance. The remaining stock step is logarithmic averaging. By the mean-value theorem the sum of neighbor weights is at most $2/\min P$ since $g_{j-1}+g_j=2v_j$. With $\min P>2$ each update is a convex combination, including the boundary where present. The residual log-stock range cannot grow. The checked margin after exit therefore protects the direction at later ticks as well.

[Shell calculation](radial.py) · [Output](radial.txt)

## Decision

| Interpretation | Assessment |
| --- | --- |
| Net flow always points toward larger $h$ | Independent constraint at unequal stocks. Tested geometry does not enforce it in general. Keep it under review. |
| Net flow has that direction at equal stocks | Exact P1/P3 consequence. Enough for the equal-stock part of the static derivation. |
| Greater engagement contributes flow in that direction at fixed stocks | Exact decomposition, compatible with reversals. A candidate clarification if the stronger statement cannot be defended. |
| P4 determines the speed of gravity | Unsupported. Propagation and causal support need their own field test. |

**Recommendation.** Keep the formal rule unchanged while checking the last two unproved connections. First replace the prescribed transverse stress with an actual local matter evolution and compute the physical clock comparison on the same link. Second, choose a single compatible field and stock discretization, and test a localized gauge-invariant response against the strict cone. The spherical example gives static and causal benchmarks. If a reversal persists for admissible CO matter and operational clocks, narrow P4 to the directional contribution and state the sufficient condition for the net current separately.

## Reproduction

Use Python 3, NumPy, SciPy and Matplotlib in this directory. No external data files are needed.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in static front slab radial; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[Figure code](figure.py) · [Plot](flow.svg)
