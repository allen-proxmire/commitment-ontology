# Light, matter and the cost of a longer mass ring

20 December 2026. Follow-up to [the mass-wall comparison](../wall_comparison/WALL_COMPARISON.md) and [the Q44 calculation](../q44_review/Q44_REVIEW.md). This is a conditional one-loop and weak-gravity study under WORKSPACE. No change to C6, P6, P7f, grades, observational ceilings or falsifiers.

**Result in plain language.** A longer ring keeps the two sides of the light particle apart, which protects its mass. That same change gives the electromagnetic field more charged states to interact with. The light particle's own speed correction soon levels off. The correction to the speed of light keeps growing over the tested range. Changing everyone's clock together cannot make the three speeds agree. Counting only the light state would miss most of the effect.

For gravity the decisive check is whether changing the scale of ordinary space changes the mass of a particle sitting still. If the ring is entirely internal and the particle is a closed stationary whole, its complete rest energy must enter the clock and the long-wavelength gravitational source once. Those conditions constrain the total. They leave room for a more detailed allocation of internal stress.

## 1. Model and comparison

Use the [B4 ring](../../PHYSICS/MATTER.md) with $2L$ sites, equal halves of mass $+1/2,-1/2$, continuous time and unit spatial spacing. The three kernels are C (C6 throughout), H (Q44 in ordinary space, C6 inside) and Q (Q44 throughout). The lifts are $B_C(t)=t/2$ and $B_Q(t)=2t^2/9$ at $t=1-\cos k$. All use the sine kinetic term. Details of reflection $F$ and the real symmetric rest matrix $A$ are in the preceding comparison.

Subtract the finite-size residual $\lambda_0 uu^T$ to set a common mass reference. Add $m uu^T$ for the same light rest mass $m=.02$ in cutoff units. The peak-site variant adjusts a single reflected contact to that mass. This repeats the previous calibration. The numerical mass is large enough for stable low-momentum derivatives and small relative to the heavy gap. It is no identification with the electron. Smaller masses .01 and .005 serve as checks.

One entire charged ring couples to a common U(1) field with the **same charge on every inner site**. Use the improved Maxwell action from the Q44 comparison at unit bare speed and also check the nearest-plaquette action. A second copy has identical free dynamics and zero charge, and no other interactions. This neutral reference is a control, not a physical neutrino or a composite neutral atom. The filled negative-energy states contribute to the photon response. No bulk subtraction, retuning of individual speeds or extra particles are included in the main test.

Write the small-momentum dispersion as $E^2=m^2+v^2|\mathbf p|^2+\ldots$. For matter, $v$ is the coefficient that becomes the limiting speed in a relativistic low-energy description. It is neither the group velocity at rest nor a statement about the fastest possible signal. We compare the low-energy coefficients, with the photon momentum taken below pair threshold.

### One common calibration

Let $v_0$ be the uncharged coefficient of the same ring. To first order in $e^2$,

$$
v_\gamma=1+e^2D_\gamma,\qquad v_c=v_0+e^2D_c,\qquad v_n=v_0.
$$

Using the neutral copy to define one unit of speed divides all three by $v_n$. The following entries are derivatives of **speed ratios** with respect to $e^2$ at zero coupling. A zero entry means no relative correction at this order. These numbers are not percentages. At tree level $v_0=1$ for H and Q. For C its small departure from one is retained in [the output](compare.txt).

| Rule | $L$ | Light / neutral | Charged / neutral | Charged / light |
| --- | ---: | ---: | ---: | ---: |
| C | 8 | −.06470 | −.09125 | −.02654 |
| C | 16 | −.12911 | −.09130 | +.03781 |
| C | 24 | −.19345 | −.09127 | +.10218 |
| H | 8 | −.12543 | −.08234 | +.04309 |
| H | 16 | −.24910 | −.08239 | +.16671 |
| H | 24 | −.37271 | −.08240 | +.29032 |
| Q | 8 | −.14148 | −.08234 | +.05914 |
| Q | 16 | −.28093 | −.08238 | +.19855 |
| Q | 24 | −.42034 | −.08238 | +.33796 |

