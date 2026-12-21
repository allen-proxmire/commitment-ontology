# How much of a relationship survives in an average?

21 December 2026 · Follow-up to [Two places and one relationship](../two_places/TWO_PLACES.md) at 7bd5bb1 · [Design](DESIGN.md) · [Existing rules](../../TECHNICAL_APPENDIX.md)

These are mathematical tests of candidate mechanisms. The rules, grades and falsifiers of CO are unchanged. No experimental data were fitted or collected.

**The most useful result is a working example of a summary.** In all three exchange models, six free units can be described by two numbers if the question is how the average split will evolve. At seven units the same two numbers can give the wrong answer. We can identify the precise information the shorter description loses.

**The hardest result concerns the last unit.** There is a difference between arranging an equal exchange once and explaining how that exchange keeps happening. On a single segment, continued travel requires some account of what turns it around.

![Six-unit evolution from two equal means, and the effect of when a four-unit clock starts](summaries.svg)

## 1. What information does the sender need?

[Calculation](local.py) · [Results](local.txt) · [Earlier analysis of relation feeding](../relation_feeding/RELATION_FEEDING.md)

Use the previous comparison throughout. One existing relation, integer free amounts $a,b$ of at least one, single transfers, no draws during free transport, and one common time scale. Set the quantum and conductance to one. P1 is read as an instantaneous conditional mean outward current at A of $\ln(a/b)$. Other readings of P1 remain possible.

Suppose A knows its own amount and an old message $x$ about B. B has its own old message $y$. Let each end set a departure rate $r$ with no further acceptance decision. Require

$$
r(a,x)-r(b,y)=\ln(a/b)
$$

for every admissible current pair and independently variable messages. Protect the last unit, so $r(1,y)=0$. Pair any sender with a receiver holding one. The equation forces $r(a,x)=\ln a$ whatever message the sender remembers. **It is possible to allow memory and derive that it does no work.** The essential condition is that the same local information can occur opposite a receiver down to its last unit.

Does local causation alone guarantee that condition? No. An isolated pair could remember its conserved total $M$. Each end could infer the other amount by subtraction, without waiting for any fresh signal. For example, add $\ln(\min(a,M-a))$ to each sender's rate. Both sides add the same amount and preserve P1 and the floor. At 4–2 this changes the probability of the richer side sending first from 2/3 to 3/5. A link coordinating the two ends could also add equal traffic.

The calculation solves the linear constraints on a grid of possible own and neighbor amounts 1 through 8. Independently variable old messages leave zero adjustable directions. Current information or a known total leaves 28, one per unordered pair above the floor, including equal pairs. Smaller grids give the same pattern.

This is a conditional derivation. In a permanently isolated pair the memories may be constrained. To justify the stronger assumption, show that other neighbors or local draws can change the receiver's amount without changing the sender's available information, while P1 still holds at the same resolution. The argument concerns launch rates. Delayed arrivals, rejected attempts and joint swaps need their own treatment.

### Follow-up check with an actual third neighbor

[Three-place test](neighbor.py) · [Results](neighbor.txt)

We added this check after the two-place calculations. Put A, B and C in a line with free amounts 4, 2 and 1. Assume both links are live, each end backs half a unit per link, there are no holds or births, and all rates refer to the same time. The middle place can cover both links with one unit. Let P1 apply separately on each link to instantaneous launch rates. Assume finite rates, individual stock changes, and no jump in A's launch rate at a B–C event until information can reach A. This last condition concerns the actual rate given the history, beyond merely forbidding an observable signal.

1. C is at the floor. P1 therefore demands a positive B-to-C rate of $\ln 2$. This transfer can occur first. It leaves 4, 1 and 2.
2. B is now at the floor. Its B-to-A rate is zero. P1 on A–B therefore fixes the new A-to-B rate at $\ln 4$.
3. A cannot change its launch rate at that instant. It was already sending at $\ln 4$. Subtract the original net flow $\ln 2$ to obtain B's original rate toward A of $\ln 2$.

Thus the conditional chance of A sending, **given that the next event uses A–B**, is 2/3. With the third place present the probabilities for the very next event are 50% A to B, 25% B to A and 25% B to C in the constant-rate race. This is a conditional way to recover the earlier two-place odds without imposing a universal sender function.

The extra-traffic alternative above must either change A's rate immediately or miss the new P1 current by $\ln 2$. A single step from three down to two need not force a unique answer because B can still send. The argument works for any A opposite two when the third place can receive as specified. Extending it to an isolated pair requires that removing the third place does not alter the relevant rates. A coordinated link that accepts or blocks an arrival, P1 averaged over travel time, or a finite transit delay between launch and stock change could escape this argument. The current CO rules leave that timing question open.

### When is the average enough?

Consider many preparations of the same pair.

| Preparation | Average at A | Average at B | Average current out of A |
|---|---:|---:|---:|
| Always 3–3 | 3 | 3 | 0 |
| One third 1–5, two thirds 4–2 | 3 | 3 | −0.074381 |
| Mirror of that mixture | 3 | 3 | +0.074381 |

