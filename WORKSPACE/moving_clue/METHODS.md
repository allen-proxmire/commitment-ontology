# A relay, two routing rules and competing clocks

[Plain-language results](MOVING_CLUE.md) · [Previous timing and deterministic tests](../passing_memory/METHODS.md) · [CO appendix](../../TECHNICAL_APPENDIX.md)

The four experiments answer related questions with different assumptions. A finite, charged chain tests a temporary distinction. Repeating supply on an infinite lattice tests routing and competition. An ideal reversible chain tests whether a distinction can be returned. None of the three dynamics is inferred from the others.

## 1. A difference that moves through the links

[relay.py](relay.py) · [event log](relay.txt) · [plot source](figure.py) · [figure](handoff.svg)

### Preparation and accounting

Use $n\ge2$ clocks, each holding a replaceable unit, with a private adjacent input $R_i$. The old unit is held on the side of the clock beside the **next** link's donor $D_i$. On renewal, the clock takes a whole unit from its input, adds 0.5 to local record and releases 0.5 from the old unit into that donor. The last clock releases into a terminal tray. All cargo transfers between places are whole units. The half-unit release is local. This routing of returns to separate pools, their isolation from unintended draws, and the readiness gain below are chosen, not derived. We charge no extra energy for moving the held replacement to its new position. A proposed physical implementation must account for that operation.

We take the first clock's initial progress as 55/60 or 53/60 from [the preceding matched case](../passing_memory/PASSING_MEMORY.md). We prepare a new network with those values, rather than continuing all degrees of freedom of that experiment. Initially $R_1=1.5$ and all other inputs and donors equal 0.75. All other clocks start at zero progress. Every link additionally has one reusable moving unit. No fresh stock is injected. For eight clocks the initial free amount is 12, the held and moving units total 15, and the complete budget is 27. Eight renewals lock 4 into record. At every beat the code checks free inputs and donors plus airborne cargo, terminal return, fixed held and moving units, renewal records and any extra transfer charges against the initial total.

One beat comprises the following steps.

1. Deliver units launched at the end of the preceding beat.
2. If a clock has progress below one, add $R_i/15$. A ready clock with at least one available pays, retains excess progress and increments its count. A blocked clock keeps its progress. In sixtieths the gain is $4R_i$.
3. When a donor holds 1.25 and the corresponding downstream input is still 0.75, advance that link's position cyclically by one. On completing $m_i$ positions send one unit for delivery next beat, provided the sender remains positive after any extra fee. In the baseline $m_i=32$. After launch the donor has 0.25, the position has wrapped to zero and there is no further accumulation. There is no reverse transfer in this example.

One interpretation of the position is a mode of an already circulating unit. Motion not involved in the count is common to the two histories. The position is a state variable, not an independently demonstrated property of a quantum. On the active interval only, the position fraction would increase by $k_i\ln(1.25/0.75)$ with $k_i=1/[m_i\ln(5/3)]$. The gate freezes when no shipment is eligible. This is **not** a general implementation of P1 across arbitrary balance histories. A persistent record of every denied transfer, motion phase, random seed or timestamp would change the state comparison.

### Exact propagation and loss of the visible distinction

The first clock gains 6/60 per beat until payment. It renews on beat 1 or 2, leaving progress 1/60 or 5/60. It thereafter gains 2/60 until blocked. Both reach 61/60 by beat 31. All later clocks reach ready progress 1 by beat 20 while their inputs hold 0.75. A shipment raises the receiving input to 1.75, allowing a renewal on that very beat. The input returns to 0.75. Progress restarts at zero and reaches one again after 20 beats.

If the early renewal date of clock $i$ is $t_i$, then $t_1=1$ and $t_{i+1}=t_i+m_i$. The late date is always $t_i+1$. This follows by induction because the donor opens on renewal, advances immediately, sends on its $m_i$th advance, and delivery takes one beat. All $m_i\ge32$ suffice. Thus repeatable unequal durations also transmit the one-beat distinction.