The charged/light column is $D_c-v_0D_\gamma$. C changes sign between the listed sizes. A close match of that pair at one size would still leave the charged/neutral disagreement. All three ratios are unchanged by a common time or length conversion. This test finds no automatic cancellation. The [existing CO choice](../../RECORD_OF_METHOD/MATTER_record.md) to allow sector-dependent speed adjustments is consequential.

For a weak-coupling illustration only, set $e^2=.01$ in the Q row at $L=24$. The leading light/neutral shift is about −.420%, and the charged/neutral shift about −.082%. This illustrates the coefficient sizes, without choosing a physical cutoff charge or predicting a measured discrepancy.

## 2. Photon's electric and magnetic response

Compute the quadratic fermion determinant in a weak transverse field $A_y$ varying in time or along $x$. Both axial lift rules use products of links along one axis at a time. Hence the transverse vertex has no external $x$ momentum and the quadratic contact has no dependence on that momentum or frequency. For each ordinary momentum $p$ diagonalize

$$
A_m+\sum_j B(1-\cos p_j)F,\qquad
H=\boldsymbol\alpha\cdot\sin p+\beta\left[A_m+\sum_j B(1-\cos p_j)F\right].
$$

Here $A_m$ includes both rest calibrations. For an internal transition from band $a$ at $p_-=p-q\hat x/2$ to band $b$ at $p_+=p+q\hat x/2$, define four-vectors in the Clifford basis

$$
h_-=(\sin p_-,\lambda_a),\quad h_+=(\sin p_+,\lambda_b),\quad
d=(0,\cos p_y\,u_a^Tu_b,0,\partial_{p_y}B_y\, u_a^TFu_b).
$$

The $\lambda$ are signed inner eigenvalues, $E_\pm=|h_\pm|$, $\Delta=E_-+E_+$. Tracing the occupied-to-empty matrix element over spin gives

$$
W=|d|^2\left(1+\frac{h_-\cdot h_+}{E_-E_+}\right)
-\frac{2(h_-\cdot d)(h_+\cdot d)}{E_-E_+}.
$$

Sum over all bands and integrate $d^3p/(2\pi)^3$ over the ordinary Brillouin zone. Denote this by brackets. The transverse inverse response per $e^2$ at Euclidean frequency $\Omega$ is

$$
K(\Omega,q)=T-\left\langle\frac{2W(q)\Delta(q)}{\Delta(q)^2+\Omega^2}\right\rangle .
$$

$T$ is the expectation of the second link derivative in the occupied states. A uniform constant vector potential translates momentum. Thus $K(0,0)=0$ in infinite volume. We calculate the contact independently as the occupied trace of $-\alpha_y\sin p_y+\beta F \partial_{p_y}^2B_y$. The electric and magnetic coefficients are

$$
Z_E=\left\langle 2W(0)/\Delta(0)^3\right\rangle,\qquad
Z_B=\lim_{q\to0}\frac{K(0,q)-K(0,0)}{q^2}.
$$

The tree Maxwell action supplies 1 in both channels. The speed squared is $(1+e^2Z_B)/(1+e^2Z_E)$ to this accuracy, giving $D_\gamma=(Z_B-Z_E)/2$. The ratio $Z_B/Z_E$ alone would correspond to an induced-only photon without a bare Maxwell term. That is a different comparison from adding the loop to the common photon used for matter.

**Checks.** We average both transverse directions over the folded octant. The standard 22-node-per-direction grid at $q=.001$ gives the contact cancellation within $2\times10^{-8}$ for all three kernels and tested sizes. Since this residual could matter after division by $q^2$, the difference uses the same zero-momentum bubble, and both grid and step were varied. For Q at $L=8$, $D_\gamma$ goes from −.14148268 to −.14148165 with 28 nodes and half the step. At $L=16$ it changes by about $10^{-6}$ on a 26-node check. At $L=8$ reducing $m$ to .005 gives −.141521, and using the peak-site source at .02 gives −.141523. The ordinary C6 control without a ring recovers the single-Dirac logarithmic slope $1/(6\pi^2)$ within 1.4% between .002 and .001.

