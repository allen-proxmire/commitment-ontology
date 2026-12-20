# Which pair, and whose direction?

20 December 2026. Follows [passage incidence](../passage_incidence/PASSAGE_INCIDENCE.md) at commit `3c1817a4`. Research only. No new CO rule, grade or falsifier.

**Result in plain language.** The order of doing the sums ceases to matter when every contribution keeps its response to the same physical tests. The tests must still be specified. CO's existing matter equation gives a useful example. Its six neighbouring links tell us which ones are opposite and which ones are perpendicular, even after the labels have been hidden. But we can keep all those local readings fixed and change how a direction travels around a square. There is a difference between learning the shape of one neighbourhood and joining the neighbourhoods into a space.

## 1. What could select two components?

The [appendix](../../TECHNICAL_APPENDIX.md) gives P1 scalar stock flow, P5 preservation of a mean direction, P7d a link phase, P8 coherent addition, P9 an uncommitted pattern, C5 phases of unresolved branches, C8 engagement through channels and C10 restrictions on resolution. These supply reasons for keeping alternatives coherent. They give no general count of independent coherent responses. C8 imports couplings and a pointer basis. Two terminal labels alone would not establish two coherent components. C6 already supplies matrices and a spatial graph, so test it separately below.

**Test with fixed physical questions.** Let $F$ be a complex linear map from prepared alternatives to accessible coherent responses, including any agreed reference phases. Identify two inputs when every response agrees. The remaining space is the quotient by the kernel of $F$, of dimension $\mathrm{rank}(F)$. If this rank is two, it supplies a two-component description up to a change of basis. With complete access this count is independent of how the preparations are named. An incomplete set of responses can underestimate it.

For a sum of alternatives use $z=\sum_h F_h a_h$, with $F_h$ the fixed column for alternative $h$. Every parenthesization gives the same vector. In contrast, selecting whichever two partial sums happen to be left changes the map. For scalar P8 alone there is even a short obstruction. If a proposed direction depends only on a pair of partial sums and obeys $f(a+b,c)=f(a,b+c)$ for all amplitudes, set $c=0$. Then $f(a,b)=f(a+b,0)$. If it also ignores a common nonzero complex gain, it is constant on nonzero totals. This proof assumes zero is allowed, or a continuous extension there. It excludes that particular construction, not schemes retaining further response data.

The code uses three alternatives including the previous $(1,i,1)/3$ example and fixes

$$
F=\tfrac12\begin{pmatrix}1&1&1\\1&0&-1\end{pmatrix}.
$$

For four test preparations the squared cross ratio is 4 under both groupings and 30 common basis changes. This is a new preparation set. The old 5 versus 1 discrepancy remains valid for changing partial sums. Adding a detector sensitive to $(1,-2,1)$ uncovers a third independent response. Even reversible norm-preserving maps allow ranks 1 through 4 in the examples, and a unitary of any finite size gives the general construction. Finally,

$$
\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$

have identical individual squared entries but coherent ranks one and two. Both embed into larger unitaries. Separate rates without phase comparisons miss the distinction. These are counterexamples to selection by the stated algebraic conditions alone. They are not full alternative universes obeying every CO rule.

## 2. A pair structure in the actual C6 generator

Use the free [matter step](../../PHYSICS/MATTER.md) in the [existing matrix convention](../three_d_reciprocal/three_d_checks.py). For a signed unit axis $n$ the Fourier coefficient of the Hamiltonian and its input response are

$$
T_n=(-i\alpha_n-r\beta)/2,\qquad
W_n=T_n^\dagger T_n=\frac{1+r^2}{4}I+\frac r2 Q_n,\qquad
Q_n=-i\alpha_n\beta.
$$