The isolated 1–5 case carries a strong current back toward A. The two 4–2 cases do not quite cancel it. The second row gives $(\ln(1/5)+2\ln 2)/3=\ln(0.8)/3$. The sign tells us A gains on average. This example attains the largest magnitude for a six-unit pair with those means. A linear objective at fixed normalization and mean reaches an extreme on at most two support points, all checked in the code.

Averaging the individual logarithms gives the log ratio of **geometric** means. Substituting arithmetic means into P1 loses this information. At fixed total the current is linear in the imbalance on the allowed grid through four units. Five is the first total where the average split can miss the average current. Even at four, linear closure does not imply that plugging a fractional mean into the logarithm is exact.

Making all amounts a million times larger preserves the discrepancy if the proportions stay the same. Keeping deviations fixed at −2, +1, +1 while increasing the mean per side to $n$ makes this example's discrepancy fall as $-4/(3n^3)$ to leading order. Small relative fluctuations matter. Large numbers alone do not guarantee a good summary.

### An exact shorter law

The next calculation was prompted by the averaging result. It was exploratory. Retain mean imbalance $X$ and mean outward current $J$. For six units in the sender model the equations in conductance time are

$$
\dot X=-J,\qquad \dot J=2.23115470 X-3.68887945 J.
$$

The coefficients shown are rounded. They come directly from the transition rates. No trajectory was fitted. These equations determine the mean split at every later time for any initial distribution. The other two models give different coefficients.

Why it works is simple. At six units the possible A amounts are 1, 2, 3, 4, 5. For any quantity that changes sign on swapping ends, only its values at 1 and 2 are independent. Imbalance and current supply two independent such quantities. The rates respect reflection, so taking a time derivative stays inside that two-dimensional space. At five units the same reasoning works.

At seven units there are three mirror pairs. The code checks the derivative directly. For each previously fixed model it needs information beyond the two summaries. For the sender rule, two example preparations both start at mean A of 3.5 and mean current zero. After one time unit their mean A amounts are 3.499582 and 3.500418. The effect is small and the failure of exact equality is real. The proof concerns these particular summaries and the future mean. Recovering individual paths or an entire distribution is a different task.

This is an example of how a law governing averages can be exact within a domain and lose accuracy outside it. It supplies no derivation of general relativity or quantum mechanics.

## 2. What can move at 1–1?

[Calculation](motion.py) · [Results](motion.txt) · [Earlier maintenance tests](../maintenance/MAINTENANCE.md)

- **Single hops.** A whole unit leaving either side would violate the protected floor. The preceding models freeze.
- **A simultaneous swap.** Put one unit in each direction. The final split is still 1–1. With identical unmarked units, the endpoint amounts cannot distinguish this from doing nothing. An explicit state of transit, timing or another coupling would give the passage physical content.
- **During a crossing.** With both units traveling, there are zero parked at each end. Assigning half of each traveling unit to each end gives one credited to each. Counting parked and moving units separately conserves two. Requiring half a unit actually parked at each end forbids this trial. Half-credit is a convention to test, with no extra stock created.

**The return trip.** As a diagnostic, track two distinct histories on a single oriented segment. Each traveler can cross once before having to reverse direction. With $N$ traversals at least $N-2$ individual reversals are required for $N\ge2$. Alternating travelers cannot evade this by moving one to the next starting point for free. Of the 128 legal histories checked for 14 alternating trips, the minimum is 12 turns. Eight paired swaps also give 14 turns for 16 crossings.

P5 refers to mean direction in transit and momentum of the whole step. The sum of signed steps in every paired swap is zero. Applying P5 to each tagged path separately is stronger. On a two-place graph a global direction might itself require more structure. The count therefore challenges a specific picture of individual return trips. It does not prove that CO requires 12 commitments.

If each turn were a renewal retaining 0.01, two initial units with one total unit reserved for feeding permit at most 100 paid turns, ignoring every other cost. Requiring both units to remain available permits none. A separate through-route, an explicit reversible response of the endpoint, or a collective state with no individual turns each changes the assumptions. A sustained physical mechanism has yet to be selected.

## 3. Could a physical clock read a transfer?

[Calculation](clock.py) · [Results](clock.txt)

Replace the earlier passive display with a trial counter that must complete a tick. Assume a fixed held amount $H$ at each end, separate from the free stock. The counter at A starts with zero progress and advances by $k/(k+H)$ at each beat, where $k$ is the current free amount at A. This is an added model of P3's held fraction. C1 motivates carrying partial progress. We assume sampling and partial progress do not themselves change the free transport before completion.

Start at 4–2. Sample once, allow one conductance time of transport, then sample again. Two samples complete a unit of progress if $k_1 k_2\ge H^2$. With $H=3.75$ this needs at least four at A on the second sample. To take a unit from B while keeping one there requires at least two at B. Together these conditions select exactly 4–2 on the second sample. The same threshold holds for $\sqrt{12}<H\le4$.

| Exchange rule | Tick with last unit protected | Tick if last unit accessible |
|---|---:|---:|
| Sender only | 35.56% | 51.91% |
| Equal weight per split | 25.76% | 53.62% |
| Equal weight per mobile assignment | 41.12% | 51.94% |

