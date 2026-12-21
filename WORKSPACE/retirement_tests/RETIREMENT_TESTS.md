# What does CO actually predict about the last relationship?

21 December 2026 · Follow-up to [place persistence](../place_persistence/PLACE_PERSISTENCE.md) at `25cc031`. Research checks only. The ontology, grades, bounds and falsifiers remain unchanged.

## Assessment

**The work has narrowed what a mechanism must explain. It has not established that a universe renews itself.** The most useful result is a specific missing quantity. If P1 sets the average flow, two rules can agree on that flow in every surviving state and disagree completely about whether a relationship will ever disappear.

A second result constrains how to fill that gap. In a closed finite reversible model, a working link cannot evolve by reversible passage alone into a permanently inaccessible sector that admits no return. A model that deletes the link forever has to explain the irreversible step or identify which assumptions about the state space fail.

The [one-page summary](../../ONE_PAGE.md) already distinguishes reproducing known results from testing a new prediction. All the evidence here is mathematical or simulated. We did not compare a new CO prediction with an independent measurement. Keeping the core rules unchanged while testing optional additions also limits what the core's survival tells us.

![Same mean current with different survival probabilities, and the information recovered by probes](comparison.svg)

## 1. Does losing links create opposing flows and a forced commitment?

[Calculation](narrowing.py) · [Output](narrowing.txt) · [Earlier energy example](../place_persistence/PLACE_PERSISTENCE.md)

**Closing routes alone.** Start from equal free amounts of 3.02 at a center and six neighbors. Remove any subset of those links while keeping the amounts fixed. Under P1 every remaining logarithmic ratio is zero. All 64 choices give zero net current. Once the backing requirement ends, the stock is already present. There is no extra deposit. This checks the immediate response, with no additional sink or release pulse. Zero net flow still allows reciprocal motion.

**An existing draw.** Arrange the supplying neighbors in opposite pairs. Hold their free amounts at five, the center's total at five and its free amount at $5N$. With m equal conducting links, a source of nominal draw w, and the static clock reading of the [appendix](../../TECHNICAL_APPENDIX.md), solve the steady balance

$$
m\ln(1/N)=wN.
$$

The left side falls with N and the right side rises. Reducing m at fixed positive w lowers the solution N. Each remaining route works harder while the total draw decreases. With w = 1.5 in reference units the numbers are as follows.

| Routes | Central clock factor | Net flow per route | Total inflow |
|---:|---:|---:|---:|
| 6 | 0.816 | 0.204 | 1.223 |
| 4 | 0.754 | 0.283 | 1.131 |
| 2 | 0.626 | 0.469 | 0.938 |
| 1 | 0.484 | 0.726 | 0.726 |

These are fed steady states. The source and directions are supplied. The one remaining route has no opposing partner in this geometry. A last-link pulse, reflection or change of the central sink requires additional dynamics. No identification of these stock currents with beam energy is made.

**Can P2 tell two timing patterns apart?** Use two ideal opposed light streams with energies a and b in one cell. The least-frame energy in the appendix is $2\sqrt{ab}$. Normalize the test threshold to one.

- Simultaneous streams of 0.75 each give 1.5.
- Alternating streams of 1.5 from one side and zero from the other give zero at each instant.

Both schedules have the same total energy at every sample and the same mean directional energies. Averaging the stress tensor over both samples *before* computing the least energy gives 1.5 in both cases. The operations do not commute. A rule for the physical volume and duration of the capacity test matters.

As a finite-volume check, integrate two opposed rectangular pulses, each with total energy 0.75, through a unit cell at unit speed. Take the least energy of the cell-integrated tensor at each time. The overlap of a pulse of width w with the cell is the length shared by two intervals, divided by w for the fraction of pulse energy. This overlap is symmetric and log-concave on its support. For equal widths the product is maximal halfway between the two passage times.

| Pulse width | Relative delay | Continuous peak | Fraction of 2,000 sampling phases above threshold at least once |
|---:|---:|---:|---:|
| 0.5 | 0 | 1.5 | 83.35% |
| 1 | 0 | 1.5 | 66.65% |
| 1 | 0.5 | 1.125 | 57.55% |
| 1 | 0.75 | 0.9375 | 0% |
| 2 | 0 | 0.75 | 0% |