A separate small periodic Hamiltonian calculation uses a real sinusoidal transverse potential. Differentiating the total filled energy checks the sign, contact and normalization of the static response at finite momentum. Direct transition matrices check the temporal coefficient. Maximum absolute differences across C, H and Q are below $10^{-8}$ and $10^{-12}$ respectively. This check handles the shifted midpoint grid explicitly. It does not impose the infinite-volume identity on a small periodic box.

## 3. Charged particle and the heavy states

### Matched matter calculation

The [earlier wall study](../wall_comparison/WALL_COMPARISON.md) isolated mass-independent and mass-linear terms near zero mass with an infrared regulator. Here the baseline uses the same **nonzero** rest mass as the photon loop and an ungapped photon. Evaluate the one-loop inverse on the free positive-energy shell $p_0=iE(p)$ at $p=(p_x,0,0)$. For the earlier exchange numerators, the frequency factor becomes

$$
I=\frac{\omega+E_a}{2\omega E_a[(\omega+E_a)^2-E(p)^2]} .
$$

For each internal band include temporal, spatial and scalar contributions, plus both contact terms. If the inverse corrections per $e^2$ are $\Sigma_s+i\gamma_x\Sigma_x+i\gamma_0p_0\Sigma_t$, the first-order change in $E^2$ divided by $2e^2$ is

$$
J(p)=\lambda(p)\Sigma_s+\sin(p_x)\Sigma_x-E(p)^2\Sigma_t .
$$

Hold the measured rest mass fixed by subtracting $(J(0)/m)\lambda(p)|u_p^Tu_0|^2$. Then $D_c$ is the derivative of this corrected $J$ in $p_x^2$ at zero divided by $v_0$. The free value satisfies $v_0^2=1+2m B'(0)u_0^TFu_0$, with the derivative taken in $t=1-\cos p_x$. The neutral copy has no electromagnetic diagrams. Changing the unit of time is not used to fit any individual sector.

The matter integral divides the momentum octant into regions by the largest component and resolves small momenta with a cubic radial map. For Q at $L=8$, increasing the radial grid from 24 to 32 and halving the step changes $D_c$ by $2.6\times10^{-6}$. At $m=.005$ it is −.082365. The nearest-plaquette photon instead gives −.10382 at .02. The external low-momentum Maxwell speed is still one and the fermion determinant in the original link field is unchanged. Neither photon choice removes the mismatch. The separate small-mass gapped control checks consistency with the earlier regulated calculation.

### Where the growing photon term comes from

For a comparison with no walls, use two uniform periodic rings of $2L$ sites, one with $M=+1/2$ and one with $M=-1/2$. Average their responses. This keeps the same number of inner degrees of freedom and the same proportions of bulk material. Each inner momentum $s$ has a squared energy contribution $\sin^2s+[M+B_{\rm inner}(1-\cos s)+b(p)]^2$. Use the same transition formula with $\sin s$ as an additional Clifford component, zero corresponding current component and no mixing between inner momenta. Both reference systems are gapped. This calculation is independent of the inhomogeneous ring diagonalization.

| Rule | Full $D_\gamma$ at $L=24$ | Uniform reference | Difference | Growth per added site, full ring from 16 to 24 | Uniform limit per site |
| --- | ---: | ---: | ---: | ---: | ---: |
| C | −.193451 | −.193016 | −.000434 | −.00402122 | −.00402117 |
| H | −.372711 | −.370820 | −.001890 | −.00772551 | −.00772542 |
| Q | −.420337 | −.418219 | −.002118 | −.00871300 | −.00871289 |