On beat $t_i+30$ all state variables in the code agree except for link $i$ at 31 versus 30. No unit is in flight. The verified fields include all progresses, renewal counts, individual inputs and donors, positions, flights and transfer expenses. Per-clock record, terminal return and held amounts follow from counts and fixed stocks. The final clock's progress is the only difference on beat $t_n+1$. The histories coincide in all tracked fields at $t_n+21$.

The program checks the induction dates and complete-state comparisons for lengths 2, 8, 32 and 128. For eight clocks we exchanged each link's two positions in separate counterfactual runs. The final dates reversed every time. Cutting a link suppressed all downstream renewals. Skipping both initial link samples made the two states identical by beat 31. Nonuniform durations (32, 44, 37, 39, 59, 32, 46) gave final dates 290 and 291 with fees 1/32, 1/8 and 7/32 per cargo launch. A fee of 1/4 prevents dispatch because the required positive remainder would be zero.

The one-use chain does not recycle clock inputs or donor stock. Each new stage comes with prepared resources. Nothing here supports an unbounded number of relays on a finite supply. If complete Markov states ever agree and subsequent inputs are identical, the future distributions agree. The clue survives because it has a physical carrier at every intermediate comparison. The final merger is a feature of a reduced and irreversible description.

### Noise and what a receiver could infer

Suppose each of $L$ links independently takes 32 or 33 beats, equiprobably and independently of the early/late input. A single observer knows the starting beat, has equal prior odds, and sees only the last renewal date. The two distributions are a binomial mass function and its unit shift. Their total variation distance is the maximum binomial mass because the probabilities rise and then fall. The best success probability is

$$
\frac12\left(1+2^{-L}\binom{L}{\lfloor L/2\rfloor}\right).
$$

The program sums the larger probability at each possible date using exact integer weights. This is access to an external timing reference. The isolated last clock has no demonstrated way to make that inference on its own. Holding the delay realization fixed between paired trials would always preserve the one-beat offset, a different question.

## 2. Repeating supply with less memory

Use the [earlier binary stock model](../whole_supply/METHODS.md) on the infinite nearest-neighbour cubic lattice. A place has either 0.5 or 1.5 free. At each fixed consuming site a three-beat round uses one whole cargo unit in two half-debit renewals whenever it starts full. Otherwise it uses none. Transport follows the three beats. A hole is a place missing the one movable unit. All sites start full. One match swaps a full and an empty slot. No transfer fee, reserve leakage or replenishment is included. Multiple consuming sites act simultaneously. A finite set $S$ of them produces at most $|S|t$ holes after $t$ rounds.

For an oriented adjacent edge $e=(i,j)$ let $s_t(e)$ be the post-consumption hole indicator at $j$ minus that at $i$. The target signed transfer is $s_t(e)/L$, equal to the P1 log ratio times $1/(L\ln 3)$. We require long-run agreement on each fixed link. There is no instantaneous fractional shipment. This section reuses $L$ for the transport coefficient denominator.

### Rule A. A single signed balance, faster rate

[simple.py](simple.py) · [log](simple.txt)

In dimension $d$ put $L=4d-1$. Start every balance at zero. Add $s_t$ at every round. A nonzero contrast proposes a shipment in its indicated direction when the updated balance in that direction is at least $L$. Take proposals in descending order of that balance, with fixed coordinate tie breaking. Accept whenever neither endpoint is already used. Subtract the signed $L$ from successful balances. Equivalently $d_e(t)=\sum_{\ell\le t}(s_\ell(e)-LJ_\ell(e))$ where $J$ is actual signed cargo. No remaining-journey weights or return-probability tables enter this decision. Resolving conflicting proposals can still take work beyond a single local comparison.

**Uniform discrepancy estimate.** Put $V_t=\sum_e |d_e(t)|^{16}$. Only edges with nonzero contrast change. Their number $N_t$ is at most $2d|S|t$. At an active edge write $u=s_t d_e(t-1)$ and let $a$ be 1 for a successful shipment and 0 otherwise. Expanding the sixteenth power gives

$$
(u+1-La)^{16}-u^{16}\le 16u^{15}(1-La)+C(1+|u|^{14}),
$$

