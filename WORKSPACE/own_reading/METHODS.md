# Unfinished progress as a physical distinction

[Plain-language report](OWN_READING.md) · [Previous ledger](../reuse/METHODS.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

The experiments separate an ordinary renewal decision, identifying a source, a possible coherent correlation, a network service rate and a proposed detection rule. Treating all five as the same process would require additional physics.

## 1. No additional register at the receiver

[Carry test](carry.py) · [Log](carry.txt) · [Timing sensitivity](quiet.py) · [Log](quiet.txt) · [Subdivisions](resolution.py) · [Log](resolution.txt) · [Figure](figure.py)

Use the unchanged [two-clock dynamics](../reuse/reuse.py). In whole stock units A begins with 1.5, B with 0.75, their donor with 0.75. Two held units, one circulating unit and a finite reserve of $M$ units complete the budget. Each payment takes one, returns half to the donor and leaves half in record. The invariant includes stock, cargo, reserve, fixed units and half the total renewal count. A at threshold 60 begins at 55. B at threshold 108 begins at zero. Each unfinished clock adds four times its current input on a beat. A ready unfunded clock freezes. Renewal subtracts its threshold. Cargo takes the existing 32-position path. A reserve dispatch after B pays takes $d$ beats to refill A. There is no new receiver latch, comparator, ring, record lookup or timestamp in the evolution.

### A difference concentrated in one existing variable

The first payment at B leaves $x=2$ at beat 34. Starting after a B payment, B gains 3 on $31+d$ low beats and 7 on arrival. For $d=1,2$ (S,L) with $0\le x<7$, at most one additional high beat is needed. The new progress and immediate response are

$$
T_S(x)=(x+2)\bmod 7,\quad I_S(x)=[x\ge5],\qquad
T_L(x)=(x-2)\bmod 7,\quad I_L(x)=[x\ge2].
$$

With first choice S or L and an identical L next, the first payments after preparation both land on beat 68. Residuals are 4 and 0. From beats 68 through 101 the exact integer ledger differs in that field alone. The common next delivery takes B from 103 to 110 or 99 to 106. Swapping only B's progress on beat 101 interchanges the complete next states. In particular, the remaining stock is 0.75 versus 1.75. The extra request in the plain report is a counterfactual eligibility test, not another debit. The input generator and diagnostic histories are outside the state comparison. A selector storing the path list would still hold its history.

The same distinction can be written, exposed and prepared again. Use SLLS versus LLSS. The second return is common and its immediate answer is 1 versus 0. The third compensates for the different delay and the fourth restores progress 2. Both choices take 136 beats, use four reserve units and add four units to record in total. Repeating the blocks needs prepared inputs and a way outside B to select the test responses if a message is to be retained. The response itself uses only the ordinary threshold and stock gate. All 256 eight-bit inputs passed. A prepared 1,024-bit run ended on beat 139,298 with 4,097 payments by each clock, including priming.

### How long can the difference be hidden?

At $(4,0)$ only S gives identical immediate flags and dates, taking the pair to $(6,2)$. There only L does so, returning to $(4,0)$. Each pair takes 68 beats. Inserting $k$ pairs before the test shifts the arrival to $102+68k$. The code checks every beat from 68 to just before that test for $k=0,1,10,1024$. The longest run costs 2,051 units of permanent record including preparation and test. Arbitrarily long finite examples require increasing the initial reserve. In independent fair traffic the chance of no split through the next $n$ arrivals is exactly $2^{-n}$. A split in payment times is an observable consequence. The S and L maps are permutations, so the residuals cannot merge at equal renewal index under common S/L inputs alone.

With $d=4$ the low interval is 35 beats. From 4 the receiver hits 109 before arrival and keeps 1 after payment. From 0 it reaches 105 then 112 and keeps 4. With $d=5$ both reach 109 while waiting and retain 1. In the direct test the states first agree permanently at beat 140, before payment at 141. This merger uses the freezing rule. It is not a reversible deletion of the preparation.

For $Q=108+e$, start the comparison at $2+f$ with $0\le f<1$. As long as $0\le f-je<1$ for $j=1,\ldots,2k+2$, each residual equals its nominal integer plus $f-je$. Induct using the two threshold tests shifted by $e$. This sufficient band shrinks with the storage interval. At $f=1/2$, threshold shifts of $-0.01,+0.01$ moved the first split to just after 49 and 50 matching payments respectively. These are changes to the progress threshold, not percentages.

### What the existing state cannot replace

For $n=6$ arbitrary S/L inputs and initial 2, the residual is $2+4j-2n$ modulo seven with $j$ short paths. All seven values occur at the same count. Any two integer values can be distinguished by a common continuation observing only immediate responses. Exhaustion gives 16 pairs distinguished in one step, three needing two and two needing three. A deterministic predictor restricted to these inputs and outputs therefore needs at least seven distinct internal configurations at renewal boundaries without side information. Progress supplies those seven. This bound concerns effective states, not seven physical units or a specific microscopic implementation.

Even a complete list of immediate responses together with final progress and count fails to identify arbitrary paths. LSL and LLS starting at 2 both give flags (1,0,1), residual 0 and total duration 102, with opposite last choices. For an unknown start, S/L permutations cannot align all possible readings. Allowing longer waits, exhaustive breadth-first search over the seven integer bins gives a shortest common preparation of bin 0 in seven steps (5,1,4,5,1,4,5), then S reaches bin 2. Every $d\ge5$ gives the same residual map at this threshold. This is a scheduled preparation with real costs. For fractional starts the fractional part is preserved at integer threshold.

### Could a timing shift replace the local memory?

Start with 2 and impose the same low intervals of 32 or 33 beats, now allowing payment at subdivisions of the final beat. This receiver-only control holds the low duration fixed relative to each preceding renewal and gives $3/n$ or $7/n$ per substep. For previous progress $x$ and low duration $l$ the time spent at high stock is

$$
t_n=\frac1n\left\lceil n(108-x-3l)/7\right\rceil .
$$

The excess is in $[0,7/n)$. The next common low interval of 33 beats gives a difference of at most one substep between the two next elapsed times. At continuous crossing the first durations are $234/7$ and 34, both excesses are zero and the next durations are both $240/7$. Absolute dates can still differ. The change removes the specific stored excess at renewal. A physical discrete beat, if present, need not be subdivisible. C1's carry rule motivates the experiment. It does not identify the ledger with C5 phase.

## 2. Competition and ambiguity before engagement

[Competing neighbours](neighbours.py) · [Log](neighbours.txt) · [Reversible comparison](passage.py) · [Log](passage.txt)

A and C are both ready with one shared input of 1.5. One wins a priority tie on beat one, replaces its held unit and releases 0.5 into a donor holding 0.75. The other cannot pay from the remaining 0.5. Two alternative priority orders are tested, with equal priors for scoring. One donor shipment travels to B after 32 advances. The first advance can be deferred by a port delay $i$ and a further independent Bernoulli stall $j$ with probability $p$. With A fast and C slow, $i=0,1$ respectively. This routing asymmetry is supplied. Reversing it reverses the winner signatures. Identical ports erase all local discrimination.

B starts at progress 2 with 0.75 free. It uses the same gate as above. Two additional whole units are initially held aside, each becoming available 34 beats after the preceding B payment. B releases into the donor. Only the initial winning draw activates the outbound route. The budget is 9 units including the three held units, one carrier, two probe units, three free pools, all cargo and record amounts. No source label enters B. The second and third deliveries test the first and second follow-up responses.

| Extra beats $i+j$ | First arrival | First payment | Residual | First follow-up immediate | Second follow-up immediate |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 33 | 34 | 4 | 1 | 1 |
| 1 | 34 | 34 | 0 | 0 | 1 |
| 2 | 35 | 35 | 3 | 1 | 0 |

The ambiguous middle row has exactly the same B trace under either cause. For equal priors the maximum probability of success is half the sum over readings of the larger conditional probability. The full record and first residual each give $(1+\max(p,1-p))/2$. The first follow-up gives $(1+|1-2p|)/2$. The second alone gives $(1+p)/2$. At $p=1/2$ the latter reaches 75%. This is an ensemble score for an observer with a known port assignment. An extra beat of probe delay makes both first responses immediate in the clean case. Removing one makes both wait. No universal origin detector follows.

### What an unresolved alternative could carry

The classical priority comparison supplies no quantum trajectory. In a separate reversible construction, suppose the seven bins support coherent cyclic translations. Control a shift of $+2,-2,+1$ by the three delays, matching the classical residuals from 2. Keep orthogonal source paths and an explicit independent timing system. Apply the conditional shift to a common state $u$ and trace out the timing system for each source. A later ideal test with equal priors gives

$$
P_{\rm best}=\tfrac12+\tfrac14\|\rho_A-\rho_C\|_1 .
$$

A sharp bin gives the classical optimum. For $(|2\rangle+|5\rangle)/\sqrt2$ without jitter, the conditional states overlap by 0.5 and the later optimum is 93.30%. A uniform superposition is unchanged by all shifts and gives 50%. The controlled inverse restores full source contrast when both controls and B are available. The check compares known preparations or source correlations under a later measurement. There is no selected winner inside the coherent superposition. This extension supplies a possible coupling by assumption, not a derivation of a measurable progress operator, simultaneous classical records on unresolved branches, or permission to read out an outcome before C8.

## 3. Active clocks on the same fluctuating network

[Active calculation](active.py) · [Log](active.txt) · [Earlier transport](../whole_supply/METHODS.md) · [Static and passive comparisons](../reuse/METHODS.md)

Use the infinite cubic random matching process with all sites initially full, independent new edge priorities each round, and slots of free stock 0.5 or 1.5. The source A is active every round and B every $k$ rounds, with phase zero. Within an active round use three local beats. Each adds the number of half units available if progress is below three. Pay when progress reaches three and stock is at least one whole unit. Payment subtracts three progress and reduces stock by half a unit net. Inactive rounds hold progress fixed. Exhausting the six possible progress values confirms a full site makes two payments and an empty slot makes zero, ending with 0.5 either way. Transport follows. Varying cadence is an explicit choice of service schedule. This does not test every continuously accumulating clock or identify cadence with mass.

Write $h_t$ for expected post-consumption holes and $y_t$ for expected newly consumed units. Fresh matching makes the conditional mean transport operator $P$ move to each neighbour with probability $1/11$ and stay with probability $5/11$. Thus $h_t=Ph_{t-1}+y_t$. At active sites the corresponding post-consumption hole equals one exactly. The expectation dynamics close without any independence assumption about nearby stocks.

To see that a limiting periodic solution exists, start empty of holes an increasing number of whole periods in the past. Each update averages neighbours then sets active sites to one, preserving componentwise order and bounds. At each phase the sequence therefore increases to a limit. Unrolling the recurrence gives a sum of past deposits. At fixed separation the transport kernel is $O(t^{-3/2})$ as in the [previous derivation](../moving_clue/METHODS.md). Only two sites deposit, so summability permits taking the limit term by term.

For separation $r$ along an axis let $K_j(r)$ be the spatial kernel of $(I-e^{-2\pi i j/k}P)^{-1}$ at temporal harmonic $j$, interpreted by its convergent return sum. Write $K=K_0(0)$ and $m=K_0(r)/K$. The zero mode is 11 times the earlier lattice Green function. For the other modes integrate $\cos(r t_1)/(1-e^{-2\pi i j/k}\lambda(t))$ with uniform measure on $[0,\pi]^3$, where $\lambda=1-6/11+(2/11)\sum_i\cos t_i$.

Let $b$ be B's mean consumption per round. Its normalized Fourier coefficients all equal $b$, since it acts only at phase zero. A's coefficients $a_j$ obey

$$
K_j(0)a_j+K_j(r)b=[j=0].
$$

B's post-consumption hole is one at phase zero, so $\sum_j(K_j(r)a_j+K_j(0)b)=1$. Eliminate $a_j$ to obtain

$$
b=\frac{1-m}{\sum_j [K_j(0)-K_j(r)^2/K_j(0)]},
\qquad b_{\rm alone}=\frac{1}{\sum_j K_j(0)}.
$$

The square is an ordinary complex square. Conjugate terms pair to a real number. Renewal rates are twice the consumption rates. The script also solves the $k+1$ equations in phase coordinates, checks probabilities, compares quadratures of orders 56 and 72 on the nonconstant modes, and recovers the known $k=1$ ratio $1/(1+m)$.

For fixed finite $k$, nonzero harmonics have smooth periodic spatial symbols without poles on the real torus. Repeated integration by parts gives decay faster than any fixed inverse power. The zero-mode correction in the denominator is quadratic in $m$. Consequently $1-b/b_{\rm alone}=m+O(m^2)$ for every fixed cadence, whereas the static comparison gives $1-3^{-m}=m\ln3+O(m^2)$. The ratio approaches $1/\ln3=0.910239$. This comparison uses the unperturbed single-source normalization. Inserting B changes A's rate as well, an effect listed separately in the log. The passive rule instead adds the instantaneous free fraction, giving slowdown $2m/3$. Active service depends on the availability of a whole unit. The closer leading coefficient does not fix the normalization or remove the cadence dependence at finite distance.

## 4. A response passed on through light

[Emission calculation](light.py) · [Log](light.txt) · [Prior count-echo model](../count_echo/COUNT_ECHO.md) · [Counting caveats](../c8_ancestry/ANCESTRY_FROM_FOUNDATIONS.md)

Take the noisy case $p=1/2$. Select one follow-up response in each separate setup. Assume that response controls one of two symmetric contact paths. The conversion of the renewal response into this electromagnetic contact is an input still to be explained. No source-dependent arrival date or other clue is given to the detector. Use 60 distinct emission lines with energies evenly spaced from $1.2B/60$ to $0.8B/60$, $B=0.9573775377643681$, widths $0.05\epsilon_j^3$, and $V=2\times10^{-8}\sqrt2(0.904)$ in the earlier units. Then $v=V/\Gamma_1=0.072846<1/4$ in units with $\hbar=1$. The opening is broad under the candidate rule. Count successive self-powered electromagnetic emissions, excluding preparation and the opening quantum. No externally supplied steps, overlapping ancestors, repeated reabsorption or alternative forces enter this count. Controls remove qualification for a drive-supplied ladder, a non-electromagnetic ladder or a failed opening. Fifty is an illustrative threshold only.

Two different readouts must be kept apart.

1. **Outgoing radiation only.** Assume each line has normalized conditional modes of overlap $c=0.98$, independent across lines given the response. At fixed count $n$ the two response states overlap by $c^n$. If the probabilities of an immediate response differ by $\Delta$ between the two neighbours, the difference of the two source mixtures is $\Delta$ times a difference of pure projectors up to sign. The best later source success from the light alone is $(1+\Delta\sqrt{1-c^{2n}})/2$. The first response has $\Delta=0$, the second $1/2$. At 50 emissions the optima are 50% and 73.28%. At 60 they are 50% and 73.87%. Smooth contrast here describes the unprojected conditional radiation overlap, without any additional C8 update. These optima do not assert that a measurement has already happened.
2. **Engaged path by a deadline.** In first-lifetime units use $\dot S=-ivC$, $\dot C=-ivS-C/2$ from initial $(1,0)$. Feed the first emitted level with $|C|^2$ and subsequent levels with rates $\Gamma_j/\Gamma_1$. The script exponentiates the real population and coherence equations, checking positivity and total probability. Assume a perfect path readout when the count reaches 50 and otherwise guess. If $F$ is the reached probability the two source scores are $1/2$ and $1/2+F/4$. At time 200, $F=0.915214$ and the second score is 72.88%. Both arrangements have the same count law even though only one response reveals anything about the neighbour.

A contact could therefore qualify by the proposed rule while providing no information about a more remote cause. No value for the threshold, basis selection, or microscopic coupling of CO progress to light has been inferred.

## Reproduction

Run **sh verify.sh** in this directory. Retain the sibling reuse and moving_clue directories. The reference run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The script reruns all assertions, compares seven saved logs and regenerates the diagram in a temporary directory. Different numerical or plotting versions may change last digits or SVG serialization.
