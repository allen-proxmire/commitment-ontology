# Indefinite whole-unit service and temporary memory

[Findings in plain language](WHOLE_SUPPLY.md) · [Earlier models](../autonomous_supply/METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

## Scope and assumptions

Use a fixed central clock, one unit per cargo transfer and record debit $\delta=1/2$ on each renewal. The clock needs at least one unit of free stock, replaces its held unit and releases one half from the preceding one. An unfinished clock accumulates progress. A ready but unfunded clock holds progress unchanged until payment, then subtracts one. Compare stocks after local renewals. No new stock, release of old record, gravity calculation, moving sink, or free outside reservoir is invoked.

The [earlier smooth comparison](../autonomous_supply/METHODS.md) allowed fractional transfer. Here there are two separate ways of implementing whole shipments. Both add assumptions to P1. Model A uses its logarithm for a transfer priority and permits backlog. Model B realizes its conditional mean current exactly on the two stocks at transport instants. Neither result applies automatically to the previous unrestricted simultaneous rule. The first result concerns infinitely many renewals. The second concerns a strictly positive asymptotic rate. They do not establish a positive rate for the same deterministic rule.

## A. Deterministic, one beat per transfer opportunity

[whole.py](whole.py) · [log](whole.txt)

Consider an infinite connected locally finite simple graph. Each vertex starts at 3.5, every edge score at zero. Each beat, deliver previous shipments before checking the clock. At home add $F/(1+F)$ to unfinished progress and test payment. Then add $k\log(F_u/F_v)$ to the score oriented from $u$ to $v$, using one snapshot, $k>0$. Opposite orientations have opposite scores. An edge is eligible in direction $u\to v$ when its score reaches at least one, $F_u>F_v$ and $F_u>1$. In descending score order, breaking ties by a fixed edge order, take eligible edges whose endpoints are both unused this beat. Send one unit per selected edge and subtract one from that oriented score. Unserved scores are retained. At finite times only a finite region can have changed, so the ordering is well defined. Implementing this greedy ordering in a physical distributed system could itself take time.

**Claim.** This clock cannot stop renewing permanently.

**Proof.** Suppose there is a final renewal, counting the possibility of zero renewals. Every site stays at or above 0.5. Progress at home therefore becomes ready after finitely many beats. On every subsequent check the home stock must be below one or a renewal occurs. Since it lies on the half-unit grid, it is necessarily 0.5. From then on this place cannot send or receive. All other stocks are 0.5 plus a nonnegative integer because off-centre moves are whole units.

Take a permanently frozen site $v$ of stock 0.5 and a neighbour $u$. If $F_u$ reaches at least 1.5 infinitely often, the score from $u$ to $v$ grows without bound. There is no reverse movement, and every such occasion adds at least $k\ln3$. Eventually this edge is eligible on every such occasion.

Since $v$ is unused, a skipped eligible edge requires that $u$ already participated elsewhere. Each competing outward score from $u$ gains no more per step than the score toward $v$, whose stock is minimal. Every time a competing outward edge wins it loses one in that comparison. A reverse dispatch leaves its outward score at most zero, so it cannot restore a lead once the score toward $v$ exceeds one. There are finitely many incident edges. Thus $u$ can make only finitely many competing outward shipments after that point. It also cannot receive forever without sending. All stocks are bounded after freezing because each later transfer crosses an integer gap of at least one and cannot raise the current maximum. This contradicts infinitely many skipped opportunities. Every neighbour must therefore eventually freeze at 0.5. Apply this argument along every finite path.

To finish on an infinite graph, frozen propagation alone is insufficient. After the home has frozen, consider the total positive shortage

$$
D(t)=\sum_x (3.5-F_x(t))_+,
$$

evaluated with shipments delivered. It is finite at each finite time. A transfer from $a$ to $b$ with $a\ge b+1$ sends the pair to $(a-1,b+1)$. These values lie between $a$ and $b$ with unchanged sum, so convexity of the positive shortage makes the pair's total shortage nonincreasing. Selected pairs are disjoint. Thus $D$ cannot grow any more. But for every integer $m$, some finite time would have $m$ frozen sites, requiring $D\ge3m$. This contradiction proves the claim.

The same proof on a finite connected graph forces complete exhaustion down to 0.5 per site. Unlimited waiting times are not excluded by the infinite result. The proof would also work with other clock gains bounded below away from zero on the allowed stocks.

**Control.** For the original unrestricted comparison we retained its signed priority, no richer-now requirement and many incident moves per tick. We reproduced the previous one-substep results of 134, 378 and 403 renewals in 600 beats on 125 sites in a line, an 11 by 11 sheet and a 5 by 5 by 5 cube. With the new rule we got 134, 384 and 413. In the finite cube the new rule exhausts all 750 renewals by beat 2,149. The exact argument uses exact comparisons. The finite checks use a threshold tolerance of $10^{-12}$ for transfers and $10^{-10}$ for clock readiness.

Two simultaneous arrivals can send $(3.5,2.5,3.5)$ to $(2.5,4.5,2.5)$, increasing positive shortage from one to two. This shows why the proof cannot simply be applied to unrestricted arrivals. It does not show the old clock must stop.

## B. Local random matching with strictly positive long-run service

[rate.py](rate.py) · [log](rate.txt) · [independent forward simulation](simulate.cpp) · [log](simulate.txt)

Use the infinite nearest-neighbour lattice $\mathbb Z^d$. Initially every site has 1.5 units free. The 0.5 floor is immobile. One full cargo unit sits above the floor. There are three nominal clock beats per round, then one transport step. Take the progress addition to be $F/1.5$ for this model, a fixed-reference sensitivity test. A full home pays once on its first beat and has stock 1. At that level two additions of $2/3$ suffice for a second payment. There is then only 0.5 left. A site initially at 0.5 can make no payment. Every full round therefore gives exactly two renewals, every empty round zero, regardless of incoming progress. For the earlier proxy $F/(1+F)$ the same counting works with four beats, two at gain 0.6 and two at gain 0.5 at most. We do not infer a transport cadence from CO.

Give each undirected edge an independent continuous random priority, refreshed every round. Each site chooses its lowest incident priority. Use a link only if both endpoints chose it. A selected high-low pair transfers one unit to the low side. A like pair makes no net move. This is a matching decided by neighbouring comparisons alone. A particular edge is selected when its priority is lowest among $4d-1$ edges. For $F_i,F_j$ in $\{0.5,1.5\}$ the conditional signed mean transfer per round is

$$
\mathbb E[J_{ij}\mid F]=\frac{\ln(F_i/F_j)}{(4d-1)\ln 3}.
$$

The effective conductance depends on dimension. Only the two levels occur at transport time. The half-return at stock 1 is internal to the three-beat block. Transport during that intermediate state is outside this model.

### Why the clock keeps finding supply

For analysis, attach one imaginary label to each site's movable slot and transpose the labels of every selected pair, even if both slots have the same occupancy. A label is spent at its first visit to home at the start of a round. The labels are a counting device. No physical packet needs to carry a name or an extra bit.

Let $Y_t$ be one when round $t$ begins with an unspent label at home, with $Y_0=1$. Trace the slot at home backwards through $t$ independent matchings. At each step the label moves to each specific neighbour with probability $1/(4d-1)$ or stays with the remaining probability. The increments are independent in this one backwards path. The slot is unspent exactly when this path never revisits home in its first $t$ steps. A stay on the first step counts as a return. Thus $\mathbb E Y_t=q_t$, the no-return probability through time $t$. Different $Y_t$ are generally dependent.

Let $p_j$ be the probability of being at the origin at step $j$ for this walk. Splitting at the last visit gives

$$
1=\sum_{j=0}^t p_j q_{t-j}.
$$

The limit $q$ exists by monotonicity. For summable $p_j$ this identity gives $q=1/\sum p_j$ by taking the limit. For divergent sum it forces $q=0$ by first keeping any finite number of terms.

The single-step Fourier multiplier on $[-1,1]^d$ is

$$
\phi(y)=1-\frac{4}{4d-1}\sum_i\sin^2(\pi y_i/2).
$$

Averaging its $j$th power over the cube selects precisely the paths of net displacement zero by integration of the nonconstant Fourier modes. Summing first with a factor $\rho^j$ and letting $\rho$ rise to one gives the integral of $1/(1-\phi)$. On the nonnegative part of $\phi$ this follows by monotone convergence. On the negative part the integrands are bounded. The singularity near zero is proportional to $1/|y|^2$, integrable in three dimensions and divergent in one and two.

In three dimensions use evenness to obtain

$$
G=\int_{[0,1]^3}\frac{dy}{4\sum_i\sin^2(\pi y_i/2)},\qquad q=\frac{1}{11G}.
$$

This is the same integral bounded by the earlier [integer certificate](../autonomous_supply/green.js). We reran the certificate, obtaining $G\le0.309183780<0.31$, so $q>0.293$. For a sharper numerical estimate split the cube by its largest coordinate, using $(r,ru,rv)$ in one sector. The Jacobian cancels the quadratic singularity. Gauss–Legendre quadrature with 16, 32 and 64 nodes per direction gives $G\approx0.25273100986$ and $q\approx0.35970691115$. These decimals are estimates. The certificate alone suffices for positivity.

### From an expectation to a single long run

Extend the independent matching sequence to negative rounds for analysis only. Define $Y_t^{(m)}$ by inspecting just the last $m$ backward steps, and $Y_t^{(\infty)}$ by inspecting all of them. For $t\ge m$,

$$
Y_t^{(\infty)}\le Y_t\le Y_t^{(m)}.
$$

For each fixed $m$, the upper sequence averages to $q_m$ almost surely by applying the independent strong law within each residue class modulo $m$. This already proves zero limiting fraction in dimensions one and two.

For the lower sequence in three dimensions, $p_j=O(j^{-3/2})$. Indeed, near zero $|\phi|^j\le e^{-c j|y|^2}$ for a positive constant $c$, and outside that neighbourhood $|\phi|$ is bounded strictly below one. Hence $q_m-q\le\sum_{j>m}p_j=O(m^{-1/2})$. Variables $Y_s^{(\infty)}$ and $Y_t^{(t-s)}$ depend on disjoint rounds for $s<t$. Replacing the second by $Y_t^{(\infty)}$ therefore gives a covariance bounded in absolute value by twice $q_{t-s}-q$. The variance of the average of the first $n$ lower variables is $O(n^{-1/2})$. Chebyshev's inequality on $n=j^4$ gives summable error probabilities at each fixed tolerance, yielding almost sure convergence there. Boundedness fills the gaps between successive fourth powers. The lower average thus tends to $q$. Taking $m$ to infinity in the upper bound proves the actual fraction tends to $q$ almost surely.

The rate is $2q$ renewals per round or $2q/3\approx0.239805$ per beat for the linear clock. The four-beat comparison gives $q/2$ per beat. Arbitrarily long empty strings occur almost surely. For each fixed length, blocks with no selected edge at home have positive probability and disjoint trials are independent. Following the first home consumption, such a block gives that many empty starts. Positive average service supplies no maximum delay.

### Numerical checks

The finite calculation counts the $2n$-step ordinary walk returns by choosing counts $a_i$ of positive steps in each direction with matching negatives. Its return probability is $\binom{2n}{n}\sum_{\sum a_i=n}\binom{n}{a_1,\ldots,a_d}^2/(2d)^{2n}$. Mix over the binomial number of moves with probability $2d/(4d-1)$ per step, then solve the last-visit identity for $q_t$. Expected renewals over $T$ rounds equal $2\sum_{t=0}^{T-1}q_t$.

The C++ check instead tracks only the finite set of empty slots. It generates a reproducible pseudorandom priority for each encountered edge from a common fresh round seed and a coordinate key. This approximates the independent priorities in the proof. The coordinate stride exceeds twice the horizon plus the space needed to check incident links. No outer source or reflecting boundary is used. A matched pair of empty slots simply swaps the two hole labels. Every step checks distinct holes and two renewals per hole. In 1,024 successive pseudorandom trials per dimension of 128 rounds, the three-dimensional simulation mean was 101.754 with estimated standard error 0.259, compared with 102.123 calculated. The 128-round mean includes an initial full centre and transient excess. It is separate from the long-run rate.

## C. What survives of the past?

[memory.py](memory.py) · [log](memory.txt) · [timing logic](trace.py) · [log](trace.txt)

**Earlier paid pair.** Reproduce [the previous two-site experiment](../autonomous_supply/pair.js) with left progress 0.05 or 0.88, right progress 0.125, free balances (4.5, 1.5), gains $F_L/5$ and $F_R/20$, link coefficient 0.5, fee 1/8 per shipment and debit 1/2 per renewal. Balances and progress are rational. Reconstruct link scores as half the logarithm of the exact product of observed ratios minus cumulative signed shipments, using 45-digit decimal evaluation and checking distance from the decision threshold.

Right progress first differs at beat 3, is 0.90 versus 0.85 on beat 7, and remains different through beat 30. From beat 19 on the same stocks of 0.75 on both sides preclude further payments. On beats 27 and 31 respectively the receiver reaches exactly one unit of progress and waits. At beat 31 the two right progresses and counts agree. No subsequent shipment can occur because the score increments are zero and neither side has a whole unit. Left progress is 1.10 versus 1.105. The scores remain different. The traces through beat 128 check the stationary waiting outcome. This is loss of a distinction in the receiver's progress, not erasure of all history.

**Capacity of a single progress reading.** Start from zero, give six samples at either 1.5 or 2.5 and a seventh at 2.5. This is an input test with common sampling times, no upstream mechanism inferred. The gain $F/20$ leaves all 64 strings short of payment. If $j$ earlier samples were high, progress is $(23+2j)/40$. The multiplicities are 1, 6, 15, 20, 15, 6, 1. A perfect progress observation under uniform independent inputs gives 2.33336 bits about the string. Here a bit measures reduction in uncertainty, not a literal storage component. The first subsequent renewal date alone gives 1.76694 bits at continuing stock 1.5 and 1.12659 bits at 2.5. These are entropies of deterministic outputs with these input weights. Other gains, preparation distributions and precision limits change the results.

If both histories subsequently receive identical gains without stalls, the difference of progress modulo one persists indefinitely by addition. This says nothing about how accurately it can be read. When a ready clock stalls, order matters. A clock initially ready, given 0.75 then 2.5, ends at progress zero. In reverse order it ends at 3/80. Both paid once. There is no universal memory lifetime in these tests.

**Memory within B.** In thirds of a tick the empty round leaves progress 3. From the chosen initial zero, a full round leaves 1. After a preceding empty round it pays on beats 1 and 3. After a preceding full round it pays on beats 1 and 2. Exhaustively checking all 1,024 binary input strings of length ten verifies this reachable-state rule. The enumeration does not assign equal probabilities to strings in the physical network. An initial progress of two thirds would produce another reachable class. The [figure](timing.svg) compares the local inputs 10101 and 10011 with 1 for a full round. Both have six payments, the same final free stock before transport and the same final progress. The last payment differs by one beat. There is no detector, copy, branch resolution or C8 event modeled in this test.

## D. Supporting a link and paying a cost

[feed.py](feed.py) · [log](feed.txt)

A separate bookkeeping example reserves one moving unit per undirected link. In a closed side-five cube, 125 sites start with 187.5 free in total and 300 links have a separate 300 units committed to continued motion. Each link's unit swaps ends every round, independent of the availability of cargo. Check that reusable units plus unspent cargo, half-unit floors and newly recorded stock sum to 487.5 every round. After 1,000 rounds this run had 300,000 crossings, 9,485 cargo moves, 244 renewals and 3 cargo units left. Turning the shuttles, generating priorities, and recording choices have no assigned extra fee here. The stock does not implement the selection rule. The check demonstrates compatible accounting, not that the extra activity is physically free or that each link needs exactly one unit.

**Fee for remaining active.** Suppose every edge permanently consumes $\epsilon>0$ per round, paid at its endpoints, even when cargo is absent. In a closed $n$-site, $m$-edge graph starting with at most $S$ spendable per site, the number of rounds of full operation is at most $nS/(m\epsilon)$. On the infinite cubic lattice take a cube of side $L$. It has $3(L-1)L^2$ internal edges. If all operate for $T$ rounds, their payments must come from sites within $T$ hops, assuming at most one hop of transport per round. Thus

$$
3(L-1)L^2 T\epsilon\le S(L+2T)^3.
$$

For fixed $T$ let $L$ grow. Then $T\le S/(3\epsilon)$. For $S=1.5$ and $\epsilon=1/64$ this is 32 rounds, even ignoring clock costs and allowing spending of the half-unit reserve. Only the full continuously active web has this bound. A sparse or intermittent web may behave differently.

**Fee on cargo only.** The [previous weighted bound](../autonomous_supply/METHODS.md) gives $N\le (S/\delta)(1+2/c)^3$ central renewals if each hop costs its sender $1+c$ for one delivered. A positive time cost on every link, a cost on delivered cargo, and an up-front reusable stock are different hypotheses. CO's P7a motivates a maintained stock. Neither positive fee was derived from it.

## E. Timing uncertainty

The first wait $K$ after the initial full round, in transport attempts through the first successful one, has $\Pr(K>j)=(5/11)^j$. Until the first arrival, the only empty slot is at home. Its six neighbours are full. Thus $\mathbb E K=11/6$ and $\operatorname{Var}(K)=55/36$. If the first attempt succeeds, one adjacent site has just been emptied and the next success probability becomes $5/11$. This is dependence between successive opportunities. The constant long-run rate in B coexists with random and correlated delays. This is classical uncertainty due to imposed random priorities. The model contains neither a coherent superposition nor a derivation of quantum statistics.

## Replay

Run `sh verify.sh` in this directory. It reruns all five Python calculations and the C++ simulation, compares six logs, and regenerates [the figure](figure.py) for comparison. Tested with Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8 and g++ 14.2.0 with C++17. Last digits and SVG metadata may vary across versions. The prior integral certificate can be run separately with `node ../autonomous_supply/green.js`. [Verification script](verify.sh) · [Return to findings](WHOLE_SUPPLY.md)