with a fixed $C$ for the chosen dimension. Each accepted edge accounts for itself and at most $4d-2$ rejected proposals, all with no greater $u$. Proposed $u$ is at least $L-1$, and nonproposed $u$ is at most $L-2$. Summing the leading term gives at most $16N_t(L-2)^{15}$. By the power mean inequality,

$$
V_t\le V_{t-1}+C'\left(t+t^{1/8}V_{t-1}^{7/8}\right).
$$

It follows by induction that $V_t\le K t^9$: the extra term at step $t$ is at most $C'(1+K^{7/8})t^8$, absorbed by $K(t^9-(t-1)^9)$ for sufficiently large $K$. In particular the largest absolute cumulative discrepancy in cargo units is $O(t^{9/16})$. This is a growth bound, not a fixed storage guarantee. Section 3 shows it is small enough to fix the limiting rate in three dimensions.

At 512 rounds the isolated clock had 193 productive rounds, or 386 renewals. The maximum absolute integer balance observed was 15. A cap at 15 gave the same finite trace of counts with zero clipping, while a cap at 10 gave 184 productive rounds and 11,098 clipped updates. The theorem uses no cap. These short runs cannot establish an all-time cap.

### Rule B. Four bounded counters, slower rate

[finite.py](finite.py) · [log](finite.txt)

For each direction of a link keep an offer counter and an acceptance counter. Within a round each full site considers its empty neighbours. Add one to the offer counters on those directed links. If the largest reaches six, choose one largest, resolving ties deterministically, subtract six from that counter and offer a unit. Each empty recipient applies the same rule to its incoming offers using the acceptance counters. Only accepted offers move. Full and empty sets are disjoint and fixed during the decisions. At most one shipment touches each place. Comparison of the old values suffices to avoid storing an incremented intermediate value.

For one stage at a site, an opportunity is any active subset of its six ports. Ignore port names, sort the counters, and enumerate every nonempty subset at every reachable sorted state. Choosing a different tied maximum only permutes the resulting multiset. Empty subsets are identities. The exhaustive closure starting at zero has 6,188 sorted states and maximum counter 10. It includes arbitrary future active subsets, not just those seen in the simulations. By induction the closure covers every possible sequence at either stage. There is no wraparound in the enumeration.

For a directed link with $A$ opportunities, $B$ offers and $M$ moves, the two fields are $a=A-6B$ and $b=B-6M$. Therefore

$$
0\le A-36M=a+6b\le70.
$$

Subtracting opposite directions yields signed error at most $70/36$ cargo units for all times. This establishes the hypothesis of section 3 with $L=36$. The implementation packs four four-bit fields in one 16-bit word. The verified upper bound permits an alternate encoding in $11^4=14,641$ modes, or 14 bits. This is sufficient, not a lower bound on every protocol. Packing and unpacking are checked on all 65,536 words. The 512-round single-site run produced 61 productive rounds and 122 renewals.

**Physical interpretation.** A unit already circulating on an edge could carry this word if it had the corresponding accessible internal states. A possible schedule visits the supplying endpoint for the offer and the receiving endpoint for the decision, then communicates the decision to the supplier. Temporary offer signals, endpoint coordination, delays, clearing intermediate values and energy costs still need a mechanism. The rate below is per model round with the same three clock beats, not per second of such a physical implementation. The lower rate comes from the chosen two-stage coefficient, not an established price of finite memory. P7a specifies a candidate stock, not its number of readable modes.

## 3. Competition and the number of available directions

[crowd.py](crowd.py) · [log](crowd.txt)

### Finite sets of clocks on the cubic lattice

This derivation establishes the limiting rates for **both** deterministic algorithms without invoking the earlier controller. Write $h_t$ for holes after transport, $b_t$ for holes just before transport, and $y_t=b_t-h_{t-1}$ for the newly consumed units at the clocks. Let $m_T$ and $r_T$ be the averages of $b_t$ and $y_t$ respectively. Define $P$ to move to each neighbour with probability $1/L$ and stay with probability $1-6/L$. This matrix represents the target mixing operation. The deterministic algorithm never samples it.

