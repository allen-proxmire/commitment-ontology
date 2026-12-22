# Shared returns — methods and limits

These are conditional constructions in [WORKSPACE](../README.md). The [technical appendix](../../TECHNICAL_APPENDIX.md) supplies the distinction between a renewal, a transfer and an engagement. The [philosophy paper, §2](../../CO_PHILOSOPHY_PAPER.md) motivates returning amounts without source labels. None of the queue policies below is fixed by CO.

## 1. Coordination and information

### Reference model

All quantities are dimensionless. Keep the [previous model’s](../anonymous_returns/METHODS.md) gain proxy g(F) = F/(1+F), one-unit funding threshold and half-unit record. Here the competitors all draw directly at the receiving end. There is no advance reservation for a privileged clock. Each already holds its previous unit. Replacing it leaves that holding constant. The free amount drops by one and immediately recovers one half. The other half becomes record. The event is atomic to other participants.

An unblocked clock adds g to its progress on a nominal beat. At or above one it requests payment. While waiting it retains progress without adding more. Payment subtracts one. For simultaneous beats, sample the common stock once, then serve as many ready claims as possible. The default order in [rhythm.py](rhythm.py) is fixed index. Priority matters to identities. It does not affect how many ready requests fit on that beat.

### Two clocks

Start at F = 1 and add ½ after each beat. If someone qualifies, exactly one is paid. Its remaining progress is below ½. The other has at least ½, including any blocked request. Next beat the other alone can qualify. Induct.

If neither qualifies, the next F is 1½. Both then qualify and both are paid. This pair of beats adds ½ + ⅗ − 1 = ⅒ to both starting remainders and restores F = 1. At most five such pairs are possible. For independent uniform starts the probability of missing the first j opportunities at F = 1 is (0.6 − 0.1j)² for j = 1 through 5. Thus the first alternating beat is 1, 3, 5, 7, 9 or 11 with chances 75%, 9%, 7%, 5%, 3%, 1%. A tie needs a service rule. This is a guarantee about alternation given that rule.

### Four clocks and one incoming whole unit per beat

At pre-beat F ≥ 1½ define service capacity k = floor(2F) − 1. It follows by requiring at least one unit immediately before each renewal. If p are paid then k next = k + 2 − p ≥ 2. Every active sample adds at least ⅗.

Once k = p = 2, the next capacity is two. Both unpaid clocks will be ready on the next beat. Each was either blocked or has two gains totaling at least 1.2 across those beats. Thus the pair of counts persists. An extra due visitor taking one slot for one beat still leaves at least two unpaid regulars ready next time. This says nothing about who gets the next slot.

**Five-beat bound for 1½ ≤ initial F < 2.** Start at k = 2. Any underfilled beat at this capacity pays p ≤ 1. All 4 − p unpaid clocks will be ready next beat, exactly enough to fill its capacity. So the next low-capacity beat comes two beats later. If beats 1 and 3 both underfill, at least two clocks went unpaid on both. Neither could have waited unsuccessfully at beat 2, since it would then have been served at beat 3. If blocked at beat 4 it is ready at beat 5. Otherwise either it is already waiting or it has sampled five times and paid at most twice. Its progress before service is at least 5 × ⅗ − 2 = 1. Both therefore qualify by beat 5.

For larger starting stocks, while k stays above two there can be no full-capacity beat, since that would return k to two. After the initial beat there is then no waiting. Let X be total progress before sampling. X − k increases by 4g − 2 ≥ 0.4 per beat, impossible indefinitely because X < 8 and k ≥ 2. On reaching k = 2 the preceding argument applies, including any waiting requests. The proof assumes no skipped claim when funds suffice.

The 20⁴ midpoint check uses exact integer increments on a lattice of 840 subdivisions per unit. At initial F = 1½ the counts first settling on beats 1, 3 and 5 are 131,328, 26,493 and 2,179. Spot checks use rational arithmetic. Over 32 beats, average payments by fixed priority are 19.20, 19.20, 17.32 and 8.27. Stable totals give no fairness guarantee.

### Finite reserve and independent beat offsets

[reserve.py](reserve.py) starts at receiving F = 1½ and reserve R = 40½ by default. A signed progress variable integrates κ ln(R/F) between events, initially zero. At ±1 send a unit from the indicated side if that leaves positive stock, subtract the signed unit and deliver it 0.15 later. Clamp at the boundary if blocked. Flights, both free stocks and half the cumulative payment count sum to the initial total. No external feed. Ties at a check process link events first. Here waiting clocks are served only at integer beat checks, starting at time zero. The reported run length requires exactly one net incoming unit since the last check, F = 1½ and two payments. A measured run need not continue. At κ = 0.25 the 256 starts all have a longest run of 16. At 0.20 the maximum is four.

Changing A alone from 0.125 to 0.875 with the others at 0.125 gives identical pre-check stocks at time 2 and two renewals in each. Progress is 0.727878 versus 0.803326. At time 2.36 a probe starting halfway can renew only in the second case. This probe calculation ends at that intervention.

