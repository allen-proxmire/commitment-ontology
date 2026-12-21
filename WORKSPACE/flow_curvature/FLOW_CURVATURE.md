# Does matter change the distance inferred from possibility flow?

20 December 2026 · Follow-up to [Which distance does a signal obey?](../causal_relations/CAUSAL_RELATIONS.md) at `f61237f6cd44244376db3b26240769175d1fde9e`. Research comparisons only. No change to CO's core, grading, fits or falsifiers.

**Main finding.** A source can produce a clock gradient and an inward flow while leaving the distance inferred from small stock disturbances exactly unchanged. This happens for fixed conductances, equal total stock, and a fixed background held fraction during the probe. The previous recovery of flat distance therefore leaves a substantial question open. What changes the way a relation transmits a disturbance when matter is present?

A second finding helps narrow that question. In the static isotropic model, the link weighting that carries the steady flow has **no first-order change** when the clock and spatial stretch have the desired opposite responses. A wave can still slow down at first order if its response to acceleration changes. Measuring only steady flow would miss that difference.

![Three responses to a static source and short versus longer distance errors on five irregular graphs](distance.svg)

## 1. Put matter into the distance test

[Source calculation](matter.py) · [Output](matter.txt)

Write $N=1-h$, $U=-\ln N$, $F=NP$ and $Lf_i=\sum_j g_{ij}(f_i-f_j)$. The [appendix](../../TECHNICAL_APPENDIX.md) P1 and P3 give the signed current $J_{ij}=g_{ij}\ln(F_i/F_j)$. As a test of stock relaxation take the continuous balance law on a fed patch

$$
\dot P=-L\ln(F/P_0)-d .
$$

At constant $P=P_0$ the stationary equation is $LU=d$. Add a small stock perturbation $p$ while holding the source, field and links fixed. Then

$$
\ln(F/P_0)=-U+\ln(1+p/P_0),\qquad
\dot p=-L\ln(1+p/P_0).
$$

Even before linearization, the static source cancels. The linear generator is $-L/P_0$ both with and without the source. This is a controlled comparison of stocks in the same graph. A probe that changes the field itself, a nonuniform equilibrium stock or a changing link law need not obey it.

On a cube of side 25, pin the exterior to the reference and use a Gaussian draw of width three sites scaled to peak $U=0.05$. Solve the balance independently by a sine transform. The stationary residual is below $10^{-14}$. A centered derivative in a random direction agrees with the rescaled linear generator to $1.8\times10^{-8}$. The heat comparison uses the origin and a site two hops away.

| Smoothing scale | Original stock distance ratio | Spatial weight supplied | Optical weight supplied |
| ---: | ---: | ---: | ---: |
| 1 | 1.00000 | 1.04875 | 1.09850 |
| 2 | 1.00000 | 1.05234 | 1.10793 |
| 4 | 1.00000 | 1.04758 | 1.09873 |

Ratios compare the same probe with and without the source. The two positive controls replace the constant site measure by $N^{-2}$ and $N^{-4}$ respectively, keeping the link Laplacian fixed. Use the symmetric operator $M^{-1/2}LM^{-1/2}$ for measure $M$. The normalized heat overlap cancels the endpoint factors associated with this representation. In a locally uniform patch the controls encode the weak-field spatial stretch $1/N$ and optical delay $1/N^2$. Their peak targets are 1.05127 and 1.10517. The finite heat measurements sample neighborhoods. Their values show what the added information does. They cannot serve as independent evidence for that information.

### Why the link weight can be nearly blind to gravity

Use the static isotropic reading, outside a horizon, with spatial metric $W^2\delta_{ij}$ and lapse $N$. The [11 November gravity record](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_record.md), “the relations' field energy draws,” distinguishes the flat shortcut from the lapse-weighted flux on a curved network. There $W=\psi^2$ and the exterior relation is

$$
\nabla\cdot(W\nabla N)=0,\qquad W\nabla N=NW\nabla\ln N.
$$

Thus the coefficient of the logarithmic gradient in this continuum balance is $A=NW$. This is an effective coefficient including geometry and clock weighting. It need not be the microscopic bare conductance. Put $N=1-u+O(u^2)$ and $W=1+\gamma u+O(u^2)$. Then $A=1+(\gamma-1)u+O(u^2)$. For $\gamma=1$ the linear terms cancel. In the exponential shortcut $A=1$ exactly. With the isotropic Schwarzschild comparison $A=1-u^2/4$.

