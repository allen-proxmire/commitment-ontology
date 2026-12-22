# Can a relationship remember enough to keep another alive?

[Plan](DESIGN.md) · [Previous writes and accounts](../retained_information/RETAINED_INFORMATION.md) · [CO appendix](../../TECHNICAL_APPENDIX.md) · [Free mirror boundaries](ROTORS.md)

A hub with two approaching arrivals needs to choose a branch before either reaches it. A memory of a previous order helps **if that order predicts the new one and paying for the memory leaves enough to act**. Both conditions can fail.

The clearest result concerns maintenance. In this ring, there is a minimum number of rounds that need coordination for a particular memory to stay readable. The timing of those rounds matters. The calculation leaves the amount of record per event open.

![Two equally expensive schedules, and the best discrimination at each budget](rounds.svg)

## 1. Put a remembered order in charge of a handoff

Use the two histories from the previous test. Four neighboring exchanges happen on eight positions. In one history the starting positions of those exchanges are 1, 2, 3, 6. In the other they are 1, 6, 3, 2. Each edge is used the same number of times. The surviving marks are three positions apart in history I and two in history II.

We supply an earlier signal order. B then C selects write I and C then B selects II. Both histories are equally likely. Start the read experiment in a uniformly random orientation of the written ring. No orientation label, rank values or time-stamped log reaches the reader. Every single slot has the same 1/4 chance of holding a mark in either history. Two slots together can still tell us something. Uniform orientation is a preparation assumption. It costs no extra physical rotation in this accounting.

A turn takes 16 rounds. Each round visits four disjoint neighboring pairs, shifting the matching by one position every round. The first pair trades or stays with equal probability. Each next pair copies the preceding decision with probability $r$ and otherwise draws afresh. At the end a reader sees the two marked positions and selects the more likely past order. It serves the corresponding branch first. The reader has no access to impending arrival times.

Use the [earlier blind scheduler](../inherited_order/hub.py) with A initially holding one unit and 1.15 free. B and C each have 0.425 free and one unit already approaching A. A launches on the selected branch at tick 2. The first arrival releases funds after 40 ticks of processing. A needs two ticks to launch on the other branch. Test the 3,306 ordered arrival pairs that admit both first handoffs with the original stock, from tick 2 to 100 with a gap of at least 42. The other 6,495 pairs cannot both clear that timing test even with a correct choice.

For each unordered pair of times, let the next order repeat the old order with probability $\rho$, independently of the memory noise. This supplies the predictive link. There is no new warning at A. If read accuracy is $a$, serving the remembered first branch succeeds in selecting the earlier one with probability

$$
q=\rho a+(1-\rho)(1-a).
$$

The code evaluates both choices on the integer ledger for each timing, then weights the funded outcomes by their exact decision probabilities computed in floating point. The table gives expectations across equally weighted cases. These are two successful initial replacements, with no claim of indefinitely sustained traffic.

| Previous order repeats | Correct first choice at 99% copying | Expected cases with both branches covered | Matched reader given only totals |
|---:|---:|---:|---:|
| 100% | 91.85% | 3,036.6 | 1,653 |
| 75% | 70.93% | 2,344.8 | 1,653 |
| 50% | 50.00% | 1,653 | 1,653 |
| 25% | 29.07% | 961.2 | 1,653 |

The last row tests a fixed policy that follows the remembered order. A reader told the order usually reverses could instead reverse its choice. The totals reader knows the identical counts and costs and has equal prior probabilities. It cannot infer the earlier side. These controls do not exclude a cheaper memory such as one reliable local latch.

**Pay before acting.** Charge A 16 hops for the four prepared write rounds, 4 for initial inspection, 64 for 16 coordinated rounds and 4 for reading. At 0.0001 per hop, the prepaid record is 0.0088. Preparation precedes the decision window. The final 72 hops at 0.005 each take 0.36 of the 0.40 available before the launch clock starts. The apparatus, local operations, timing source and knowledge of the decoding probabilities are supplied. The snapshot accounts for these hop charges by reducing A's available balance. The prior signal source and concurrent activity before the snapshot are outside this ledger.

At 1.15 free, that price leaves all 3,306 correct choices fundable. At 1.110 free, only 2,436 are fundable. With fully predictive history and 99% copying this still gives 2,237.5 expected successes against 1,613 for an unpaid blind choice. At 1.105 free, paying for this reader leaves **zero** fundable pairs. An unpaid blind choice still gets 1,596. Stock removed from A in those controls is held outside the active ledger.