The result depends heavily on whether the clock may take the last unit. With access, two models become nearly indistinguishable here. With protection, a tick detects the final split. It cannot distinguish an uninterrupted wait from an excursion and return. At 1–1 the same protection prevents a tick even if swaps occur.

The first tick changes the situation. In the illustrative C1 transaction the chain releases 0.99 at A, leaves 0.01 as record, and takes one at B to hold next. Free stock goes from 4–2 to 4.99–1. Held stock in total is unchanged. We stop there. The integer model cannot continue unchanged, and the surrounding field and held distribution may also change.

The detector needs an independent explanation of its held amount, beat spacing, access to B, effect before completion and ability to report a tick. The comparison establishes a possible first response, with no justified nondisturbing monitor of individual hops.

## 4. Can a record affect the future without revealing a path?

[Calculation](reader.py) · [Results](reader.txt) · [Previous record constraint](../p6_record/P6_RECORD.md)

**A test for any proposed reader.** Suppose $n$ locations are drawn independently from the same unchanged pure state, with probability $p$ at A. Let $Q_j$ be the full distribution of what a reader can subsequently reveal if $j$ draws landed at A. Assume it depends on the count alone. For the output to depend consistently on the local density matrix for every ensemble, a phase-insensitive reader must obey

$$
Q_j=(1-j/n)Q_0+(j/n)Q_n.
$$

Indeed the output is a binomial average of the $Q_j$. Independence from how a mixture was prepared requires a linear interpolation in $p$ between endpoint laws. Uniqueness of the coefficients in the degree-$n$ Bernstein basis gives the formula. This is a necessary test for this sampling model. It is weaker than the prohibition on readable path information. For complete path blindness all these distributions must coincide.

A uniformly random one of the marks passes the interpolation test. Reading two independently selected marks from the same list, with replacement, can fail it. At two marks the difference in the chance of seeing left twice is 12.5 percentage points between the two ensembles below. Testing each reading separately misses the leak.

**Can a clock remember?** Use the [previous two-draw diagnostic](../two_places/TWO_PLACES.md). Start with three free units per side, pause motion and debit one unit at each drawn location. This large debit is an illustration. Equal mixtures of left/right states (Z) and plus/minus states (X) have the same local density matrix. The assumed draws give different split probabilities. Run the protected clock from section 3 with four free units and $H=1.9$. With the sender model the probability of ticking differs by **14.30 percentage points** between X and Z when the two samples are one time unit apart.

- Wait before starting the clock, then leave one time unit between beats. The gap tends to zero as transport mixes the stocks.
- Start immediately and wait between beats. The gap approaches **11.05 percentage points**. The first partial count remembers the original difference after the stock has settled.

For the latter schedule the gap is $[p_*+(2-p_*)\exp(-t\ln(3)/p_*)]/4$, where $p_*$ is the previous four-unit equilibrium balance probability. It follows by conditioning on the first amount. Starting at one cannot reach the progress threshold. Starting at two or three requires the second amount to be two, given the gate.

If a distant choice on an entangled partner could prepare these ensembles without a local message, this readable gap would violate [no-signalling](https://arxiv.org/abs/quant-ph/0102125). This excludes the combination of assumptions. It establishes no such ability in CO. In particular the clock, its retained progress and its treatment of unresolved local dents were hypothesized.

**Two controls help separate the issues.**

1. Give a counter only the total debit, sharing it equally by stipulation. With no transport, a held amount of 2.5 and three initial units per end, two beats suffice before a total debit of two and fall short afterward. Location statistics disappear from the result. A total can have consequences without disclosing a path. Sharing the debit has been inserted here. A causal mechanism compatible with the local record rule remains open.
2. Allow a genuine local measurement to change the state. The code uses diagonal measurement operators with entries $\sqrt{(1\pm\eta)/2}$ and $\sqrt{(1\mp\eta)/2}$. Two readings give identical joint statistics for Z and X. The interference contrast for a plus input becomes $1-\eta^2$, or 64% at strength 0.6. This is an ordinary [information and interference tradeoff](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). A measurement of this kind would need to be distinguished from a CO renewal that is supposed to leave the path unresolved.

## Progress and next decision

Using [Lakatos's distinction](https://plato.stanford.edu/entries/lakatos/) as a guide, this investigation shows mathematical progress. We isolated a condition selecting a unique sending law, found an exact description in averages with a calculable limit, and excluded a particular readable-clock model. Those are conditional results about proposals. A novel prediction for a physical apparatus and independent evidence for it remain outstanding. Counting successful numerical checks cannot supply either.

The three-place test narrows the next decision. Define exactly when P1 applies, at launch, on arrival or over a longer interval. Test whether the same two-to-one odds survive an explicit finite trip with no instant update at A. For the last link, require an account of what distinguishes passage from rest during a crossing and how the direction of the return is set. Keep the present two-place results as controls.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Keep the sibling [exchange code](../two_places/exchange.py) in place. Run from this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in local neighbor motion clock reader; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure calculation](figure.py) · [Graph](summaries.svg)