Suppose a wave variable obeys $M\partial_t^2f=\nabla\cdot(A\nabla f)$ with coefficients locally frozen. Its speed is $\sqrt{A/M}$. Matching P7f's coordinate signal speed $N/W$ with that same $A$ requires

$$
M=W^3/N .
$$

In three spatial dimensions this is the proper volume factor divided by the lapse. With $\gamma=1$ it changes as $1+4u$ even though $A$ has no linear term. This identifies a **required response under the matching assumptions**. It is not a derivation of $M$ from free stock or a claim that the full tensor equation is scalar. The candidate's dependence on volume makes assuming it as a derivation of geometry circular. A future test must obtain it from independently specified dynamics. [The web](../../OPEN_DIRECTIONS_notes/the_web.md) likewise distinguishes giving links the right geometry from explaining why they acquire it.

### Curvature provides a harder test than stretch

[Curvature calculation](curvature.py) · [Output](curvature.txt)

In the following continuum diagnostic set the cosmological constant to zero and test a static vacuum slice. These benchmark equations belong to the geometric sector. They are additional inputs to a P1 calculation. For $W=\psi^2$, the spatial scalar curvature is $R=-8\psi^{-5}\Delta\psi$. If $R=0$, then $\psi$ is harmonic. With the flux equation, $\psi N$ is harmonic too. For a spherical exterior with matched leading mass normalization this gives $\psi=1+v$, $\psi N=1-v$ with $v=m/(2r)$. Equivalently $W=4/(1+N)^2$ on this branch. This route imports the scalar vacuum constraint and normalization.

There is an instructive further test. Let $v$ be any sum of exterior inverse-radius terms. The same two harmonic identities hold away from the centers. They do not guarantee the remaining static tensor condition $E_{ij}=N\,\mathrm{Ric}_{ij}-D_iD_jN=0$, where $D$ is the spatial covariant derivative. Compute it directly with $f=\ln W$ using

$$
\mathrm{Ric}_{ij}=-f_{,ij}-\delta_{ij}\Delta f+f_{,i}f_{,j}-\delta_{ij}|\nabla f|^2,
\qquad D_iD_jN=N_{,ij}-f_{,i}N_{,j}-f_{,j}N_{,i}+\delta_{ij}\nabla f\cdot\nabla N .
$$

At one mass with $m/r=0.1$ the following choices all obey the scalar lapse flux equation.

| Spatial and clock inputs | Spatial scalar | Largest absolute tensor residual component |
| --- | ---: | ---: |
| Flat $W=1$, $N=1-2v$ | 0 | 0.2 |
| Shortcut $W=e^{2v}$, $N=e^{-2v}$ | −0.01637 | 0.01810 |
| $W=(1+v)^2$, $N=(1-v)/(1+v)$ | 0 | below $10^{-13}$ |

The last branch has nonzero orthonormal Ricci eigenvalues $(-0.14924,0.07462,0.07462)$ even though their sum vanishes. A zero scalar alone can hide curvature. The shortcut is included beyond its intended leading spatial accuracy to expose why that restriction matters.

Put two masses 0.05 at $x=\pm1$ and use the last branch with their summed $v$. At the midpoint $v=0.05$, both harmonic equations still hold, but $E$ has diagonal $(0.0090703,-0.00453515,-0.00453515)$. In fact at that symmetry point $E=2v\,\mathrm{Hess}(v)/(1+v)^2$. This rules out using simple static superposition to deduce the full geometry. A momentarily stationary two-body configuration can evolve. There is no requirement that two unsupported bodies form a static vacuum solution. The [gravity paper](../../PHYSICS/SPACE_AND_GRAVITY.md) already limits the spherical common-tick river description. These computations refer to static slices and do not identify their curvature with that of a different slicing.

## 2. Does the ruler work on an irregular or growing web?

[Design recorded locally before this run](DESIGN.md) · [Finite graphs](finite.py) · [Output](finite.txt)

Use the previous overlap comparison with $H_s=\exp(-sL)$,

$$
d_s^2(i,j)=-4s\ln\frac{H_s(i,j)}{\sqrt{H_s(i,i)H_s(j,j)}} .
$$