[Decision and ledger code](decision.py) · [Outputs](decision.txt)

## 2. What must be paid to maintain a distinction?

There are three separate questions. Can the distinction survive the intervening events? Can a reader reach it? What charge does each necessary action incur?

### Maintenance with a choice of rounds

Keep the full reader. On a paid round one carrier travels four hops and the pairs follow the copying rule. On an unpaid round each pair chooses independently. Local choices still take place. We charge only for inter-station coordination here. All schedules are chosen before the write is revealed. We search the entire set of 65,536 schedules of length 16. At each price we give the reader the best decision rule for that schedule, with no observations of the intermediate swaps.

| Copy probability on paid rounds | Best accuracy with 8 paid | Best with 15 paid | With all 16 paid | Minimum rounds for at least 75% |
|---:|---:|---:|---:|---:|
| 100% | 75.00% | 75.00% | 100% | 8 |
| 99.9% | 74.72% | 74.72% | 99.11% | 16 |
| 99% | 72.30% | 72.33% | 91.85% | 16 |
| 96% | 65.84% | 65.96% | 75.15% | 16 |
| 95% | 64.13% | 64.30% | 71.38% | Unattainable |

At perfect copying only **two of the 12,870 schedules with exactly eight paid rounds** reach 75%. Pay all odd rounds or all even rounds. Paying the first eight instead gives 50.01%. The threshold is our choice. At 99% copying and a 60% target, eight rounds still suffice. A reader restricted to odd versus even separation needs all 16 coordinated rounds for 75% even with perfect copying. The full reader can use a different relation that survives.

### Why the alternating schedule works for any length

For the two uniformly rotated writes, perfect coordination on paid rounds, independent fair choices on unpaid rounds and the full final pair as the only observation, **at least 75% accuracy is possible exactly when all unpaid rounds use a single matching**, including the case of no unpaid rounds. For $n$ rounds the minimum number paid is therefore $\lfloor n/2\rfloor$.

1. With every round coordinated, both marks move together or both stay. The parity of their separation identifies the write perfectly.
2. At the first independent round, color its four pairs alternately blue and white around the ring. A coordinated exchange on the other matching switches the color of both marks together. An exchange on this matching keeps each color fixed. Thus before and after the first independent round, history II always has unlike colors, while history I has like colors half the time. This follows by checking the eight starting rotations at distances two and three.
3. Unlike colors mean neighboring colored pairs. Translation by two slots preserves the distribution and cycles through all four neighboring pair combinations. Independent choices within each pair then make each mark uniform inside its pair. Conditional on unlike colors the two histories now have identical distributions. Like colors identify I. Guessing II otherwise succeeds three times in four. No later history-independent random motion can improve this, since any later reader could be simulated from the current observation. If every other unpaid round uses this same matching, the color comparison survives for as long as desired.
4. An independent round on the other matching strictly lowers that success. To see this, subtract the two position distributions just after the first independent round. All unlike-color configurations have strictly negative difference. Like-color configurations have nonnegative difference with positive total. These signs persist until the other matching acts independently, because intervening moves preserve color equality and include the identity with positive probability. Take a positive configuration. Its two marks must occupy distinct pairs of the other matching, whose pairs each contain both colors. Moving just one mark gives a negative configuration. That independent round can send both configurations to the same output with positive probability, so opposite signs partially cancel. The sum of absolute differences strictly decreases. Later moves cannot recover the loss.

For two equally likely histories with final distributions $p_1,p_2$, the optimal success is $1/2+\sum_x|p_1(x)-p_2(x)|/4$. The calculation uses the [28-state transition matrices](../retained_information/bit.py) for unordered marked positions. It checks the classification against every schedule at lengths 1 through 16. The argument above handles longer runs. The noisy rows are finite calculations.

[Schedule enumeration](maintenance.py) · [All tested prices and accuracy targets](maintenance.txt)

### Reading the result locally

Now coordinate all rounds with 99% copying. A reader starts and ends at one of four stations around the ring, each with two slots. It may choose a neighboring station after seeing its home slots. It must return with the decision. Travel in either direction is allowed. The marks stay fixed during the read.

| Maximum read travel | Best accuracy after one turn |
|---|---:|
| No hops, home pair only | 54.53% |
| Two hops, one neighbor and back | 61.26% |
| Four hops, whole ring | 91.85% |