For Q, the homogeneous estimate is 99.50% of the full shift in magnitude. This is a comparison between two systems. The difference includes changed heavy wavefunctions and mixed transitions. It cannot be uniquely assigned to the light particle. The 48- and 96-site uniform calculations agree to the displayed precision. Physically, extending the ring adds charged states to a closed loop, while the external light particle in the self-energy calculation remains normalized to one. In the latter calculation the squared overlaps with a complete internal basis sum to one.

The growth limits the use of this approximation. For the illustrative coupling $e^2=4\pi/137.036$ and one ring, the uniform contribution $e^2 Z_E$ alone would reach order one at approximately $L=161,110,98$ for C, H and Q respectively. These extrapolations use the bulk coefficient per site. They flag where first-order expansion becomes unreliable. They are **not** exclusion thresholds or predictions of a negative speed. Running couplings, matching, multiple charged species and higher orders have not been fixed. The limit of an arbitrarily long ring at fixed bare charge is not justified by the mass calculation alone.

### Could CO simply ignore those states?

A local charge assignment is constrained. For a common gauge transformation at an ordinary place, let the inner amplitudes transform by $e^{i q_s\theta}$. An inner hopping amplitude from $s$ to $t$ acquires the relative phase $e^{i(q_t-q_s)\theta}$. An unchanged nonzero hopping with no charged link field requires $q_s=q_t$. The ring is connected. Under these assumptions charge is constant throughout. Assigning zero charge to interior sites while the walls remain charged would change the theory. Even an exactly light-mode projector at $p=0$ generally fails to commute with the $b(p)F$ term at other momenta.