[stagger.py](stagger.py) instead checks each clock at its own offset (0.03, 0.27, 0.52, 0.88) plus nonnegative integers. The clocks still have equal nominal periods. Service is immediate, including on arrival. Existing requests have priority by time. Shipments are generated internally. This solver covers only positive flow with at most one flight outstanding, checked on every dispatch. It stops at arrival 30 before the reserve empties. At κ = 0.14 the last 26 arrivals all leave half a unit after two payments for each start in {⅛,⅜,⅝,⅞}⁴. At 0.25 only six starts have even two such consecutive arrivals at the end. These settings are a sensitivity sweep.

A sufficient condition explains persistence. After two successive arrivals each paying two and leaving ½, there are no intervening payments. If the next arrival is more than three nominal periods after the first of those two, at least two clocks missed the middle payment and each had at least three opportunities to add at least ⅓ or was already waiting. They fill the two openings. Repeat while the spacing condition holds. The condition holds in the slow reserve segment at κ = 0.14. Even the fastest possible dispatch rate there is 0.14 ln(40.5/0.5) < 2/3, with equal flight delays.

These are local balance experiments. The reserve is a mathematical reservoir with no assumed physical capacity, birth or expansion dynamics. We do not simulate P2 overload, gravitational backreaction or a full P7a network. The half-unit floor in the staggered experiment fits a split end share at event boundaries. Any separately protected constant background would cancel from the ledger. Including it in the free amount inside the logarithm would change the trajectories.

### What the probe can distinguish

P is a one-shot fifth claimant with starting progress 0.7, checking when F = ½. It then has 0.7 + ⅓ > 1. Its only readout here is whether its own turn has occurred.

For the matched first-come case compare (⅛,⅞,⅝,⅛) and (⅜,⅞,⅝,⅛). P joins at time 8. At shipment five the queues are B P A and B C P. The first two get paid. The code checks equality of every aggregate change through 30 arrivals with and without P, using times rounded to ten decimal places, both stocks, arrival flag and number served. This is a numerical equality test. The hidden carries, names and queue histories differ.

[lottery.py](lottery.py) enumerates all equally likely subsets whenever demand exceeds capacity, including earlier contested shipments. It uses exact rational branch weights and the same numerical event times. For each insertion time compare all 1,536 unordered pairs of the 256 starts differing in exactly one component. Match **distributions** of aggregate event histories through the designated arrival. This includes P’s participation. Compare unconditional chances of P being served by that arrival within each matched pair. The four insertion times are separate trials.

| P enters | Arrival tested | Matched pairs | Different chances | Largest gap |
|---:|---:|---:|---:|---:|
| 3.4 | 2 | 430 | 84 | ⅓ |
| 5 | 3 | 352 | 0 | 0 |
| 6.7 | 4 | 352 | 0 | 0 |
| 8 | 5 | 352 | 0 | 0 |

The early example compares (⅞,⅜,⅝,⅞) and (⅞,⅜,⅞,⅞). At 3.494943718, A and P compete in the first case, A, C and P in the second. Two slots for m ≥ 2 equally eligible claimants give P chance 2/m. For equal prior odds the best one-shot guess from this binary outcome succeeds with probability ⅔. The zero gaps on later samples are finite tests. They do not imply universal privacy.

## 2. What has to be carried

P1 gives a net current J. Forward and reverse gross rates b + max(J,0) and b + max(−J,0) have that same difference for any b ≥ 0. Physical transit times and capacities can further constrain b. Neither the difference nor P7a’s stock by itself specifies turnover or irreversible conversion. C7 requires feeding. P6 still accounts for physical draws, including applicable field energy. An additional maintenance term needs its own evidence.

For monotone positive transport integrate J to obtain A, starting with no pending fraction. If N is the integer count sent and we **add** 0 ≤ A − N < 1 then N = floor(A) and progress z = A − N is unique. This is an accounting consequence of tracking the flow with bounded lag. It supplies neither a physical carrier nor a law for reversal, stalling or arbitrarily delayed shipments.

[cost.py](cost.py) compares candidates on an undisturbed gradient R > L > 0, R > 1, until first dispatch. Keep αz unavailable locally at the source and let

    dz/dt = κ ln((R − αz)/L),   z(0) = 0,   0 ≤ α ≤ 1.

Free plus held equals R + L. At z = 1 use the hold and the remaining 1 − α from the source to launch one whole unit. During flight the total is R − 1 + L + 1. The fractional hold is local and no fractional hop occurs. This extra rule applies the logarithm to a reduced free stock. Interpreting this as the controller for whole shipments is an additional modeling choice.

The time is the integral from 0 to 1 of 1/[κ ln((R − αz)/L)]. It is finite exactly when R − L > α. At equality the integrand grows like L/[κα(1 − z)], giving infinite time. Below equality the drift approaches zero at z = (R − L)/α before dispatch. Numerical quadrature is checked against direct integration. The zero-hold alternative leaves the initial gradient unchanged until dispatch. It still needs some means of retaining progress.

If T beats bring T units, M renewals leave M/2 record, and an independent permanent expense consumes εT, then M/2 + εT ≤ T + initial available stock. Hence the asymptotic rate is at most 2(1 − ε). This is a ceiling for fixed income. Reusable stock, temporary holds, pre-existing costs and permanent spending must be kept distinct.