Here $\alpha_n=\tau_x\otimes(n\cdot\sigma)$ and $\beta=\tau_z\otimes I$. These are generator coefficients, also obtainable from the first time derivative at zero. A single coefficient is neither a normalized passage nor the entire exponential step. In particular, one must already have access to individual relations or to this derivative. For context on related projector constructions see [Scharnhorst on Euclidean Wilson fermions, section 3](https://arxiv.org/abs/hep-lat/0002022). All formulas here use the stated Hamiltonian directly.

At the CO value $r=1/2$ the singular values are $3/4,3/4,1/4,1/4$. **Two strong and two weak modes survive.** Dropping the weak pair loses information. At $r=0$ the strength distinction disappears. At $r=1$ the coefficient has rank two but $T_n^2=(r^2-1)I/4$ vanishes. At $r=1/2$ this same two-factor product has four equal singular values. The strongest two modes of one factor cannot simply be followed as a preferred pair through the next.

### Recovering angles from response weights

For each link measure the total response $\|T x\|^2$ on four orthonormal inputs and the twelve normalized sums $e_i+e_j$ and $e_i+i e_j$ for $i<j$. These sixteen separate settings reconstruct $W$. Subtract its trace part and normalize to unit length using $\langle D,F\rangle=\mathrm{tr}(DF)/4$ for Hermitian matrices. At positive $r$ this recovers $Q_n$. The Clifford relations give

$$
\langle Q_n,Q_m\rangle=n\cdot m,\qquad
P_n P_m P_n=\tfrac12(1+n\cdot m)P_n,\qquad P_n=(I+Q_n)/2.
$$

Forty tests shuffled the six links, changed the source basis in common, and independently changed each destination basis, phase and gain. The three opposite pairs and all perpendicular relations were recovered to within $10^{-12}$. The procedure infers angles up to an overall orthogonal freedom. It assumes access to a common set of input states, equal or corrected output sensitivity, and separate links. A biased analyzer raised the raw Gram rank from three to four. Independent input frames raised it to six. No measurement of unresolved paths within one trial is assumed.

### Two different kinds of pairs

The strong and weak eigenspaces depend on the link. There is also a **common** decomposition. Choose an ordered orthogonal triple and form $C=-iQ_xQ_yQ_z$. It commutes with every $Q_n$ and has eigenvalues $\pm1$, twice each. The two sectors interchange under orientation reversal. In each sector $P_n$ becomes a one-dimensional projector. If $z_i$ represents its normalized vector, then

$$
K_{ij}=|\det(z_i,z_j)|^2=(1-\langle Q_i,Q_j\rangle)/2.
$$

Both sectors give $K_{12}K_{34}/(K_{13}K_{24})=2$ for $(+x,-x,+y,+z)$. This recovers the **absolute** four-direction invariant from the previous test without choosing a handedness. The complex phase of the cross ratio still depends on that choice. Moreover $C$ anticommutes with $\beta$ and with the $\alpha_j$ in this representation. The generator exchanges sectors and its exponential generally mixes them. These comparison sectors do not establish a conserved two-state carrier, a light ray or two physical photon polarizations.

## 3. Longer journeys and the missing comparison between sites

### Regrouping works, direct angle inference fails

Compute the exact free C6 exponential in Fourier space on periodic cubes, $m=0$, $r=1/2$. For three endpoints at $t=0.4$ the calculation also composes two half steps, summing the matrix products over 8,000 intermediate sites. Randomly splitting them into 2, 5 or 32 groups recovers the same full transfer and response each time. No intermediate projection or dephasing is allowed.

For a displacement $d$, parity of the Fourier integrands gives the block

$$
U_d=c_d I+\alpha\cdot a_d-i b_d\beta
$$

with real coefficients. Its traceless weight is $2(c_d\alpha\cdot a_d+b_d Q_{a_d})$. Each cubic orbit can mix the two triples differently. The raw Gram rank is three for six neighbours and **six** after adding the twelve face diagonals at each tested time. That six counts independent matrix responses. It is not a count of spatial dimensions.

Try a repair using the supplied local $\beta$. For normalized contrasts $D_i$ define

$$
L_{ij}=\langle D_i,D_j\rangle^2+\langle D_i,i\beta D_j\rangle^2
       =(\widehat a_i\cdot\widehat a_j)^2.
$$

The second term removes the mixing angle between the two triples, losing orientation. This works on axes and face diagonals. For more general trips $a_d$ need not point along $d$. For $+x$ versus $(2,1,0)$ the target squared cosine is $4/5$.

| Step time in lattice units | Recovered squared cosine |
| --- | ---: |
| 0.2 | 0.29747 |
| 0.4 | 0.26686 |
| 0.8 | 0.15015 |
| 1.0 | 0.07699 |

Changing the periodic side from 20 to 28 leaves the 0.4 result unchanged to the shown precision. These are normalized comparisons, including weak tails. This rejects this angle estimator for arbitrary endpoints. It places no requirement on C6 to propagate a straight light ray between them.

### Building a journey out of local directions instead

Suppose we have the **full complex link maps** between identified neighbours. These contain information beyond the sixteen local weight readings. Write $T_{ji}=U_{ji}|T_{ji}|$ for the polar decomposition from site $i$ to site $j$. With $0<r<1$ in the flat frame, $U_{ji}=-i\alpha_n$ up to an overall phase. It sends the forward contrast at the source to the backward contrast at the destination by conjugation. Used alone it reverses the longitudinal component while preserving transverse ones. Two steps forward cancel and an out-and-back trip adds to two.

Adopt a geometric convention. The backward edge, compared at the source, must be the negative of the forward one. Make the smallest change in the sense of leaving every transverse component untouched. Pull a vector $V$ from the destination into the source by

$$
D=U_{ji}^\dagger V U_{ji},\qquad
\mathcal P_{i\leftarrow j}(V)=D-2\langle Q_{ij},D\rangle Q_{ij},
$$

where $Q_{ij}$ is the outgoing contrast at $i$. This reflection is fixed by the two requirements. Reversal alone would allow a transverse rotation. In flat C6 the reflection exactly cancels the sign from polar transport, giving ordinary parallel comparison in the common frame. Independent site basis changes cancel at intermediate sites and scalar link phases drop out. Assign unit length per link, start at the end with zero and work backwards, adding $Q_{ij}$ after each pull. This is an auxiliary geometric construction. It does not change the matter propagator.

**Check.** On a supplied 27-site cube with scrambled site IDs, independent random unitary bases and link phases, all 270 shortest paths from one corner to the 26 other sites gave consistent endpoint vectors. Their full Gram matrix reproduced the coordinate dot products. The squared cosine for $(2,1,0)$ returned to 0.8. The grid defined the inputs, paths and scoring. Only the comparison routine was blind to coordinates.

**Failure control.** Rotate one edge's output by a quarter turn about that edge in the internal spin representation and adjust its reverse by adjunction. Both endpoint weights survive because this rotation commutes with the reverse contrast. This is a changed transport law outside the flat fixture, distinct from changing the frame of an entire site. The square based just before traversing the twist still closes because the remaining vector is axial. Starting at the preceding corner gives a displacement error of $\sqrt 2$ link units. Checking a loop from a single corner can miss the defect. The test establishes insufficient local information, without identifying the defect as physical curvature.

## 4. The cascade test

**Dimension.** If we insist on a common two-dimensional complex sector with traceless Hermitian direction matrices, at most three independent directions fit because that real matrix space has dimension three. Saturating it requires independent responses. Why require this sector? Add $\alpha_4=\tau_y\otimes I$ to the spatial matrices as a control. It anticommutes with all three and with $\beta$. The four responses have the same two-plus-two splitting, Gram rank four and only a scalar common commutant. Thus even the splitting and reversible Clifford dynamics allow a different count. The three-dimensional reconstruction uses structure already built into C6.

**Spin.** For perpendicular contrasts, $R(\theta)=\cos(\theta/2)I+\sin(\theta/2)Q_yQ_x$ rotates $Q_x$ into $Q_y$ at a quarter turn. A full turn gives $-I$ and two give $I$. Only a relative sign against a reference path is observable. This is the spinor rotation already implicit in the C6 matrices. The four-axis control also admits such plane rotations. No derivation of physical spin, exchange statistics or a universal two-component particle follows.

**Interference.** A quantitative cross-check uses two orders of two generator factors. With $g=\langle Q_n,Q_m\rangle$, $M=T_nT_m$, $N=T_mT_n$, and $I(M)=\mathrm{tr}(M^\dagger M)/4$ for equal input weights,

$$
M+N=(r^2-g)I/2,\qquad
\frac{I(M+N)}{I(M)+I(N)}=
\frac{2(r^2-g)^2}{(1+r^2)^2-4r^2g}.
$$

The code obtains $r$ from the singular values assuming $0<r<1$, computes $g$ from weights and checks the formula against direct matrix products for all 36 ordered pairs. For perpendicular links the intensity is 0.08 times the incoherent sum at zero relative phase, 1 at a quarter-cycle and 1.92 at half a cycle. This concerns the two ordered terms, as in the leading two-hop expansion for a face diagonal. Other paths enter the full finite-time signal. P8 superposition, the phase setting and the matrix form were supplied. Equal local strengths alone cannot predict an unknown loop phase.

**Disposition.** The same C6 algebra links local angles, two-sector comparison, plane rotations and an interference ratio. Count these as related consistency checks. There is no independent selection of that algebra by possibility and commitment, no derived first place, no clock or null cone and no elimination of the preferred lattice frame. The distinction between a meeting and an engagement in C8 remains intact.

**Recommended next test.** Keep the local directions fixed and try to recover the missing transport from coherent comparisons around overlapping loops. First determine what a controllable scalar phase and an unresolved detector can distinguish from a true internal rotation. Then test whether one calibration predicts an unused loop and gives the same geometry for another carrier. Require a reason from CO for the transverse convention before promoting it.

## Reproduction

From the repository root with Python and NumPy, run

```sh
python WORKSPACE/passage_modes/passage_modes.py
```

[Calculation](passage_modes.py) · [Output](results.txt). Fixed seed. Floating-point errors may vary by platform. All examples are analytic or synthetic.
