# What remains elsewhere when P gets a turn?

[Plain-language overview](RECENT_PROGRESS.md) · [Previous service rules](../shared_rule/METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

These are conditional models. “Learn” means that a physical state or probability available to a specified subsystem depends on the preparation. Reading such a difference may itself require engagement. We do not infer that a particular outcome is a fact before C8, that the measurements occur in nature, or that a C3 record can be reversed.

## 1. Accounting for the other recipients

[answers.py](answers.py) reuses the two fixed operations of the [previous sweep](../shared_rule/test_rule.py). Both suppress the input dependence of a newcomer's win probability at each of 67 pulse settings. The joint operation also fixes that probability at 0.775 for every setting. The restricted operation uses the store and waiting memory and preserves past payment sectors. Its probability can vary with the setting.

Let B denote the effect of the sector with one unit already banked for A. W stacks the pending-row amplitudes and E is the pending effect for A taking a slot. The effect of one newcomer winning is J = B + W†EW. In the square-root implementation the cross term between DP and the symmetric one-newcomer alternative in the pending sector is C = W† √[E(I−E)] W. The earlier tentative P register gives plus probability ½ + tr(Cρ)/√2. If a marker distinguishing the two pending alternatives has real overlap η, the second term is multiplied by η. The code tests five overlaps. Such a marker is a model of distinguishability. It does not force permanent record formation.

### Why a complete assignment changes the answer

Order the four flags as an existing reservation, A newly served, D served, P served. The only allowed configurations in this comparison are

| Case | Configurations |
|---|---|
| D and P served | 0011 |
| A served with one newcomer | 0101, 0110 |
| Prior reservation and one newcomer | 1001, 1010 |

The reservation flag records a constraint on capacity. It is not an additional renewal. The two entries in each pair occur in a coherent equal sum. All five vectors have weight two. This is the bookkeeping of this particular refill, not an asserted universal law of two grants. More generally, any definite number of occupied binary places makes a single occupancy diagonal after the others are discarded. The two values of that occupancy require different counts in the remaining positions, which are orthogonal subspaces. No extra register duplicating P is needed.

The newcomer P therefore has zero off-diagonal entries. Its win probability remains 1 − tr(Jρ)/2. Checking three independent two-state axes verifies that its entire single-answer state is input independent at fixed settings in these two models. This conclusion requires physically distinct other allocations or an equally good indication of the capacity. Formal labels alone do not demonstrate that an actual relationship supplies such states. If capacity is indefinite and unmarked, the fixed-count argument need not apply.

The joint A,P effect (I + X₁)/2 uses X₁ = |01⟩⟨10| + |10⟩⟨01| on those two flags. It respects total occupancy and reads the same cross term C/√2 because D can stay occupied when A and P exchange places. It assigns half probability in sectors with zero or two A,P grants. This restores the earlier plus probability in this coherent completion. Keeping additional, inaccessible copies of the allocation can suppress this joint reading as well. The test requires a joint coupling. P alone cannot carry it out.

| Rule | Largest span of P’s plus probability before assigning A | After full assignment | Joint A,P span |
|---|---:|---:|---:|
| Store and memory | 0.07586294 | 0 | 0.07586294 |
| Joint rule | 0.18736462 | 0 | 0.18736462 |

Spans are eigenvalue ranges over input states, maximized over schedules. Payment records, the reference and A's own subsequent motion can add other correlations. This comparison does not certify privacy against arbitrary access. [Results](answers.txt)

### Two consultations on one unchanged control

[twice.py](twice.py) makes fresh *tentative* assignments before a single settlement. The underlying control is unchanged in its eigenbasis. No payment or new stock arrives between the consultations. On an eigenmode e of E, the conditional chance for P is q = 1 − e/2. In the banked sector it is ½, and in the uncontested sector it is 1. Each consultation is a new conditional rotation into unused proposal registers. Earlier outcomes are retained. This is different from making nonlinear independent guesses using the original unknown pure-state probability.

For k yes answers out of n, let f(q) be the binomial probability of k with parameter q. The input effect is

    f(½)B + f(1)(I − B − W†W) + W† f(I − E/2) W.

This sums to I over k and is positive. All outcome probabilities are linear in the input density matrix, as in [Watrous, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). The calculation checks two decompositions of the same mixed state. Even when the single-answer effect is scalar, W†E²W need not be. With p the common probability of a yes and u the chance of two yeses, the three count probabilities in descending order are u, 2(p−u) and 1−2p+u. The total variation between two such distributions equals twice the difference in u. With equal prior odds the best guess succeeds with probability (1 + total variation)/2.

The program chooses the pulse dates maximizing the two-yes span in each fitted model and the orthogonal input pair achieving its extreme values. Larger counts reuse that same pair. They are examples from a search. The input pair in the repeated test differs from the pair in the interference test.

| Rule | Dates | Single yes | Two yeses | Optimal success with two |
|---|---|---:|---|---:|
| Store and memory | 10, 11 | 0.815855 | 0.687817 to 0.699615 | 0.511799 |
| Joint rule | 10, 12 | 0.775000 | 0.626636 to 0.655651 | 0.529015 |

If the first decision about one versus two newcomers persists, a fresh fair split occurs only when one place is open. The count effect becomes f(½)J + f(1)(I − J), scalar for every n whenever J is scalar. This removes the clue in the distribution of these counts. It does not exclude other information in the full apparatus. [Results](twice.txt)

## 2. Can a unit of possibility hold the needed memory?

[stock.py](stock.py) uses a single eight-bin window from the [earlier relay](../shared_rule/relay.py). Read the free stock at an end in each equal bin. The three stocks 1, 7/3 and 9 give gains 0.5, 0.7 and 0.9 under the earlier proxy F/(1+F). Their visit counts are l, m and h. The exact window clock gain is

    g = 0.7 + (h − l)/40.

The local contribution to the integrated log demand at unit conductance is [m ln(7/3) + h ln 9]/8. The three counts sum to eight. Exact products distinguish the 45 possible (m,h) pairs because powers of 7 and 3 determine the exponents uniquely. There are only 17 clock gains. At g = 0.7 the five possible middle counts are 0, 2, 4, 6 and 8. They produce distinct demands even though the clock agrees. Holding the other end at 7/3 and repeating the window gives first threshold dates 4, 6, 8, 16 and never, starting at zero. Dates refer to windows, before any cargo is sent.

Thus at least five distinguishable extra states are needed if only the final clock gain is available and exact demand is required. For sufficiency, keep one unit in one of five distinguishable locations and advance cyclically on each middle visit. Its position gives m modulo five. The known difference h−l gives the parity of m. Two values in [0,8] with the same parity and residue modulo five must coincide. The other counts then follow. The program checks all 6,561 ordered histories with exact rational products and clock gains. No claim of minimality applies to arbitrary waveforms, approximate operation, or a clock retaining every intermediate state.

The shift is a reversible permutation conditioned on the supply. Resetting it with the original controls or a retained sufficient summary is possible. Blind removal of the only remaining distinction would be a separate operation. A uniform coherent superposition around the ring is unchanged by a shift and carries no position clue. A localized unit can distinguish different shifts perfectly, modulo five. For pure marker states with overlap η the best equal-prior success is (1 + √(1−|η|²))/2. [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) gives the state-discrimination framework. A marker may reduce interference even while it remains reversible. A history with the same final position but distinguishable intermediate records need not recover coherence.

At the tested end, one unit is tied up in the marker. With one travelling feed, one protected unit and one cargo unit the total is four. Two variable ends needing independent markers would require five under these assumptions. A shared 3.5-unit budget therefore fails this particular design. Geometry, support for the five locations, aligned windows, control and reset are additional resources. On equally weighted ordered histories the mean number of forward moves is 8/3. If each were a light pulse of energy 0.01 lasting 0.1 in the flat P6 comparison with δ = ½, the mean travel record would be 0.002667 per window and the maximum 0.008 before support and reset. No identification of the marker or P1 supply with a photon is made. [Results](stock.txt)

## 3. A funded energy comparison

[work.py](work.py) addresses conservation of the quantum generator’s energy during allocation. This is different from paying CO's permanent travel and renewal costs. Fulfilling one accounting identity does not establish the other.

### What fails without a reference

With the earlier matter and three-level work store, the total bare energies minus their common ground are 0, 1, 2, 1, 2, 3 in the inherited basis. We require the same effect for all 67 settings, keep payment sectors separate, let the effect mix every component of equal energy within each sector, and assume degenerate waiting labels. The pending effect must suppress input dependence at fixed settings. No common grant percentage is required.

[sector_maps.py](sector_maps.py) builds those blocks. The calculation uses the [previous separating inequality](../shared_rule/METHODS.md), with independent reconstruction from the original amplitudes. Every admissible centered effect X has eigenvalues between −½ and ½. A weighted sum of its constraints must be bounded by half the sum of the absolute eigenvalues of the corresponding test matrices. The reconstructed requirement is 0.04417207 and the upper bound is 0.04234433. The positive gap excludes this restricted design numerically. This result assumes separate payment sectors and no external energy coherence.

### One finite implementation with an energy reference

Use the earlier store-and-memory effect E = I/2 + X in each payment sector. Prepare an additional register in the equal-amplitude state of N equally spaced energy levels, 0 through N−1, spacing one work gap. Each work level j can interfere with level k in N−|j−k| common energy shells. The overlap factor for the original matrix element is b = 1−|j−k|/N. Choose a compensated matrix I/2 + Y where Yⱼₖ = Xⱼₖ/b, with each label’s work index used in this division. Apply its appropriate principal submatrix in each shell of constant work plus reference energy. The action is identical on both sites.

For N = 3 through 6 the compensated matrix has an eigenvalue outside [0,1]. N = 7 is the first working uniform reference in this compensation method. The peak absolute shift is 0.491603. The initial mean energy is three gaps above ground. Summing the restricted matrices over all occupied shells and dividing by seven recovers the original effect. The code verifies all 67 input spans are below 10⁻⁹. This implements grant statistics. The full post-interaction state, the earlier interference spans and the reference’s reusability do not follow from this check. No general seven-level minimum is claimed. Compare the earlier [energy reference discussion](../commitment_instrument/COMMITMENT_INSTRUMENT.md).

### Retaining a result while restoring a state

As a separate demonstration take one full energy shell and a compensated effect F. An allocation flag is assumed degenerate, with states coding the two alternatives. The block matrix with first row √(I−F), √F and second row √F, −√(I−F) is unitary. It acts wholly inside the shell and can be generated by a constant Hamiltonian proportional to itself. A second degenerate register can copy the flag.

Choose a middle eigenvalue p near ½. Pair its eigenvector with a normalized combination of the extreme eigenvectors whose mean is p. The two columns of the resulting code Q satisfy Q†FQ = pI. On that code the two outcome maps divided by √p and √(1−p) respectively are isometries. Extend their columns to orthonormal bases and rotate them back to Q conditioned on the flag. Both recoveries act in the same total-energy shell. This keeps the answer and restores every superposition of those two columns. Matrix identities and 100 explicit superpositions are checked. The flag can control a later allocation while carrying no clue about which of the two code states was prepared.

For the extreme eigenstates themselves the flag probabilities differ, about 0.196 and 0.866. If those two alternatives are kept distinct and a reliable flag remains accessible, the balanced contrast after aligning everything else is at most √(p₁p₂) + √((1−p₁)(1−p₂)) ≈ 0.740. The bound follows from Cauchy–Schwarz in each flag sector. This special code example does not restore the full walk, settle an actual C3 debit, or supply a cost-free physical controller. [Results](work.txt)

## 4. Travel before an unfunded renewal

[travel.py](travel.py) uses the three observed waits from [the matter comparison](../shared_rule/wait_motion.py) and the [P6 audit](../p6_source_audit/P6_SOURCE_AUDIT.md). At pulse dates 1 and 4, pending fifth requests on beats 10, 11 and 12 wait 1.33636, 0.7 and 0.06364 time units until the refill. Left and right stocks are 0.65 and 0.85. The prior ledger has no intervening dispatch, with the right source already below one. For this test the extra draw is paid entirely on the left. The right remains below dispatch threshold and the direction of the imbalance stays unchanged.

Use model units c = ħ = 1, inherited mass parameter m = 11/7, δ = ½. For a freely travelling matter comparison at speed v, E = m/√(1−v²), S = Ev², and the extra P6 travel rate is β = 2δS. We do not charge the C3 turning part a second time. This is a conditional continuum calculation using the earlier durations. The abstract two-site Wilson modes do not specify this speed or the location of the payer. No conversion from the earlier relative-phase speed settings to v is claimed.

With an assumed protected floor of 0.5, at most 0.15 can be spent. Under the flat comparison the draw is βt until that floor. Under the inherited local clock proxy the alternative draw law is

    dF/dt = −β F/(1+F)
    F₀ − F + ln(F₀/F) = βt.

The code solves by the Lambert W function and compares to an independent numerical integration. Under this second law the greatest affordable speed fractions for those waits are approximately 0.422, 0.558 and 0.973. The flat-law values are 0.263, 0.357 and 0.866. These are thresholds of a chosen budget, not proposed speed limits. For the longest wait at v = 0.4, the locally scaled charge is 0.134592. At 0.5 the spendable 0.15 is exhausted after 0.909027. The model then stops that charge. It supplies no microscopic braking law. Continuing with a lower floor instead would leave 1.43816 just after the refill, insufficient for the second slot in the earlier atomic convention.

A separate near-threshold local clock checks the left side just before refill with initial progress 0.63. It requests when 0.63 + F/(1+F) ≥ 1. At v = 0.4, with local scaling, its progress for the three durations is 0.97011, 0.99590 and 1.02141. Only the shortest gives a request. With zero additional debit it is ready for all three. Weighting by the original 81° pending distribution gives conditional readiness 11.64% versus 100%. That comparison was selected to straddle the threshold. It is a test of timing sensitivity, not a forecast for general clocks.

The branch weights are inherited for a conditional budget check. A physical draw might itself mark a branch, change future amplitudes, or require a different source rule. Treating the three debits as individually readable in unresolved branches would require a separate C10 argument. No simultaneous undisturbed measurement of the charge meter, the pending state and the allocation is assumed. The positive travel record is the literal reading tested here. The alternative issue of reversible holds remains open.

[Travel results](travel.txt)

## Reproduction

Use Python 3, NumPy, SciPy and Matplotlib in a repository checkout with the earlier sibling experiments. Keep assertions enabled. From this directory run

```bash
bash verify.sh
python figure.py
```

[verify.sh](verify.sh) replays five calculations and compares the outputs. [figure.py](figure.py) renders [two_answers.svg](two_answers.svg) from the probability table. No Monte Carlo sampling is used. Floating-point and eigenbasis conventions can change final digits. The assertions check the matrix and conservation identities separately.