## 3. Recovery without mixing sites

[local.py](local.py) imports the [original walk](../before_engagement/carry.py) and [previous recovery](../anonymous_returns/recovery.py). Use the same real plus input ψ = (1,1)/√2, 15 layers, input energy basis and output site basis. The original isometry has 1,250 distinct labels grouped into 20 payment histories. The contrast is twice the magnitude of the off-diagonal site entry after ignoring the other degrees of freedom. It is a single-input statistic, not a measure of general channel fidelity.

For each label i let Lᵢ and Rᵢ be the three-component store vectors at the two sites. A common left-site pulse W produces contrast 2|tr(WC)| where C = Σ LᵢRᵢ†. For C = UΣV† each diagonal entry of V†WU has magnitude at most one, so the maximum is twice the sum of singular values. W = VU† attains it. This also covers separate uniform pulses at both sites through their relative unitary. It assumes the store can be addressed there. Calibrate once on the baseline and freeze W for other horizons and refill sizes or times. The table in [local.txt](local.txt) includes the reoptimized ceiling in each trial. No pulse reads the actual history.

For any protected grouping h, stack the site vectors within that group into Lₕ and Rₕ. A site-preserving unitary which also respects each group cannot change the two norms. The triangle and Cauchy–Schwarz inequalities give

    contrast ≤ 2 Σₕ ‖Lₕ‖ ‖Rₕ‖
             = 1 − Σₕ (‖Lₕ‖ − ‖Rₕ‖)².

For this known input one can align the two vectors within each group by independent conditional memory rotations, all with the same relative phase. This shows tightness in that generous class. Such rotations may require access to an extended memory. For a fixed input-independent map, take each site's stacked two-column matrix M and compress it into common coordinates by polar decomposition, leaving √(M†M) there. This gives 90.72% for the payment grouping, below the 90.97% bound.

The comparison with 96.58% uses the earlier map which can mix sites. We have not bounded interventions during propagation, operations that erase payment histories, or conditional results from selecting only certain outcomes. The bound assumes deterministic final processing that preserves sites and payment sectors. The single pulse and the larger bound refer to different resource allowances.

## 4. A conditional bridge to engagement

[contact.py](contact.py) samples the probe after shipment five at time 9, or just after shipment two at time 3.5 for the early example. Let p be the probability P has renewed. Couple that predicate to a separate photon with two equal-energy modes, bypass and detector. The trial interaction is identity for waiting and a real two-mode rotation by θ for renewed. A priori the photon is in bypass. This is a proposed conditional routing interaction with no strength derived from CO. It requires a physical control that remains available for the duration of the operation.

In the coherent illustration the two control amplitudes are √(1 − p), √p. Applying the inverse before any detector interaction exactly restores both input registers. The detector mode has probability p sin²θ. A classical mixture of the control values gives the same marginal probability. This illustration does not turn the preceding classical queue simulation into a coherent theory or demonstrate reversibility of a C3 record.

Reuse the [earlier conditional detector](../before_engagement/detector.py) with a broad on-resonance opening, ħ = Γ = 1, |V| = 0.05 and the weak-rate approximation 4|V|²/Γ = 0.01. The model adds N serial, independently exponentially timed electromagnetic hand-ons at that same rate, with no externally supplied steps. Its absorbing completion probability conditional on entering the detector mode is

    H(T) = 1 − exp(−0.01T) Σ from j = 0 through N of (0.01T)^j / j!

where T starts at routing. This is a distribution for completed chains in the comparison device. It does not model all pre-threshold reversals. The bright mode is assumed to be the only route. At T = 5100 and N = 50, H ≈ 0.518623. The completion difference for two preparations is H sin²θ times their difference in p. The candidate broad-channel cutoff excludes |V| ≥ Γ/4 in these units. If a drive supplies every subsequent step, no qualifying chain reaches the threshold here. Changing N from 10 to 100 changes H from near one to near zero. No value of N was inferred from this test.

As a separate control substitute a previously constructed quantum effect for p. For a fixed measurement effect E the probability tr(Eρ) is linear in ρ, so multiplying by the routing and completion factors preserves the equality of the 81°/171° and 82°/172° equal mixtures. This follows the standard measurement formulation in [Watrous, The Theory of Quantum Information, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). The script checks it numerically. The control is independent of the queue. Deriving a valid effect for competitive claims on unresolved alternatives is open.

## Reproduction

Run in this directory in a checkout containing the sibling experiments. Python 3 with NumPy, SciPy and Matplotlib is sufficient. The Python files use assertions, so keep them enabled.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in rhythm reserve stagger lottery cost local contact
do
    python "$name.py" > "/tmp/$name.check"
    diff -u "$name.txt" "/tmp/$name.check"
done
python figure.py
```

[figure.py](figure.py) regenerates [queue.svg](queue.svg) and a temporary preview. Last-place numerical differences and SVG font metrics may vary by installation. The model contains no random sampling. The lottery branches are enumerated. The example pairs were chosen after examining the grid, so the reported grid counts describe that grid only.