The detector samples once per unit time in this comparison. The continuous maximum removes the arbitrary sampling phase for this specified cell. Pulse width, timing and cell choice still matter. Nothing here generates light from a closing link or equates a net stock current to the required stress-energy. P2 could force a local commitment in a qualifying field. C7 treats this as a later event, distinct from the first commitments that set the initial net counts.

## 2. Can a final release overcome P1?

[Release checks](release.py) · [Output](release.txt) · [Survival calculation](survival.py) · [Output](survival.txt)

**Scope of the earlier obstruction.** The earlier deterministic last step had 0.98 at A and 4.45 at B, with no holds. It needed an export of 0.965. Unit P1 gives a signed current of −1.513. The proof for the specified one-step deterministic handoff stands. It does not rule out every possible individual event under an average-current interpretation. The same numbers also exceed a one-hop-per-step mean rate in magnitude, so simply switching to a stochastic reading at that step size does not repair the old trace.

**What completion releases.** Let A have 0.5 free backing and one unit engaged. With trial retention 0.01, local completion releases 0.99 and leaves A with 1.49 free before a new engagement. Even sending the released part elsewhere leaves the original 0.5. P3 releases what was held. The relation's free backing is a separate amount.

A different proposal uses C1. Suppose B has two free units and one held, and A has one free unit. At completion B takes A's entire unit for its next engagement and releases its own previous unit less 0.01. The new amounts are A empty, B at 2.99 free plus one held and 0.01 new record. This balances exactly. It requires access to A's backing in the closing event. Ordinary borrowing with the half-link protected could take only 0.5. The arithmetic does not establish the permission to close, how the transfer counts against P1, or the fate of earlier records at A.

### Same flow, different futures

Consider just one link and three free units. The live states have one unit at one end and two at the other. At most one unit can move on an attempt. An endpoint with zero can no longer cover its half. For this experiment only, let that outcome close the link permanently. No place is erased. No other stocks, births or draws enter.

Let p be the chance of a hop from the poorer end to the richer one. If P1 fixes the conditional mean current in units of one per attempt, the three probabilities must be

| Outcome | Probability |
|---|---:|
| Poorer end sends, emptying itself | $p$ |
| Richer end sends, reversing which end is poorer | $p+\ln 2$ |
| No hop | $1-2p-\ln 2$ |

Every $0\le p\le(1-\ln 2)/2$ gives the same inward mean of $\ln 2$ for the poorer end. Each successful nonterminal hop exchanges the two roles. With the same conditional law at every attempt, survival through n attempts is $(1-p)^n$.

| Trial p | Survival through 20 attempts | Mean attempts to loss |
|---:|---:|---:|
| 0 | 100% | Never lost |
| 0.01 | 81.79% | 100 |
| 0.05 | 35.85% | 20 |
| 0.10 | 12.16% | 10 |
| 0.15343 | 3.58% | 6.52 |

The last row uses the unrounded maximum. These probabilities demonstrate nonuniqueness under P1 alone. They are not CO parameter estimates or full histories satisfying all other postulates. Closing the edge is an added rule. If the backing can never be borrowed, the outward hop from a one-unit endpoint is forbidden in this experiment.

For this three-outcome model, let X be the signed hop. The missing information is measurable **inside a specified microscopic model**. The mean square hop is the chance of any hop, $E[X^2]=2p+\ln 2$. It fixes p once the mean is known. A derivation of this statistic would decide the example without fitting a lifetime. A real detector for such hops has not been supplied.

### A separate constraint from reversible passage

[Proof checks](reverse.py) · [Output](reverse.txt)

Suppose a closed system has finitely many complete states and passage is a permutation. A set of states with no exit maps onto itself, leaving no room for entries from outside. For a finite-dimensional unitary step, split the space into live and permanently closed sectors. Write A for the live-to-live block with live dimension d. Both the sum of squared transition amplitudes out of the live sector and the corresponding reverse sum equal $d-\operatorname{tr}(A^\dagger A)$ by column and row normalization. A zero reverse block forces zero forward block. The statement concerns the sums over complete bases, not equality for arbitrary chosen initial states.