The smoothing parameter is mathematical. The graph supplies no clock calibration. On a connected finite graph this expression eventually collapses as the kernel mixes. To choose a scale before looking at the geometric error, compute $-2\,d\ln H_s(0,0)/d\ln s$ and the change in eight distances. Scan scales 0.5 through 16 by doubling. Take the second of the first two consecutive scales with return slopes within 0.4 of three and an RMS fractional distance change below 10%. This explicitly assumes a three-dimensional target. There was no external registration.

Test cubic patches and five seeded clouds. In each cloud place the probes first, then thin random points by excluding any with an earlier candidate within 0.72. Take nested cuts at coordinate half-widths 5, 8 and 12. Connect each site to its six nearest neighbors and make the links undirected. Coordinates construct and score the test. The selector sees just the graph and probe identifiers. Scrambling identifiers in one irregular example leaves the results unchanged within $10^{-8}$. Use the first reference length to calibrate and report the relative root mean square error on the other seven.

| Network | Half-width 5 | Half-width 8 | Half-width 12 | Longer trips at 12 |
| --- | ---: | ---: | ---: | ---: |
| Cubic | 0.96% | 0.50% | 0.59% | — |
| Cloud 1 | 35.2% | 35.3% | 35.3% | 14.4% |
| Cloud 2 | 39.6% | 39.4% | 39.4% | 16.0% |
| Cloud 3 | 12.4% | 12.2% | 12.2% | 13.8% |
| Cloud 4 | 3.6% | 3.9% | 3.9% | 4.0% |
| Cloud 5 | 52.2% | 51.0% | 51.3% | 21.7% |

The planar negative control selected no scale. The irregular examples show that a stable reading can be a poor ruler. The graph has lost information about the original drawing. Different embeddings with the same neighbor list are indistinguishable to this diagnostic.

**Follow-up controls chosen after the first run**

- [Growth and weighting](growth.py) · [Output](growth.txt). With an optimized overall multiplier fitted on all eight lengths, short-trip errors remain 3.6% to 31.7%. Even supplying inverse length or inverse square length weights from the drawing improves only one cloud consistently. Rebuilding neighborhoods can delete old edges. In a second growth experiment retain all old edges and add new ones on enlargement. Two clouds then select no scale, and the others have 35.6%, 12.7% and 4.1% error. These are snapshots, without a C7 generation law or an evolving heat pulse through births.
- [Degree cap](capped.py) · [Output](capped.txt). Original maximum degrees reach 13, potentially exceeding P7a's illustrative shared-feed budget. Keeping shorter existing edges first up to degree eight leaves all five graphs connected, with errors from 6.7% to 51.0%. This checks one capacity concern without claiming the clouds are admissible CO vacua.
- [Longer trips](farther.py) · [Output](farther.txt). Choose the nodes closest to twice the original offsets in the same large clouds. Score against their actual positions. Median error falls from 35.3% to 14.4%. Two cases worsen. The reference length and endpoints also changed. This suggests testing many-link averages at fixed physical separations under refinement. It is not convergence evidence by itself.

## 3. Give light and gravity directional propagation

[Directional calculation](directional.py) · [Output](directional.txt)

Test a staggered forward update with a node velocity $u$, oriented edge flux $q$ and spatial difference $D$. Each step first advances $q$ by $\Delta t A Du$, then advances $u$ by $-\Delta t M^{-1}D^\dagger q$ using the updated flux. The two variables carry right- and left-moving combinations. Eliminating flux gives a second-order wave equation. Using two half-steps per original tick is a new timing choice. The previous single-step checkerboard instability motivated it.

In a homogeneous unit web the dispersion is

$$
\sin^2(\omega\Delta t/2)=\Delta t^2\sum_{i=1}^3\sin^2(k_i/2).
$$

With $\Delta t=1/2$ the right side is at most $3/4$. At $k=(0.03,0.02,0.01)$ the phase speed is 0.9999854. Two transverse vector and two transverse traceless tensor inputs propagate with the same phase over 600 substeps. The polarizations and their shared operator are supplied. This does not derive field content, gauge constraints or coupling to matter.

Now prescribe $W=1+0.10(1+\tanh(x/22))$, $N=1/W$. Use a transverse optical comparison $(A,M)=(N/W,W/N)$ and the proposed gravitational principal part $(NW,W^3/N)$. They have the same local characteristic speed by construction. Send a right-moving Gaussian of width nine past probes at $-100$ and $100$. The integrated travel time $\int W/N\,dx$ is 243.5601, against 200 in vacuum.

