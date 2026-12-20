# Can passing possibility tell us where meetings are?

**Workspace investigation.** The test recovers a limited kind of geometry from constructed comparisons. Its strongest result is a dimensionless relation between four intermediate meetings, even when the two ends use different bases. Its strongest objection comes one step earlier. The same CO interference calculation can be grouped in two ways that give different candidate directions. No rule, grade or falsifier changes.

Imagine a sender, a receiver and five different routes, each with one turn. Give each end a list of local interference readings. Hide which arrival belongs to which departure. In one example only one of the 120 assignments fits a single flat geometry. An extra arrival can then be predicted. A symmetric example leaves ten assignments. The data were made with the proposed geometry. This is a test of what information survives, with no observations of the physical world.

## 1. What twistor incidence offers

In the real flat part of the correspondence, one can describe a light ray by what direction it takes and which events it passes through. An event can be specified by a family of rays through it. Only the null projective twistors are being used for real light rays here. See [Penrose, Twistor Algebra](https://doi.org/10.1063/1.1705200) and [Witten, sections 2 and appendix A](https://arxiv.org/pdf/hep-th/0312171). We absorb a conventional sign or factor of i into the second component.

Represent an event by a Hermitian two-by-two matrix $X$, with squared interval $\det(\Delta X)$ in signature $+---$. Let $z=(a,b)^T$ be a nonzero complex pair and $\xi=(-\bar b,\bar a)^T$. A line through $X_0$ has

$$
X=X_0+tzz^\dagger,\qquad X\xi=\mu,\qquad \mu=X_0\xi,\qquad t\in\mathbb R .
$$

Indeed $z^\dagger\xi=0$, and the Hermitian differences killing $\xi$ are precisely real multiples of $zz^\dagger$. Scaling both $\xi$ and $\mu$ by the same nonzero complex number changes nothing. A direction alone leaves $\mu$ undetermined. The determinant, real structure and incidence law above are **test assumptions**. The question is how much of their input CO can provide independently.

## 2. What a passing can supply

The [technical appendix](../../TECHNICAL_APPENDIX.md) gives P1 a scalar ratio and already supplies neighbours. P5 preserves a mean direction, P7a feeds relations, P7d gives a phase on a relation and P8 combines alternatives that meet. None by itself labels a single elementary passing with a distinguished pair of complex amplitudes. Even a U(1) phase needs a reference for a comparison.

### Why packet speed does not settle this

The [previous test](../gravity_displacement/GRAVITY_DISPLACEMENT.md) used a massless C6 packet. The [matter paper](../../PHYSICS/MATTER.md) gives a Maxwell cost for P7d. As an explicit control choose continuous time, unit spacing and limiting speed, and the nearest-square Maxwell cost. For a transverse field depending on one axis its equation is $\ddot A_j=A_{j+1}-2A_j+A_{j-1}$. This is an extra discretization choice for the comparison.

$$
\omega_{\rm EM}=2|\sin(k/2)|,\qquad
E_{\rm C6}=\sqrt{\sin^2 k+r^2(1-\cos k)^2}.
$$

Both positive slopes approach one from the right at zero. At $k=\pi/4$ with $r=1/2$ they are 0.923880 and 0.764114. These are packet speeds. To test strict support, start with a localized transverse displacement and zero velocity. At distance $n>0$ the first term of the response is $t^{2n}/(2n)!$ from the unique shortest path. For the massless C6 exponential the corresponding matrix coefficient is $(-it)^n M^n/n!$, where $M=\alpha/(2i)-r\beta/2$ for one shift. Anticommutation gives $M^2=(r^2-1)I/4$, so this term also survives for every $n$ at the tested $r$. The code uses a two-dimensional representation of this axis algebra.

Thus neither continuous flow in this comparison has a strict finite support cone. Arbitrarily small tails differ from a detectable signal. This argument concerns those propagators, not every possible elementary hop rule or a measured superluminal effect. A limiting wave speed alone cannot identify the rays needed in section 1.

### A cone from interference, before any spatial coordinates

Suppose each passage has a stable, coherently comparable pair $z$. Allow repeated preparations with either route blocked and two controlled relative phases. In common intensity units the four readings and combinations are

$$
A=|a|^2,\quad B=|b|^2,\quad C=|a+b|^2,\quad F=|a+ib|^2,
$$

$$
T=A+B,\quad U=C-T,\quad V=T-F,\quad W=A-B.
$$

They determine $\rho=zz^\dagger=(TI+U\sigma_x+V\sigma_y+W\sigma_z)/2$ and hence

$$
4\det\rho=T^2-U^2-V^2-W^2=0 .
$$

This is standard [Stokes geometry](https://arxiv.org/abs/physics/9707016) applied to [two-way interference](https://arxiv.org/abs/quant-ph/0003044). A pure pair gives a null direction in the space of comparisons. Two independent pairs give $\det(\rho_i+\rho_j)=|a_i b_j-b_i a_j|^2>0$. No lengths, clock or grid enter the identity. Identifying this space with physical spacetime is a further hypothesis.

Several checks limit that identification.

- The pairs $(1,\pm i)/\sqrt2$ have identical $A,B,C$ and opposite phase information. Only the fourth reading distinguishes them here. Their equal incoherent mixture gives $I/2$ and $4\det\rho=1$. Intensities can be rescaled together for probability readings. These are separate experimental settings, with no observation of which unresolved path was taken.
- **Regrouping counterexample.** Start with the three amplitudes $(1,i,1)/3$. Adding the first two or the last two gives pairs $(1+i,1)/3$ and $(1,1+i)/3$. Both have $T=1/3$ and final weight $5/9$. Their determinant as two columns is $(-1+2i)/9$, so they give different directions in the same basis. P8 permits both groupings. A physical choice of two modes, or a consistent rule relating their bases across all routes, would have to do additional work.
- Three coherent components instead give a three-by-three Hermitian description with nine real entries before purity and a cubic determinant. Binary addition alone does not select the four-component description.
- $T$ measures weight. Acting on $I/2$ by $G\rho G^\dagger$ with $G=\mathrm{diag}(2,1/2)$ preserves the determinant and sends trace 1 to 2.125. A conserved possibility total cannot simply be identified with the time component under these transformations. No clock, boost law or removal of the rest frame follows.

## 3. Recovering relay events without a grid

Assume two known sets of comparisons, one at emission and one at reception, with one turn per route in a single flat region. Each set has a common local basis and an agreed convention for the sign of phase. The two directions for route $i$ are $z_i,w_i$ up to separate nonzero complex gains. The batches, their time order, the route count, coherence, and the one-turn structure are given. The matching algorithm receives no positions, elapsed times or relay identities.

### The constraint shared by all routes

Choose the sender as origin and write the receiver as $D$, positive definite. In a shared frame each relay $X_i$ must satisfy

$$
X_i=a_i z_i z_i^\dagger,\qquad D-X_i=b_i w_i w_i^\dagger,\qquad a_i,b_i>0 .
$$

Applying the equations to $\xi_i=z_i^\perp$ gives $w_i\propto D\xi_i$. Conversely,

$$
X_i=\frac{z_i z_i^\dagger}{z_i^\dagger D^{-1} z_i}
$$

works because conjugating $D-X_i$ by $D^{-1/2}$ gives the identity minus a rank-one orthogonal projector. The remainder is positive of rank one and has the required direction. This gives an explicit reconstruction once $D$ is known.

Even if the frames differ by an unknown invertible complex matrix, all pairs must satisfy $w_i\propto L\bar z_i$ for **one common** invertible $L$. Write $[ij]=\det(z_i,z_j)$ and form the cross ratio for distinct directions

$$
\chi_z(1,2,3,j)=\frac{[12][3j]}{[13][2j]},\qquad \chi_w=\overline{\chi_z}.
$$

Every basis determinant and every individual gain cancels. Three ordered distinct directions determine a unique projective map to three others after conjugation. The cross ratio with those three is a one-to-one coordinate for every additional direction, so the condition is sufficient for the projective fit too. It allows independent bases at the two ends. It does not allow a different arbitrary basis for every route. Reversing the phase convention at just one end changes the conjugation test.

### What was hidden and what was recovered

Generate departures $(1,0),(1,1),(1,i),(1,2+3i),(1,-2+i)$ and arrivals proportional to $D_0\xi_i$, where

$$
D_0=\begin{pmatrix}3&1-i\\1+i&2\end{pmatrix}.
$$

Shuffle the arrivals, rescale both lists and supply the four intensities per direction. The code enumerates all assignments. It also checks the unscaled small Gaussian-integer cases by cross multiplication without division. The residual is the maximum absolute determinant of normalized homogeneous cross-ratio pairs after conjugating one side.

| Input | Compatible assignments |
| --- | ---: |
| First three routes | 6 of 6 |
| First four | 4 of 24 |
| Five | 1 of 120 |
| Five in a regular pentagon control | 10 of 120 |
| Five with one arrival component multiplied by i | 0 of 120 |

The five-route residual was below $10^{-14}$, with runner-up 0.310316. The phase change preserved both blocked intensities and local purity, yet the best residual rose to 0.350476. These are fixture results. There is no universal threshold of five and no noise tolerance inferred here.

With a calibrated shared basis, solve $\det(w_i,D\xi_i)=0$ as linear equations in the four real Hermitian coefficients of $D$. Check for a one-dimensional kernel and positivity after sign choice. Set $\mathrm{tr}\,D=1$ as a unit convention. The first three matched pairs recover $D_0/5$ with determinant 0.16. The five relay events give ten forward null legs. A common basis change acts by congruence up to normalization. Rotating only the receiving basis by $\mathrm{diag}(i,-i)$ preserves the cross ratios but leaves no nonzero Hermitian solution in the assumed fixed frame.

Routes four and five participated in matching. For a separate check, withhold a sixth departure $(2,3-i)$ and its arrival entirely until the fit is fixed. Its predicted direction agrees to within $10^{-14}$. Fifty fresh synthetic examples with supplied pairings and three withheld arrivals each give 150 further predictions to that precision. These are checks of the inverse calculation against its own generating law.

### The geometric information that survives a frame ambiguity

If the receiver basis is free, replace $D$ by $D'=I/2$ and apply $D(D')^{-1}$ to the predicted arrivals. The observed directions are unchanged. Define $s_{ij}=-\det(X_i-X_j)$, the squared spacelike separation between relays in the assumed model. The two reconstructions give different $s_{12}/s_{14}$, about 0.794872 and 0.538462.

But $s_{ij}=a_i a_j |[ij]|^2$ by the two-column determinant identity. Consequently

$$
\frac{s_{12}s_{34}}{s_{13}s_{24}}=|\chi_z(1,2,3,4)|^2=0.8
$$

in both reconstructions. This is a limited geometric prediction made from local comparisons once the incidence hypothesis is granted. Matching and this prediction use the same algebra and count as dependent consequences. The example supplies neither an absolute distance nor a physical calibration of time.

**Does regrouping merely change the basis?** Keep the first three reference pairs $(1,0),(1,1),(1,i)$ fixed. Use the same three alternatives $(1,i,1)/3$ from section 2 for the fourth route. With the first grouping the squared cross ratio is 5, with the second it is 1. In fact the formula for fourth pair $(a,b)$ reduces to $|b-ia|^2/|b-a|^2$. No common change of projective basis can absorb the discrepancy. The two descriptions agree on the ordinary final P8 weight. They would differ if a physical apparatus singled out one grouping for the extra phase readings. This rules out using an arbitrary intermediate sum as a physical direction. It leaves open a distinguished pair supplied by the dynamics.

### Can the meetings themselves be recovered?

In a separate round trip construct the ten full affine lines from the fitted example, shuffle them, translate them together and rescale their tags independently. For independent $\xi_1,\xi_2$ the unique candidate is

$$
X=(\mu_1\ \mu_2)(\xi_1\ \xi_2)^{-1}.
$$

Accept only Hermitian solutions. Parallel disjoint lines and duplicate lines give no unique finite meeting. Here the lines are extended in both directions. The forward segments were checked separately above.

Give the grouping routine only the binary list of intersecting pairs. In real flat Lorentzian spacetime a family of distinct straight null lines that all meet pairwise at finite points must be concurrent. Otherwise three lines make a triangle of null differences. Two edges from a vertex would be null and mutually orthogonal since their difference is also null. Real null vectors with this property are proportional, contradicting distinct lines. Therefore the maximal groups of mutually meeting lines of size at least two recover represented events, given complete incidence.

- Twenty-five pairwise intersections recover seven events, the sender, receiver and five turns. The grouping uses no event labels.
- Remove one pair at a five-line meeting and the same grouping reports eight candidates. Completeness matters.
- Independently translate all ten lines while keeping their directions. The sampled control gives zero finite intersections. A lone line also has no distinguished event along it.

This last test uses full line information reconstructed under the model. It does not generate incidence from directions alone or justify the same inference for curved paths, periodic identifications or incomplete records.

## What this buys CO

The candidate gives an assignment test, a surviving four-relay ratio and a way to group exact meetings. All depend on the same extra structure. **A geometric meeting alone cannot establish a commitment.** P5 requires an account of redirection, C8 still requires engagement, and C10 constrains which alternatives remain unresolved. A crossing need not leave a record. Relating successive events to one persisting place is a separate problem.

C7 assigns the first places to the first commitments. P8 already refers to alternatives meeting at a place. Using P8 to derive the first place would assume what we seek. The narrower opportunity is to explain relations among later meetings. The current comparison needs no coordinate grid for the matching, yet imports flat incidence, physically meaningful two-component comparisons and a way to align them across passages. It leaves the background-frame problem open.

**Recommended next test.** Try to identify two comparable modes from CO's reversible passing and engagement rules before choosing any spatial embedding. Require a physical reason to select the modes or show that the proposed comparison is invariant under all unphysical regroupings. If neither is possible, stop this identification. If the test passes, use overlapping sets of routes generated independently of the incidence law and predict withheld comparisons using one consistent basis per meeting.

## Reproduction

From the repository root with Python and NumPy installed, run

```sh
python WORKSPACE/passage_incidence/passage_incidence.py
```

[Code](passage_incidence.py) · [Recorded output](results.txt). The seed is fixed. Last digits of floating-point errors may differ across linear algebra libraries.
