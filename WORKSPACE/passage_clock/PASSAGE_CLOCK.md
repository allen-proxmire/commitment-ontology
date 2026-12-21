# What can passage measure, and what has to move?

21 December 2026 · [Previous investigation](../commitment_source/COMMITMENT_SOURCE.md) · [Design note](DESIGN.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

These are mathematical comparisons. No experimental data or changes to the ontology, grades or falsifiers.

**The main result.** We can count passing events and recover the logarithmic flow in the average without scheduling proposals on an outside clock. The passing events must keep coming even when no net exchange occurs. The calculation has no mechanism for starting that motion on the last isolated link.

**The main obstacle.** A local engagement can send news of an outcome. If the outcome is also meant to change where gravitating energy actually resides, the energy needs its own local account. A model that transports it passes the conservation checks at the cost of additional moving bodies and radiation. A delayed reassignment of the same energy fails.

![Two different return probabilities for the same process, and the causal paths of messages and energy](tests.svg)

## 1. Can the flow be timed by passage?

[Timing code](cadence.py) · [Results](cadence.txt) · [Supply controls](supply.py) · [Results](supply.txt)

### What is being counted?

Keep one free unit protected at each end. In this comparison a neutral passage gives one opportunity for a local decision, including a decision that moves nothing extra. An accepted transfer moves one additional unit and resets the trial. The receiving supplies are held fixed within a trial. No elapsed seconds or background proposal rate enter the sequence. We assume a common decision at the link, with simultaneous contenders serialized. This is a model for a ratio of counts. CO treats a chain's commitments as its time. It does not give each place a clock. See [the no-tick audit](../no_tick/no_tick.md).

Keep the old targets fixed. Equal ratios 4–2 and 2–1 should have equal net flow. The richer side should send first at 4–2 with probability 2/3. The earlier sender model spends 44.2114% of its time at 2–2 and 30.6038% at 3–3.

### Why the original retry costs matter

At an end with $n$ units, $n-1$ proposals are possible. Rank them from 1 through $n-1$. At rank $j$ the [previous retry](../commitment_source/competition.py) picks uniformly among the proposer, $j-1$ rivals and one protected participant, repeating when it encounters the protected participant. If the proposer wins on draw $k$, it passes a final lottery with chance $1/k$. One trial at that rank succeeds with probability $\ln(1+1/j)$. It takes an average of $1+1/j$ passages.

If we choose uniformly among all active ranks on both sides, the cost depends on the split. A second version picks from five fixed slots on each side, with an empty slot consuming one passage. Both distort the flow ratio. Five is a trial capacity covering all states of the six-unit test. It has no identification with P2.

### A working alternative

Keep those same ten slots. On the first neutral passage choose an end and a slot uniformly. At that passage and every subsequent one in this trial do the following.

1. At an occupied rank $j$, choose uniformly among its $j+1$ participants. The proposal remains eligible only if the proposer or the protected participant is chosen. Once eligibility is lost it stays lost for this trial.
2. Independently end the trial with probability one half. Keep this stopping rule even for empty slots and failed proposals.
3. On ending at passage $k$, an eligible proposal transfers a unit with probability $1/k$. Count this decision as part of that passage.

The probability of ending on $k$ is $2^{-k}$. The probability of transferring on that passage, for the chosen rank and measured from the start, is

$$
2^{-k}\left(\frac{2}{j+1}\right)^k\frac1k
=\frac{1}{k(j+1)^k}.
$$

This is exactly the old success probability at every rank and duration. The mean duration is now two passages for every slot. Summing over $k$ and over occupied ranks gives $\ln n$. With $S=5$ slots per end, the long-run directional rate while at a split is $\ln n/(4S)$ per neutral passage. Thus the difference has the P1 form with a common factor $1/20$. This is a time average over visits to the split. The probability at the next passage can depend on how long the current trial has run.

| What advances the count | Net flow 4–2 divided by 2–1 | First transfer from richer end at 4–2 | Balance with 4 units | Balance with 6 units |
|---|---:|---:|---:|---:|
| Original retry, active ranks only | 0.293 | 66.67% | 47.53% | 31.84% |
| Original retry, fixed slots | 0.857 | 66.67% | 45.26% | 31.26% |
| Same stopping probability for every slot | 1.000 | 66.67% | 44.21% | 30.60% |
| Same, count a successful move once more | 0.937 | 66.67% | 44.55% | 30.85% |

For verification, let $H(n)=\sum_{j=1}^{n-1}1/j$. In each row the outgoing rate from A is $\ln a/D$ and similarly for B. The four denominators are $a+b-2+H(a)+H(b)$, $2S+H(a)+H(b)$, $4S$, and $4S+\ln(ab)$. Multiplying the earlier stationary weights by $D$ and normalizing accounts for the different waiting costs. The code checks stationarity and runs four independent comparisons of 500,000 proposals each. The new rule reproduces the previous targets by design. The comparison with changed counting rules tests which part of the proposal matters.

### What powers the count?

- **Accepted moves alone.** Give the process one initial pulse and let only a successful transfer trigger a new one. In this construction each pulse produces at most one successor, with probability at most one half. The chance of still going after twenty generations is below one in a million. At 1–1 no transfer can trigger anything. This excludes that particular self-starting mechanism.
- **Separate neutral circulation.** A previously moving four-link circuit can provide a sequence of alternating crossings with zero net transfer. The code checks two cycles. This adds four moving units and a route. A physical coupling from passing to the decision is assumed. It does not explain an isolated two-place universe.
- **Counting versus duration.** If each neutral crossing lasts twice as long at 4–2 as at 2–1, their flow ratio per elapsed time becomes one half. If a passage lasts $1+[(a-b)/(a+b)]^2$ comparison units, the ratio stays one but the four-unit balance fraction per elapsed time drops to 38.80%. The count cannot establish its own conversion to duration.
- **If every passage costs a commitment.** Charging 0.01 permanently per counted passage from six units permits at most 400 before touching the two protected units. This optimistic bound ignores every other cost. The table instead treats the neutral events as reversible and uses an ideal external observer to tally them.

The construction still requires a continuing stream, fixed capacity, a particular competition and a potentially unbounded retry count. The fair stop and the final lottery were supplied. It is progress toward an event-based expression of P1. It leaves the physical origin of the stream and the timing of a commitment unresolved.

## 2. Can a source follow engagement while conserving locally?

[Transport code](transport.py) · [Results](transport.txt) · [Existing source reading](../../PHYSICS/SPACE_AND_GRAVITY.md) · [Earlier conservation analysis](../relational_flow/RELATIONAL_FLOW.md)

### A delayed label fails the same test

Place equal tentative source energies of one at $x=-1$ and $x=+1$. Suppose an engagement at the center selects right. Updating to zero and two when the message arrives changes the local energies by minus one and plus one. The sum is unchanged, but neither boundary saw a transfer. Waiting longer leaves both residuals unchanged.

In an isolated system at rest, a locally conserved symmetric stress tensor also fixes the energy-weighted position sum $D=\sum E_i x_i$. This relabeling changes it by two. More generally, placing a genuine extra amount $d$ on the selected side $r=\pm1$ and removing it from the other changes the pair's $D$ by $2rd$. Some other part of the system must carry the opposite change. A message that leaves the rest of the system unchanged cannot do this.

### A conserving control, including both outcomes

The following is a **physical transfer between two initially loaded devices**. It begins with a realized local outcome. It is a test of what a mechanism would have to accomplish. The two loads are real shares, so this construction does not explain the resolution of a single quantum superposition.

Use units with $c=1$. Each device at $x=\pm1$ has base energy 10. Share a further two units between them. Include two helpers of energy 12 at $x=\pm3$ and a central device of energy five. Take $r$ as the selected side. Let $d$ be the extra share at the opposite site and $e=d/2$.

| Time | Local event |
|---|---|
| 0 | The central device sends two equal messages in opposite directions. Each carries energy 0.05 and the same outcome. |
| 1 | Both sites learn the outcome. The messages continue outward. The energy shares have not changed. |
| 3 | The donor releases two opposite pulses of energy $e$ each. The helper on the selected side has just received the message and emits a pulse of energy $e$ toward the receiver, recoiling outward. |
| 5 | The receiver absorbs two opposite pulses and gains $d$ at rest. The other helper absorbs the outward donor pulse and recoils. |

The donor loses $d$ without recoil. The emitting helper ends with energy and momentum $(12-e,re)$, the absorber with $(12+e,-re)$. Their combined energy-weighted position changes by $-2rd$ by time five. The messages continue to count in the totals. We assume ideal local transmission of the bit with no additional cost, a preset delay at the donor, and energy stores capable of these transitions.

The code uses exact fractions to check every interaction, both outcomes and initial right shares of 1/4, 1/2 and 3/4. All eight vertices in each history conserve energy and momentum. Total energy remains 51, total momentum zero and the total energy-weighted position stays at its initial value. Between events the particles move with $v=p/E$, so the balances hold along each trajectory as well as at the sampled times.

The P6 comparison adds a useful distinction. At leading order the turning and travel terms of a free body are $(E^2-p^2)/E$ and $p^2/E$. The scalar draw divided by its common factor is $E+p^2/E$. In the symmetric case the summed value rises from 51 to 52.62174 in transit even though the conserved energy stays at 51. This scalar is a diagnostic. A stock reservoir paying those draws was not added to the apparatus. A complete CO calculation would have to account for it without counting the same energy twice.

### What would a distant probe see?

We also computed the retarded linearized gravitational field of the control, using the [weak-field retarded solution, equations 5–11](https://arxiv.org/pdf/gr-qc/9902030#page=6) as an imported comparison. The code includes the moving helpers, the hub and every radiation segment. For each straight segment whose retarded point lies on it, let $X$ be the observer's longitudinal offset from the trajectory extrapolated to observation time and $y$ its transverse distance. Put $B=\sqrt{X^2+(1-v^2)y^2}$. With the observer off axis, the contributions are

$$
h_{00}/(2G)=E(1+v^2)/B,\qquad h_{yy}/(2G)=E(1-v^2)/B.
$$

These follow by integrating the retarded kernel for $T^{\mu\nu}=p^\mu p^\nu\,\delta^3(\mathbf{x}-\mathbf{x}_i(t))/E$ on each segment. Endpoints select when that contribution enters and leaves. Away from sharp fronts, $R_{0y0y}=-(\partial_y^2 h_{00}+\partial_t^2 h_{yy})/2$. The code checks the derivatives independently with centered differences. We exclude the idealized singular impulses on the fronts. No gravitational backreaction is modeled.

For the symmetric initial split at the off-axis point $(1,1,0)$ the two outcomes give the same tidal response before time four. The first distinct smooth response arrives just after four, one light-travel unit after the nearby release in one outcome. At time 4.2 the right-minus-left difference in $R_{0y0y}/G$ is −2. The centered transverse probe remains equal by reflection. A wavefront from the original hub event can reach the off-axis point at $\sqrt2$ in both histories. The two messages have the same energy and direction pattern, so that earlier wavefront cannot tell the outcomes apart gravitationally in the control.

**Record check.** Use a local two-output readout to select which program runs. Equal mixtures of left/right and of plus/minus states give the same half-and-half program probabilities, both directly and after a balanced recombination. A global sign reversal changes nothing. Relative signs can select different outputs after recombination. This test uses only the available local outcome. No hidden preparation label is given to the source.

**Boundary of the result.** This is one example where a record controls an actual rearrangement, with a causal field and local conservation. The physical devices, their stores, the outcome and their controls were supplied. Nothing in the calculation explains how an unresolved mass acquires a single location through C8, or how CO alone supplies the compensating current. Transporting news and transporting the source remain different operations.

## 3. Can limited supply organize a route?

[Transition rules and enumeration](routing.py) · [Output](routing.txt)

Take two triangles meeting at a junction. Label the links 0 through 5 in order along the combined circuit. Three travelers go each way. There are 20 starting directions with exactly one traveler on every link, and 3,136 possible distributions if queues and empty links are allowed. The target is the alternating pair of arrangements that covers every link and reverses its direction of passage each step, with zero net flow over two steps.

Outside the junction travelers advance on a common step. At the junction we try the following. If each incident link is singly occupied and one traveler arrives from each direction on different triangles, let them cross into the other triangle. At other times choose locally among the permitted alternatives. We supply this recognition rule in the last three rows. It favors the desired pattern. A wait keeps the traveler on its incoming link, a generous coverage convention if continuous motion is required.

| Junction rule | Chance of reaching and retaining the alternating pattern by step 100 | Eventual chance |
|---|---:|---:|
| Always take the joined circuit | 10.0% | 10% |
| Same, limit each incoming lane to one admission per step | 10.0% | 10% |
| Recognize good local arrivals, otherwise choose either route | 39.5% | 40% |
| Recognize good arrivals, otherwise wait or cross | 17.8% | 100% |
| Recognize good arrivals, otherwise wait or choose either route | 24.4% | 100% |

Initial weights are uniform over the 20 full starts. Transition probabilities were enumerated and the closed classes of the finite chain checked. A control choosing blindly among waiting and the two routes has no stable alternating pattern. At step 100 it is in one of the two arrangements only about 0.14% of the time. Separate triangles cannot maintain the target either.

The last row takes an average of 553 steps to settle, accumulating about 1,114 empty link intervals en route. With free recovery, waiting can correct the relative arrival times. With a strict rule that no link may ever be uncovered, graph reachability leaves only the two already synchronized starts in every tested rule capable of entering and staying in the target. This includes every possible choice of the allowed random moves, not just the typical trajectories.

Under independent exponential link durations after the route is fixed, six independent travelers on the joined circuit cover all links at a random equilibrium instant with probability $6!/6^6$, about 1.54%. The trial can organize relative timing on an existing step. It cannot generate that step, and competition alone did not select a working arrangement. The duration a relation can survive a gap now matters.

## 4. Can different observers infer different laws from the same process?

[Observation protocols](observation.py) · [Results](observation.txt)

Use the same fair stopping process throughout. Log the supplies at every neutral passage, at every finished proposal, or only after an accepted move. Observers do not disturb the system in this test.

| Total supply | Balanced at a random passage | Balanced just after an accepted move |
|---|---:|---:|
| 4 | 44.21% | 50.00% |
| 6 | 30.60% | 33.33% |

The observer counting moves gives busy states more weight. For four units every departure from balance must be followed by a return on the next accepted move. That is why exactly half the changes end in balance, however long the system stays there.

**One observer sees memory and one does not.** Start immediately after leaving 2–2. A viewer counting completed proposals sees a 10.99% chance of returning on the next proposal for as long as the pair remains unbalanced. A viewer counting individual passages sees 8.33% at the first opportunity, 5.76% after one miss and about 5.30% after a long wait. An unfinished trial carries information that the split does not show. With six units even a completed-proposal viewer watching only balance loses track of which unequal split was reached.

**Short and long trials.** At a fixed duration $k$ the net change per finished proposal for 4–2 relative to 2–1 is $(2/3)^k+(1/2)^k$. It is 1.167 for one passage, 0.694 for two and 0.260 for four. Averaging the two currents separately over all durations gives equal currents. Averaging ratios would answer another question.

For verification the code sums the duration-specific transition matrices with geometric weights and recovers $I+Q/(2S)$, where $Q$ is the [earlier sender generator](../two_places/exchange.py). It computes first returns by summing over every possible duration of the last completed trial. The unfinished probability is checked separately at each count. These are different statistical descriptions of a common process, with no derivation of the physical observers of GR or QM.

## Research decision

The strongest new timing condition is that the number of passages used per trial must be accounted for even when no unit changes sides. A useful next test would couple the link directly to a finite moving supply and debit any actual commitment needed to retain the trial count. Keep the equal-ratio and balance tests fixed. The strongest source test is to remove the auxiliary devices and require an explicit locally conserved flow from the existing CO carriers. Until that is done, the successful apparatus remains a benchmark. No physical measurement or change to the status of CO is claimed.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Keep the sibling exchange code in place. From this directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in cadence supply transport routing observation; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure calculation](figure.py) · [Graph](tests.svg)