| Spatial step | Vacuum peak interval | Light | Gravity |
| ---: | ---: | ---: | ---: |
| 1 | 200.2310 | 244.0649 | 244.0482 |
| 0.5 | 200.0579 | 243.6868 | 243.6703 |
| 0.25 | 200.0145 | 243.5917 | 243.5752 |

The finest transmitted peaks are 1.0000 and 0.8314. Equal characteristic speeds leave different amplitude transport and finite-pulse timing. Relative drift of the staggered invariant is below $2\times10^{-15}$. The layer is a controlled medium, without a self-consistent stress source or the lower-order terms of the full gravity equation.

**Failure of a sharp front.** At unit spacing an initially localized displacement gives a nonzero axial tip at distance eight by time four, with amplitude $(1/2)^{16}=1.526\times10^{-5}$. There is exactly one outward path to that tip in eight substeps. This is an explicit support failure even though the long-wave speed is close to one. Keeping directional flux and shortening the step buys stability here at the expense of the original one-hop timing. A physical signal claim would require a detector and record comparison as in the previous audit.

## 4. Try to break the weaker P4

[Flow and allocation tests](signs.py) · [Output](signs.txt)

The weaker statement that the engagement term favors greater engagement follows identically from $J/g=\Delta U-\Delta\ln P$. The substantive issue is whether removing the independent net-sign restriction admits unacceptable histories. Hold $N$ externally fixed, use unit links, no sinks or births, and evolve the continuous P1 balance on a closed graph. This is a local admissibility test, without field backreaction or an assertion that the chosen clock pattern is a complete CO solution.

A three-site fork starts with free amounts $(4,3.99,3.6)$ and clock factors $(0.99,0.98,0.97)$. Both currents initially run from the center toward more engaged neighbors. The stronger P4 holds. The center's larger outflow on the second link makes the first reverse by time 0.25. At time one those currents are −0.01447 and +0.06448. Stock stays positive and conserved, and every endpoint can cover half of every incident link at the sampled times. The monotone functional $\sum P_i(\ln F_i-1)$ has derivative $-\sum_{\rm edges}(\ln F_i-\ln F_j)^2$ in these units. Reversal alone is compatible with ordinary relaxation.

**A genuine supply problem for both readings.** Under the P7a interpretation where endpoints provide the free quantum of each relation, any subset of places must collectively supply at least as many free quanta as its internal edges, even allowing arbitrary sharing. Take seven mutually connected places, each with one private leaf. The seven places have 21 internal links. Start each with 3.6 free units, each leaf with two. All links can be covered initially. Use $N=0.98$ inside and 0.99 on leaves. The outgoing currents oppose stronger P4. At time two the core holds $7(2.99662)<21$. A linear program independently verifies that no redistribution of each link's cost between its endpoints can cover the deficit.

Swap the clock factors so every nonzero current now obeys stronger P4. At time two the same failure occurs with 2.99008 units per core place. With equal initial total stocks of five and clock factors 0.72 and 0.40, flow also obeys stronger P4 and the shortfall appears by time five. By symmetry the internal currents vanish, and each outward flow remains positive until the two free amounts equilibrate. This is independent of tiny numerical signs on internal edges.

These trajectories test the consequences of ignoring a floor during the trial evolution. If the link budget is mandatory, admissibility ends at the first violation. They demonstrate that P1 and either reading of P4 fail to enforce that budget automatically under the assumed free-stock accounting. They do not establish that abandoning the stronger sign uniquely causes a physical failure. Whether an observer-dependent free share is the actual link budget needs its own justification. A model with a separate committed reserve or disappearing links would have different premises.

## Decision and next tests

1. Keep P4 under review. Establish what is reserved for an existing relation and whether the transport law itself protects it. Test reserve accounting against the clock rule and static flux before introducing a new restriction.
2. Prioritize an independent measurement of the coefficient of acceleration. Use a specified local exchange process, with only the clock factor, available amounts and link data as inputs. Compare its inferred $M$ to $W^3/N$ without using $W$ in the construction. Require it also to predict pulse amplitudes or another independent observable.
3. For distance, compare the same physical probe pairs over increasingly fine irregular webs with independent calibration and controlled connectivity. Keep the finite-speed support test separate from agreement of peak times.

## Reproduce

Python 3.12, NumPy 2, SciPy and Matplotlib were used. Run in this directory with the fixed seeds in the scripts.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in finite growth capped farther matter curvature directional signs; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure code](figure.py) · [Figure](distance.svg)