Let $E_T$ be cumulative signed cargo minus target, divided by $T$, with edge divergence oriented to count net outward cargo as an increase of holes. Summing local balances and using $h_0=0$ gives

$$
(I-P)m_T=r_T-h_T/T+\operatorname{div} E_T.
$$

Apply $I+P+\cdots+P^{M-1}$, then move the last iterate to the right. To pass to a limit we must control both the growing hole region and the accumulated edge errors. Put $p_j(x)=P^j(0,x)$. In three dimensions

$$
\|p_j\|_\infty=O((1+j)^{-3/2}),\qquad
\|p_j(\cdot+e)-p_j\|_1=O((1+j)^{-1/2})
$$

for any unit coordinate vector $e$. For the first estimate, the Fourier multiplier $1-(4/L)\sum_i\sin^2(\theta_i/2)$ has absolute value strictly below one away from zero and is bounded by $\exp(-c|\theta|^2)$ nearby. Integrate the $j$th power of the absolute multiplier. For the second estimate, split each increment with probability $2/L$ into a fair choice of 0 or $e$, using the remaining probabilities for a separate residual increment. This is possible for $L=11,36$. Conditional on the number $k$ of such fair choices and the other steps, the distribution along $e$ is a shifted binomial. Its one-step difference has total absolute sum twice its maximum mass, $O((1+k)^{-1/2})$ by the central binomial estimate. The probability that $k$ is below half its mean is $O(1/j)$ by the variance bound. Averaging proves the estimate.

The three errors after summing the iterates have the following bounds, with constants allowed to depend on the fixed number of clocks.

- $P^M m_T$ is $O(T/M^{3/2})$ since the total mass of $m_T$ is at most $|S|T$.
- The contribution from $h_T/T$ is at most $M/T$ since $h_T$ is binary.
- Moving the discrete divergence onto the kernels bounds the third error by $O(\sqrt M\|E_T\|_\infty)$. Rule A gives $O(\sqrt M T^{-7/16})$, and rule B gives $O(\sqrt M/T)$.

Choose $M=\lfloor T^{3/4}\rfloor$. All three vanish. Along any convergent subsequence of the finite vector $r_T|_S$, let the limit be $r$. The sum of kernels converges at fixed offsets. Since $m_T(x)=1$ for each $x\in S$,

$$
\sum_{y\in S}G_L(x-y)r(y)=1,\qquad
G_L(z)=\sum_{j\ge0}p_j(z).
$$

This finite matrix is positive definite. Its quadratic form integrates the squared magnitude of a finite Fourier polynomial divided by $1-\widehat P$, which is positive almost everywhere and integrable in dimension three. A nonzero coefficient vector has positive squared norm under integration. Thus the solution is unique, and every subsequence has the same limit. The number of renewals per 100 nominal beats is $200r(x)/3$.

For computation, parity symmetry gives

$$
G_L(z)=L\int_{[0,1]^3}
\frac{\prod_{i=1}^3\cos(\pi z_i u_i)}
{4\sum_{i=1}^3\sin^2(\pi u_i/2)}\,du.
$$

The script evaluates this integral by splitting into three sectors according to the largest coordinate and cancelling the singularity via $(s,su,sv)$. Quadrature with 24 and 40 nodes per axis agrees within $10^{-9}$ on the computed rates. The neighbouring difference of the unscaled kernel is checked against $1/6$. For one home, $r(0)=1/(0.25273100986\ldots L)$. This gives the same rate at $L=11$ as the earlier randomized method. For a pair separated by $z$, each rate is $1/(G_L(0)+G_L(z))$ in productive rounds per round. A site surrounded by six consuming sites cannot receive a shipment because all six neighbours are already empty at every transport snapshot. In a side-three cube the centre pays twice at the start and never again.

The [previous dimension obstruction](../passing_memory/METHODS.md) extends directly to multiple fixed sinks in one and two dimensions. Every debit term is nonnegative, so a positive rate at even one fixed site would force an unbounded potential at that site. For a fixed finite number of clocks, the discrepancy proof for rule A works also at $L=4d-1$ in lower dimensions. Rule B uses two stages with $2d$ ports, checked by the same subset enumeration, giving $L=(2d)^2$. The obstruction concerns long-run average service. It does not preclude infinitely many renewals separated by increasing waits.