Odd-length closed walks are impossible here. The computation maximizes over both directions for every possible home observation and selects the more probable history for each resulting observation. A full circuit attains the full-data bound. Four hops are necessary and sufficient for the chosen 75% criterion within this reader model. This is a worst-case route length. No claim is made about optimal average cost or readers with side information.

### Does this derive δħ?

**It gives a conditional minimum number of operations. The scale of record per operation remains free.** At 99% copying and the 75% target the fixed schedules need 16 coordinated rounds, so coordination alone uses 64 hops. At price $c$ that costs $64c$. Reduce every hop price by any positive factor and keep the transition law fixed. The observable distributions are unchanged. Any positive proposed minimum amount can be undercut in this family. Even the count depends on the default rule. If every pair already has the same standing instruction to swap, separation parity persists without a traveling instruction. Such shared behavior is an extra assumption.

The handoff supplies an **upper bound**. In ten-thousandths, let $u<v$ be the two arrival ticks. For the second send A must have started with at least

$$
10540+10200-9900+100+u+42+100\,\mathbf{1}_{v=u+42}
$$

after prepayment. The last charge applies when the second landing occurs exactly at launch, since landings are charged first. In the eligible set the largest requirement is 11140 and the smallest 10984. From 11500, charging 360 still covers all correct choices. Charging 361 loses two. Charging 516 leaves 112. Charging 517 leaves none. For 88 equally priced hops, covering all pairs permits at most $0.036/88$ units per hop.

[CO's C3](../../TECHNICAL_APPENDIX.md) assigns a candidate retained amount δħ **per repeat**. A carrier hop has not been identified with one repeat. Even imposing one repeat per hop would only convert the conditional operation count into a multiple of an unknown δħ. Obtaining a positive scale would require an independent constraint linking the cost to the reliability or dynamics. The tests do not determine the physical value of ħ or δ.

## 3. Does a final release still help if timing varies?

Continue the [earlier shared hub](../retained_information/reach.py), with A at 1.15 free, each outer site at 2.425 and one incoming traveler per branch. Each additional branch brings its own stock and traveler. Within each comparison the initial stocks and subsequent random draws are identical. In one run A may spend a release from a branch that has lapsed before processing finishes. In the other it holds that release aside. Compare total new departures across all branches.

Independently perturb the initial arrival times, subsequent travel times and processing durations by a uniform integer from −3 through +3 ticks. Each trial keeps the two-tick warning relative to the actual landing. A fixed seed assigns errors by branch and trip. The readiness threshold here is 1.054.

| Arrival ticks before perturbation | More departures with release, out of 1,000 | Mean extra departures |
|---|---:|---:|
| 18, 60 | 811 | 8.02 |
| 18, 70 | 978 | 10.76 |
| 8, 50, 92 | 1,000 | 18.69 |
| 8, 36, 64, 92 | 1,000 | 22.00 |

The first row includes early failures. Restrict it to the 551 matched trials in which both branches already achieved two sends in both runs. The final release still helped in 362. With the wider gap all 1,000 qualified and the release helped in 978. Additional branches can fail early and still supply releases. More total activity does not imply every relationship survived.

The code also tests ±1 and ±6 ticks and thresholds 1.044 and 1.064. These are paired samples, without a claim of universal benefit or independent evidence about nature. The implementation reproduces 9,918 prior deterministic outcomes including the final record totals. It checks conservation including amounts held aside. Each site uses one actuator, requiring two ticks. Only requests started at the warning can meet the deadline. Simultaneous requests use branch order.

[Simulation](release.py) · [Counts, controls and perturbations](release.txt)

## 4. Let the boundaries respond

The [separate mirror experiment](ROTORS.md) found that the starting localized state can push its own boundary away under a proposed feedback rule. Equal opposing contributions cancel at exact reversal. A small disturbance tests how fragile that cancellation is.

## Next decisive tests

Give the ring a cheaper competitor using a single local latch at the same noise, deadline and total stock. Then generate both the earlier write and the next arrival from one evolving process so that the predictive correlation is measured. For the price question, test whether a proposed local dynamics forces a relationship between reliability and record without specifying the desired charge.

## Reproduction

Use Python 3.12, NumPy, SciPy and Matplotlib with sibling workspace directories intact. Run here with assertions enabled. Output includes deterministic calculations and the seeded release simulation. Numerical libraries can affect final digits.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in decision maintenance rotors release; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~

[Figure source](figure.py)
