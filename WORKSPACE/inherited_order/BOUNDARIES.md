# Where the mirror states collect

[Main results](INHERITED_ORDER.md) · [Previous gradual turns](../traveling_cues/MIRROR_TURNS.md) · [Calculation](defects.py) · [Tables and site weights](defects.txt)

**Two sharp changes produced a mirror-heavy state near zero energy at a cost of 4.** Spreading that same total cost over the same 32-site ring kept the nearest nonzero group almost entirely in the ordinary sector. We also found a symmetry that forces additional zeros in a special balanced arrangement.

This is a result for the reduced, static singlet Hamiltonian from the [earlier mirror work](../returns/MIRRORS.md). It uses one spin block, transverse momenta zero, unit pairing strength and $b=r=0.5$. The field has fixed length everywhere. The turning price is a modeling choice. We have no calibration of this cost in CO.

![Spatial profile of the low energy group near two boundaries and the effect of varying the angle](boundaries.svg)

## Fixed total, different locations

Keep the links at identity and the field in its real weak plane. Use the previous dimensionless cost $\sum_j[1-\cos(\theta_{j+1}-\theta_j)]$. A turn of 180° costs 2. Reversing a block of eight sites creates two such boundaries. Changing the width moves them apart without changing the price.

For the spread control, turn forward on half the ring and backward on the other half by $\arccos(1-4/N)$ each step. Both configurations close with zero net change in the chosen angles. The total cost is exactly 4 for both. Intermediate controls split each boundary across 2, 4 or 8 links with the same total price. Their plateau angles change in this comparison. We cannot keep all of the angle, cost and width independently fixed this way.

The original matrix includes 32 expected zero eigenvalues, counting particle and hole coordinates. We examine the 33rd smallest energy magnitude, the weight in the paired mirror block $R'$ of the whole group at that magnitude, and how many sites it occupies. For normalized site weights $p_j$, the effective number of sites is $1/\sum_j p_j^2$. It equals $N$ for a fully uniform profile.

| Arrangement on 32 sites | Cost | Energy magnitude 33 | Mirror weight | Effective sites |
|---|---:|---:|---:|---:|
| Spread forward and back | 4 | 0.195090 | Under 0.001% | 32.00 |
| One reversed site | 4 | 0.046914 | 67.4% | 3.03 |
| Two reversed sites | 4 | 0.140626 | 63.4% | 4.63 |
| Eight reversed sites | 4 | 0.003035 | 63.2% | 5.19 |
| Fifteen reversed sites | 4 | 0.000037 | 63.1% | 5.19 |
| Uniform winding at 135° per link, previous reference | 54.6274 | 0.005050 | 91.9% | 32.00 |

The eight-site result remained close to 0.003036 and 5.19 effective sites when the ring grew to 48 and 64 sites. Translating the patch or reversing its angle preserved the measured quantities. On the 32-site ring, reducing the boundary angle to 179° gave 0.00629, still below our test level of 0.01. At 178° it rose to 0.01143. The two sharp boundaries matter, as does their separation. This comparison gives an example at lower total price than the earlier winding. It does not establish a minimum cost or a probability that the pattern will occur.

## A special case with extra zeros

Reverse exactly half of an even ring. The expected 32 zero eigenvalues become 64 in the tested rings. Counting the original ordinary states in a spatial average would dilute the effect. We project out their known subspace before measuring the additional states. On 32 sites about 87.4% of the extra group's weight lies on the four sites bordering the two changes. About 63.1% lies in $R'$.

Here is why the extra zeros occur under these particular conditions.

1. For sign changes only, the pairing is a fixed flavor matrix multiplied by a diagonal sign matrix $S$. Work in one flavor channel. Write $h$ for the four-block normal Hamiltonian on the ring and $Q=S\otimes P$, where $P$ selects $R'$. The particle and hole matrix has diagonal blocks $h,-h$ and off-diagonal blocks $Q,Q$. A change of particle and hole basis makes the off-diagonal block $D=h+iQ$ and its adjoint. Its energies in magnitude are the singular values of $D$, each repeated twice.
2. The constant vector supported in $L$ is in the kernel of $D$. Let $J$ translate by half a ring and apply $\mathrm{diag}(-1,1,-1,1)$ to the four blocks. This real symmetric involution gives $Jh^T J=-h$. The sine derivative changes sign under transpose and the alternating signs reverse the nearest block couplings. Half translation reverses the sign pattern, so $JQ^T J=-Q$.
3. Thus $J D^T J=-D$ and $DJ$ is skew-symmetric under ordinary transpose. A skew-symmetric matrix has even rank, since elementary simultaneous row and column elimination splits off nonzero two-dimensional blocks. The dimension $4N$ is even. A kernel containing the ordinary zero therefore contains at least one more independent zero. The argument gives a lower bound. The tested reduced blocks had exactly two.

This argument needs the half-translation sign reversal. It does not assert that arbitrary disturbances give exact zeros.

## Computation and controls

For general planar angles rotate each site to constant pairing. The weak doublets acquire link phases of opposite signs in their circular basis. The other components are neutral under this rotation. At the reference orientation the unitary pairing maps the eight neutral flavors to the eight doublet components. Rotating the neutral basis to match them leaves the neutral kinetic term unchanged. The calculation then needs a neutral particle block and a charged hole block connected by the projector $P$. The opposite charge gives the same absolute energies by conjugation and the alternating block signs. Interchanging particle and hole also preserves the magnitudes. This accounts for the factor of 16 from the $8N$ matrix back to $128N$.

The code compares the **entire** absolute spectrum with the unreduced position-space calculation on rings of 4, 5, 6 and 8 sites and with the prior winding calculation at 8 additional settings. The symmetry check tests the transpose identity and verifies the singular-value construction on sizes 8 through 64. The numerical zero threshold in the main table is $10^{-9}$.

The earlier small-turn bound limits the largest individual link change. Here the same total cost can include two large changes. These are compatible results. The unresolved physical question is whether the dynamics allow such sharp changes, and for how long.