### A whole infinite array

This extension uses the [original independently refreshed random mutual priorities](../whole_supply/METHODS.md), not the finite-set deterministic proof. Place one consuming clock at each site of an infinite coordinate subspace of dimension $m$ in ambient dimension $d$. After each local consumption, swap the movable slots on the selected disjoint pairs. At a particular clock, a slot is fresh exactly if its backward path has not visited **any** consuming site at an earlier round. Project onto the $d-m$ coordinates perpendicular to the subspace. A prior visit is exactly a return of this projection to zero. Motion along the array counts as a stay, hence as a return if the projected position is zero.

The projected walk moves each signed transverse direction with probability $1/(4d-1)$ and otherwise stays. Its return sum diverges for $d-m\le2$ and converges for $d-m\ge3$ by the same Fourier integral. The escape probability is the reciprocal of that sum, with reciprocal infinity interpreted as zero. The earlier finite-window and covariance bounds give the same almost-sure fraction at each fixed clock: the truncated no-return indicators use disjoint input rounds when far enough apart, and the return tail in the transient case is $O(t^{-1/2})$ or smaller. Thus the threshold in this family is **three transverse dimensions**. An infinite line in a three-dimensional network has zero limiting rate per clock. A line in four dimensions has three transverse directions and gives about 17.59 renewals per 100 beats per clock. This is an idealization of regularly placed fixed sinks. It makes no claim about actual spacetime dimension, moving matter or general source distributions.

## 4. Reversible transmission, marks and engagement

[reverse.py](reverse.py) · [log](reverse.txt)

Represent the two distinguishable possibilities by orthogonal internal modes of one excitation. Index 15 successive positions as eight particle locations with seven intervening links. The forward step on two adjacent positions is $\cos\theta\,I-i\sin\theta\,X$ with $\theta=\pi/2$, acting identically on the internal alternatives. For degenerate modes it transfers the excitation without changing its number or free energy. Applying the negative angles in reverse order exactly recovers each tested input superposition. External control of the couplings is assumed and unpriced.

At the final position apply a rotation to a second two-state system conditional on one alternative. Its two possible marks have overlap $\cos a$. For equally likely alternatives the optimal marker guess is $(1+|\sin a|)/2$, obtained from the two eigenvalues of the difference of the mark projectors. Reversing only the transport gives visibility $|\cos a|$ at home. Reversing the marker interaction too restores full coherence for an isolated system. The checks include real and complex initial superpositions.

| Marker angle | Optimal guess | Visibility after reversing transport only |
|---|---:|---:|
| 0 | 50% | 100% |
| $\pi/6$ | 75% | 86.60% |
| $\pi/3$ | 93.30% | 50% |
| $\pi/2$ | 100% | 0% |

The reduced clock relay has distinct states at beat 245 and one common state at beat 246. An invertible closed update cannot do that. A reversible physical extension would have to preserve the distinction somewhere beyond the reported variables. The coherent model therefore tests a different claim from the funded clock ledger. It does not reverse a completed commitment or erase C3 record.

Under CO's candidate C8, an eligible contact also requires a broad final state, $|V|/(\hbar\Gamma)<1/4$, and a chain reaching $N$ through the system's own qualifying electromagnetic hand-ons. Drive-supplied steps are excluded. The script checks examples with illustrative $N=50$. Neither the 14 externally controlled transfers nor the 127 paid links establish a count of qualifying hand-ons. If an engagement is modeled as removal of the off-diagonal terms in the resolved basis, reversing transport cannot recover the lost relative phase from the resulting mixture. That update would be imposed by C8. We have not derived the threshold, the update, or microscopic irreversibility from ordinary passing.

## Reproduction

Run `sh verify.sh` here. Five programs rerun in a temporary directory and compare their logs. [The figure](figure.py) is regenerated and compared too. Tested with Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Last digits and SVG rendering may vary across versions. [Verification script](verify.sh) · [Plain-language summary](MOVING_CLUE.md)