In numerical domain-wall field theory there are explicit determinant ratios in which Pauli–Villars fields cancel heavy contributions, as in [Brower, Neff and Orginos](https://arxiv.org/html/1206.5214v2). Importing that cancellation into a proposed physical ring needs its own justification. We have **not** subtracted the uniform reference from the predictions. Even if that numerical difference were used for light, the charged/neutral gap would remain. A full change in field content requires redoing both sectors. A vacuum-energy subtraction, by itself, removes a constant and cannot cancel a second derivative with respect to a gauge field.

## 4. Does internal motion gravitate as rest energy?

### What the existing principles require

Read [C2, C4, P6, P7e and P7f](../../TECHNICAL_APPENDIX.md) together. C2 and C4 identify the clock of an at-rest particle with its mass times the lapse. P7f weights the rest term with $N$ and ordinary motion with $N/W$. P7e supplies the continuum relabeling and reciprocal stress-coupling condition. P6 counts the spatial stress trace alongside the energy density. The step in the appendix does not explicitly define a metric for a new internal direction.

Assume a closed, stationary, localized whole in ordinary space with conserved total stress and vanishing surface contribution, including its binding stresses. Then integrating $\partial_i(x^j T^{ik})=T^{jk}$ in the rest frame gives $\int T^{jk}d^3x=0$. Thus the integrated P6 source $\int(\rho+\sum_i T^{ii})d^3x$ is the whole rest energy at leading weak-field order. This is the static stress identity used in the [G4 audit](../g4_stock_response/G4_STOCK_RESPONSE.md). See also [Giulini on Laue's theorem](https://arxiv.org/abs/1808.09320). It leaves room for nonzero local stresses.

**Thus the whole has to weigh once under those assumptions.** Counting a positive internal kinetic contribution a second time as ordinary travel, with no balancing terms, would conflict with that result. The hypotheses include a conserved closed source in ordinary space. Merely drawing a ring does not establish that the physical ring satisfies them.

### Distinguishing the proposed assignments

Independently vary the lapse $N$ and ordinary stretch $W$ in a constant patch. At zero ordinary momentum write the inner block as

$$
H_{\rm rest}/\beta=N A_m+(N/W-N)J .
$$

This notation denotes the matrix multiplying $\beta$. We compare $J=0$ (rest), $J=A-\lambda_0 uu^T$ (ring except the mass contact), and $J=(D_s+B_{\rm inner})F$ (inner derivative and lifting terms only). In every case the flat rest eigenvalue is $m$ with eigenvector $w$. At $N=W=1$,

$$
\partial_N E=m,\qquad -\partial_W E=w^T Jw,\qquad
\left.\frac{dE}{d\phi}\right|_{N=1+\phi,\ W=1-\phi}=m+w^T Jw .
$$

The clock test at fixed $W$ alone cannot distinguish the three. The spatial stress and the reciprocal weak-field response can. These are gravitational couplings per unit rest mass, before multiplying by the inertial dispersion curvature to obtain acceleration. Examples for Q, $L=16$, $m=.02$ follow.

| Weighting | Profile source | Site contact | Largest change of absolute rest energies under 1% stretch, site contact |
| --- | ---: | ---: | ---: |
| Entire internal block as rest | 1 | 1 | 0 |
| Ring as ordinary motion except contact | 1 | 1.000829 | .01374 |
| Inner kinetic and lifting terms as ordinary motion | .952311 | .396088 | .00939 |

The profile source can hide the second prescription's problem because the calibrated ring annihilates the chosen profile. Other rest states still change and the localized contact exposes the difference. Central differences in $N,W,\phi$ check the derivatives for three sizes, three masses, three kernels and both contacts.

There is a stronger conditional result. Suppose the inner direction has no physical response to a constant relabeling of ordinary space and **all** local rest energies must be independent of that relabeling. At fixed lapse write $x=1/W-1$. If the absolute spectrum of $A_m+xJ$ is constant on an interval, so is

$$
\operatorname{tr}(A_m+xJ)^2
=\operatorname{tr} A_m^2+2x\operatorname{tr}(A_m J)+x^2\operatorname{tr}J^2.
$$

For Hermitian $J$ the quadratic coefficient vanishes only at $J=0$. This selects the full rest weighting **within this affine family**. Constancy of one light mass at linear order is weaker. A nonlinear basis change can preserve a spectrum, a real extra spatial direction could have its own geometry, and stress in added binding fields could compensate. A physical strain of the substrate is also distinct from a coordinate rescaling. CO's principles constrain the integrated answer more firmly than they fix the microscopic Hamiltonian. The uniform result does not settle gradients, time dependence or the stress of an interacting ring.

## Decision and next tests

Keep the official grades. C costs the least in photon mismatch per added site here. Q retains its useful suppression of the mass-linear term and has the largest electromagnetic bulk contribution. H is intermediate. None automatically produces one common speed. These findings concern one specified electromagnetic completion. They do not by themselves falsify the ontology or supply a realistic universal speed prediction.

1. Test whether a gauge-consistent coupling to the light modes follows from CO without attaching independent charge to the whole ring. Check charge conservation and the original particle content simultaneously. The elementary diagonal charge shortcut fails the connected-ring test above.
2. Compare a physical charged ring against a genuinely auxiliary representation. Require any cancellation of heavy states to follow from the chosen dynamics, including the contribution to the source of gravity. Recompute both photon and matter responses before claiming a solution.
3. Test the full rest weighting against spatially varying fields and the binding stress of a closed source. The central check is whether the same energy both gravitates and responds to gravity.

## Reproduction

From this directory with Python 3, NumPy and SciPy, leaving the sibling wall_comparison directory in place, run

```sh
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
python photon_runs.py > photons.txt
python matter.py > matter.txt
python checks.py > checks.txt
python gravity.py > gravity.txt
python compare.py > compare.txt
```

[Photon integral](polarization.py) · [Sweep](photon_runs.py) · [Photon output](photons.txt) · [Matter calculation](matter.py) · [Matter output](matter.txt) · [Hamiltonian controls](checks.py) · [Control output](checks.txt) · [Gravity](gravity.py) · [Gravity output](gravity.txt) · [Ratios](compare.py) · [Comparison output](compare.txt)