Checks cover 34,406 permutation and partition comparisons and 580 unitary block comparisons. The absorbing stochastic example with positive p therefore needs more than finite closed reversible passage alone. A genuinely irreversible commitment, an effective description ignoring other degrees of freedom, or a larger state space needs explicit treatment. The finite assumption is essential. Translation by one on all integers is reversible and carries −1 into the forward-invariant nonnegative half-line. A finite number of places need not imply a finite-dimensional physical state space.

## 3. What would tell us a place was replaced?

[Timed probes](identity.py) · [Output](identity.txt)

Repeat the earlier six-neighbor transfer as a connectivity test. The old and new centers are linked during the transition. One neighbor changes attachment at the end of each step. Send a passive marker between each ordered pair of different neighbors, allowing waiting and at most one edge per step. Count the earliest possible arrival. These are route tests, with no external shortcuts, distances, detector reaction or backreaction.

| Neighbors already switched at launch | Two-step trips | Three-step trips |
|---:|---:|---:|
| 0 | 25 | 5 |
| 1 | 17 | 13 |
| 2 | 13 | 17 |
| 3 | 13 | 17 |
| 4 | 17 | 13 |
| 5 | 25 | 5 |

All 720 orders and both assignments of the two internal names give this table. In total 70 of 180 timed trips take one extra step per order. Before and after the transition all thirty trips take two steps. A blind change of names leaves every timing untouched. A physical rearrangement can be detected during the change.

After seven steps an untouched center and its neighbors would each have 4.79. The transferred center has 4.70, giving an outward log current of −0.01897 toward a neighbor with 4.79. An old center independently prepared with the same 4.70 gives exactly that reading. Thus this probe sees a changed balance. It cannot certify which place has persisted. More generally, if two current states agree on every input used by a relabeling-invariant evolution and readout, their future predictions agree by induction. A distinction would need another physically active input.

## 4. Does permanence require preserving “here”?

[Record comparison](record.py) · [Output](record.txt)

Use the earlier trial charges, 0.005 per incident link per paid step and 0.01 each to open and close, both charged to the retiring place. Retain even the archived amount at that old place. In all 720 transfer orders the six neighbors each add 0.21, the old center 0.16 and the new one 0.14.

| Information kept | Distinct signatures among 720 orders |
|---|---:|
| Total charge | 1 |
| Final charge at every individual place | 1 |
| Counts of slow trips at each launch, destinations discarded | 1 |
| Timings from one named neighbor to the other five at six launches | 720 |

The last line uses thirty time-tagged answers with identifiable destinations. Distinguishing 720 equiprobable alternatives without error by a fixed-length binary code needs at least ten bits. That is an information bound on a proposed history reader. It is not a record cost in quanta. The ideal markers did not pay for measurements or store the answers in CO.

A permanently increasing total is enough to order successive paid events in a closed comparison. It need not say where each happened. Even the final local totals need not specify their order. A monotone counter by itself also does not explain why the reverse operation is physically forbidden. C3 posits retention. The conservation candidate additionally keeps record at places. C10 rules out treating every unresolved renewal as an accessible path label. The earlier [reversal analysis](../reversal_record/REVERSAL_RECORD.md) also distinguishes a positive amount from a readable path distinction.

Changing the location rule is consequential. Removing an old place while keeping its amount as a global number can preserve the arithmetic and still lose the local distribution. Preserving it at a successor requires a carrier and a transfer rule. No solution here deletes a place under the current no-removal candidate.

## Research decision

I would pause numerical universe cycles. The value of this line of work is now a specific question about one relation. Can an independently specified local evolution fix both the mean current and the gross hop activity, while preserving the feed and explaining the event that makes loss irreversible?

A useful pass condition would be one fixed microscopic rule predicting both quantities on a previously unused stock pair, with the treatment of the final feed declared beforehand. It must say where any new record resides and how a detector couples to the predicted difference. A rule that selects a new lifetime parameter for each pair leaves the present ambiguity intact. Until that test is met, the restart examples are conditional possibilities and the physical case for a cyclic universe has not advanced.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From this directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in narrowing release survival reverse identity record; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure calculation](figure.py) · [Comparison](comparison.svg)
