# Does a localized state follow a moving boundary?

[Main note](RETAINED_INFORMATION.md) · [Previous static calculation](../inherited_order/BOUNDARIES.md) · [Evolution code](moving.py) · [Numerical results](moving.txt)

**A state can lose its exact zero energy and still stay concentrated near the same two boundaries.** And when the boundaries move, they can leave much of the state behind. The position and energy measurements answer different questions.

Use the earlier ring at zero transverse momenta, with 16 sites. Reverse the pairing sign on eight consecutive sites. Start with an equal mixture of the two extra zero modes of one reduced sector, removing the two ordinary constant solutions. The four sites touching the two edges initially hold **87.44%** of the weight. A uniform distribution would put 25% there.

## Change the angle and hold it fixed

At time zero suddenly replace the 180° reversal by a smaller angle on those eight sites. Evolve the original mixture under the new fixed Hamiltonian. Observe at each integer time from 0 through 512 in model units. Keep the original four observation sites even when the patch vanishes.

| Angle | Smallest energy magnitude after excluding the ordinary pair | Initial weight in that energy group | Minimum weight on four sites | First sample below 50% on those sites |
|---:|---:|---:|---:|---:|
| 180° | 0 | 100% | 87.44% | None |
| 162° | 0.09871 | 98.79% | 83.86% | None |
| 135° | 0.24000 | 91.80% | 70.18% | None |
| 90° | 0.38268 | 0.018% | 27.20% | 7 |
| 0° | 0.38268 | 0.0013% | 10.85% | 4 |

At fixed Hamiltonian the weight in an energy group stays constant. The spatial weight can change as the components accumulate different phases. At 90° the lowest available group has very little overlap with what we prepared. Selecting the lowest energy at each angle would obscure where the original state went. The lowest group has dimension two except at zero angle, where the code includes all four degenerate states. A first crossing is a sample threshold. A finite closed ring allows returns.

## Move the patch by four sites

Take one step by reducing the departing site's angle linearly from 180° to 0° and raising the entering site's angle from 0° to 180°. Repeat four times. Each completed step restores the special half-ring sign arrangement. Halfway through a step, only the two ordinary exact zeros remain. The next energy magnitude there is about 0.38267.

| Time per site | Weight at the four new edge sites | Weight at the four original sites | Weight in the new extra zero modes |
|---:|---:|---:|---:|
| 0.5 | 1.36% | 69.28% | 2.13% |
| 2 | 27.66% | 26.78% | 2.17% |
| 8 | 32.09% | 22.50% | 5.02% |
| 32 | 27.99% | 28.54% | 18.54% |
| 128 | 49.95% | 12.87% | 31.73% |

The columns describe different projections and should not be added. The final extra modes themselves extend beyond the four sites. On the slowest tested path their overlap with the evolving state was 73.41%, 53.21%, 38.75% and 31.73% after successive steps. The slower moves improve the final mode overlap in this sample. The spatial measure varies less regularly. These five speeds cannot establish a limiting law for very slow motion.

## Coordinates and checks

The earlier static simplification rotated the basis separately at every site. Using a different basis at each time without transporting the state would change the evolution. Here $h$ is the unchanged four-component normal operator of the [earlier model](../traveling_cues/gradient.py), $P$ selects its fourth component, and $Q=\mathrm{diag}(e^{i\theta_j})\otimes P$. In fixed coordinates we integrate

$$
i\,\partial_t Y =
\begin{pmatrix}
h & Q^\dagger \\
Q & -h
\end{pmatrix}Y .
$$

The two columns of $Y$ are orthonormal. For a target basis $Z$ the reported subspace weight is $\|Z^\dagger Y\|_F^2/2$. Local weight sums the squared magnitudes at the chosen sites over both columns and all internal components, divided by two. The solver exponentiates the Hermitian matrix at each interval midpoint. Integer translations let it reuse one step's propagators. It translates the state back for measurements at the original sites.

Checks include unitary equivalence with the earlier static matrix at the sampled fixed angles and motion midpoint, agreement with the old initial spatial profile, conservation of norm, exclusion of the ordinary modes and zero residual of the translated target states. Increasing from 256 to 512 intervals per site changed the reported motion weights by at most 0.000171. Reversing the angle sign gave the same weights to eight decimal places.

This is imposed motion in one reduced sector. The model supplies its own time units. It has no field equation producing the drive, no energy budget for it, and no coupling to the three-place or copying experiments. A useful control would be moving a smooth profile at the same speeds and comparing transport where the instantaneous energy groups stay separated.
