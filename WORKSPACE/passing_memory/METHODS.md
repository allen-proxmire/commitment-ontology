# Passing a timing clue and sustaining the flow

[Plain-language findings](PASSING_MEMORY.md) · [Previous whole-unit models](../whole_supply/METHODS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

## 1. Two active clocks

### Shared local stock

[receive.py](receive.py) · [log](receive.txt) · [figure](figure.py)

Index the central place by 0. Start it at 1.5 with four neighbours holding 0.5, 1.5, 1.5 and 1.5 respectively, indexed 0 to 3 in the input words. The central clock S starts at zero. A second clock B at that same place starts at 1/60. Both read the same free stock $F$ before any payment. Their additions in sixtieths are $40F$ and $4F$. An unfinished clock adds once. A ready one waits for a whole unit. Each successful renewal withdraws one, releases 0.5 from the previously held unit, adds 0.5 to record and subtracts 60 from progress. S has first priority in the baseline. Check the sum of free plus record against 6.5 on every beat. The constant held units cancel. There is no added recording apparatus or separately priced sensing mechanism.

After every third beat, each leaf chooses its only edge. The centre chooses one edge uniformly, equivalent to a fresh independent continuous priority per edge. The selected pair transfers one unit if its stocks differ by one. The input specifies the selected leaf, which may have nothing to offer. Here we examine five choices and stop after beat 16. The words (0,1,0,2,3) and (0,0,1,2,3) produce the earlier full/empty sequences 10101 and 10011, then a common refill. We label these histories A and B in the scripts. Both can occur under the same rule.

| Check | Sixth renewal on 15 | Sixth renewal on 14 |
|---|---:|---:|
| Receiver progress after 12, sixtieths | 41 | 41 |
| Receiver progress after 14 | 51 | 51 |
| Free immediately before payment on 15 | 1 | 0.5 |
| Receiver progress after 15 | 55 | 53 |
| S progress after 15 | 20 | 20 |
| Central stock after the fifth exchange | 1.5 | 1.5 |
| Receiver cumulative gain plus initial offset through 16 | 61 | 59 |
| Receiver renewals through 16 | 1 | 0 |

Every neighbour finishes beat 15 at 0.5. S has six renewals and B zero. The retained local state outside B's progress matches, including record amounts by place. Input histories and diagnostic logs are external to the state comparison. The model does not retain timestamps, supplier identities or a physical copy of the random choices. Actual environmental marks would weaken this isolation.

The difference survives reversing payment priority. Replacing only B's beat-15 sample by 0.5 makes both wait. Swapping that sample across histories reverses the decision. These controls change the receiver's input without changing the actual balance. For the indicated histories and the same response, initial offsets $0\le b<2/60$ give different beat-16 outcomes, since the cumulative gains excluding that offset are 60 and 58 sixtieths. This is a threshold effect. Outside this interval other starting points can give equal outcomes.

**Identification.** [channels.py](channels.py) · [log](channels.txt). Enumerate $4^5$ equally likely words. Condition on post-exchange stocks $(1.5,0.5,0.5,0.5,0.5)$, sender progress 20/60 and counts (6,0) after beat 15. The six-character inputs below include the stock at the start of beat 16.

| Full/empty input | Multiplicity | Sixth S renewal | B progress after 12 | B progress after 15 | B pays on 16 |
|---|---:|---:|---:|---:|---|
| 101011 | 12 | 15 | 41 | 55 | Yes |
| 100111 | 6 | 14 | 41 | 53 | No |
| 110011 | 24 | 15 | 39 | 53 | No |

Entries for B are in sixtieths. In these 42 cases, the renewal outcome conveys 0.07601 bits about the date, calculated from the two marginal entropies minus the joint entropy. The best single guess remains beat 15 for either outcome, with accuracy 36/42 both before and after learning B's response. Conditioning further on B's earlier progress being 41 reduces the comparison to the first two rows, in which B's response identifies the date exactly. This conditioning is extra information. We do not assume B can access such a selection criterion on its own.

### Distinct places and a delayed request

[remote.py](remote.py) · [log](remote.txt)

Move B to a separate site starting at 2.5. Keep three initial supply arms at S with 0.5, 1.5 and 1.5. Their four internal transport choices now use a three-edge star. Use words (0,1,0,2) and (0,0,1,2). The fourth link is a one-shot request to B. Its rule is an extra assumption. Before triggering, S adds $k\ln(2.5/F_S)$ after the clock settlement and before each star transfer. The 2.5 is previously known and verified unchanged at B while the request builds. At threshold one the request travels for a beat. The supplier debits one whole unit plus any fee after that next beat. The unit travels for two full beats before becoming available. The request itself has no assigned stock cost. No instantaneous remote stock update is read. S is at the same progress after beat 15 in both tests.

After beat 14 the two integrated log values before multiplying by $k$ are $6\ln 2.5+8\ln5$ and $5\ln 2.5+9\ln5$. Thus $0.052448300\ldots\le k<0.054426959\ldots$ approximately gives requests on 15 and 14, respectively. The exact endpoints are reciprocals of the larger and smaller sums. Take $k=0.053$. B starts at 3/85 and adds $2F_B/85$ per unfinished beat.

After beat 16, the sender's place holds 0.5, the three arms each hold 0.5, B holds 1.5 and one unit is in flight. S has progress 2/3 and six payments. B has made no payments. The two B progresses are 83/85 and 81/85. On beat 17 both add 3/85 before the earliest arrival, so only one renews. The two request scores, dispatch dates and flight ages differ. B's payment test uses only its own stock and progress. A request signal and prior knowledge of a stock are additional requirements compared with the co-located test.

Setting the beat-14 reading at S to 0.5 in both cases prevents both B renewals by 17. Setting it to 1 allows both. Sender-paid cargo fees of 1/8 and 1/4 at B still allow the original split. The fee is added to record. The ledger checks 7.5 total units on every beat. Across all 81 choices of star histories, 14 match the indicated post-16 stocks, S state and zero B renewals. Ten have a request on 14 and B still waiting after 17. Four have a request on 15 and B paid by 17. These numbers concern this request rule and these initial clocks.

## 2. A necessary condition for a positive rate

Use a fixed sink on $\mathbb Z^d$ with uniformly positive and bounded free stock $0<m\le F_t(x)\le M<\infty$ at transport snapshots. No other net sources or sinks. Any fixed location has bounded changes in stock and storage, including in-flight inventory if present. Take translation-invariant positive conductances $k_z=k_{-z}$ on a finite set of displacements spanning the lattice. The key condition on each fixed oriented edge is

$$
\frac1T\sum_{t=1}^T\left[J_t(x,x+z)-k_z\big(\ln F_t(x)-\ln F_t(x+z)\big)\right]\longrightarrow0.
$$

Here $J_t$ is signed whole cargo, with an edge counted once in each orientation using opposite signs. This allows deterministic errors that grow slower than time. It requires no independent choices, detailed timing schedule or two-level restriction. Exact conditional mean agreement with bounded transfers also suffices almost surely. The centered increments on each edge are orthogonal across time, giving variance $O(T)$ for the sum. Chebyshev on square times, summability and bounded increments between squares give convergence simultaneously on the countably many edges.

Suppose the mean debit at home has a positive subsequential limit $r$. By successive subsequences over the countably many places, obtain simultaneous limits $u(x)$ of time averages of $\ln(M/F_t(x))$. These are bounded and nonnegative. Sum local conservation over time, divide by $T$ and take the subsequence. Boundary-in-time terms vanish. With $K=\sum_z k_z$ and $P$ the lazy walk moving by $z$ with probability $k_z/(2K)$ and staying with probability 1/2, this gives

$$
(I-P)u=\frac{r}{2K}\mathbf1_0.
$$

Iterating and retaining the nonnegative remainder yields $u(0)\ge (r/2K)\sum_{j=0}^{n}P^j(0,0)$. The sum diverges in one and two dimensions. Indeed the Fourier multiplier $\phi(\theta)=1/2+\sum_z k_z\cos(z\cdot\theta)/(2K)$ lies in $[0,1]$. The normalized integral of $\phi^j$ selects precisely the paths of net displacement zero. Summing gives the integral of $1/(1-\phi)$. Near zero, $1-\phi$ is comparable to $|\theta|^2$ by the spanning and finite-range assumptions. The integral diverges for $d\le2$. This contradicts bounded $u(0)$. Therefore the mean debit tends to zero there. A fixed positive debit per renewal gives the same conclusion for the renewal rate. It leaves open infinitely many renewals separated by increasing waits.

**Sufficiency examples.** For a two-level lattice with the [previous three-beat grouping](../whole_supply/METHODS.md), each full round pays twice. Choose axis $i$ with probability $2a_i$, and either parity with equal chances. Match all pairs along that parity of the chosen axis. Leave all idle with the remaining probability. Refresh the choice independently each round. One step of a traced slot then moves in each signed direction $i$ with probability $a_i$. This example coordinates matches across the lattice. All cases below have $\sum_i a_i=3/11$. The mean edge coefficient is $a_i/\ln 3$. A previously unspent slot at home is precisely one whose backward path has avoided returning there up to the initial time. The [earlier no-return argument](../whole_supply/METHODS.md) applies, with a positive definite quadratic form near zero in place of the isotropic one. In three dimensions the productive fraction is

$$
q=\left[\int_{[0,1]^3}\frac{dy}{4\sum_i a_i\sin^2(\pi y_i/2)}\right]^{-1}.
$$

[routes.py](routes.py) · [log](routes.txt). Split the cube by largest coordinate and use $(r,ru,rv)$ in each sector after permutation. The Jacobian removes the singularity. The 48- and 80-node Gauss rules agree within $10^{-8}$ for the tested ratios. With $a_i=1/11$, $q\approx0.359706911$, matching the earlier local random model. This gives sufficiency in dimension three, not a proof of the dimension of physical space.

**Outside the class.** On a line alternately match all edges starting at even and odd left endpoints. Every slot label travels in its initial direction forever, one step per round. Thus the clock gets a fresh unit every round. At the edge $2\to1$, net inward transfers in 1,000 rounds equal 500 while the signed high-minus-low contrasts sum to one. The alternating stocks give a bounded contrast sum over any number of rounds, whereas the cargo count grows linearly. No fixed ratio coefficient can make the mean error vanish there. Time-directed routing can bypass the dimension obstruction by violating its flow assumption.

## 3. A deterministic construction at the same limiting rate

[balance.py](balance.py) · [log](balance.txt)

The following rule is designed to attain a positive rate under the preceding **time-averaged** criterion. It is a sufficiency example. It does not prove that the earlier simple transfer scores have this rate. No probabilities are sampled. We use a walk kernel to calculate deterministic weights.

### State and upper bound

Start uniformly at 1.5 on the infinite cubic lattice. Keep the earlier three-beat round, including the immobile 0.5 reserve. Each unspent cargo unit at home supports two half-unit debits. Elsewhere the free level is 0.5 or 1.5. Let $h_{t-1}$ be the indicator of slots missing their cargo just before round $t$, $Y_t=1-h_{t-1}(0)$ and $b_t=h_{t-1}+Y_t\mathbf1_0$ just before transport. A shipment swaps a hole and a unit. After the round there are $\sum_{s\le t}Y_s\le t$ holes. Only finitely many edges can carry cargo on a given round.

Orient an edge $e=(i,j)$ in the positive coordinate direction. Put $s_e=b_t(j)-b_t(i)$, so $s_e=1$ means a unit could go from $i$ to $j$. The target signed cargo is $s_e/11$, exactly the sampled log ratio divided by $11\ln3$. Define the cumulative difference $D_e(t)=\sum_{l\le t}(J_l(e)-s_e(l)/11)$. Write $P$ for the symmetric kernel with each of six moves weighted $1/11$ and staying weighted $5/11$. Define

$$
p_j(x)=P^j(x,0),\qquad H_t(x)=\sum_{j=0}^t p_j(x),\qquad
G_*=\sum_{j=0}^{\infty}p_j(0).
$$

Here $G_*$ is 11 times the integral called $G$ in the [preceding study](../whole_supply/METHODS.md). The Fourier argument there also gives $\sup_x p_j(x)=O((1+j)^{-3/2})$ by bounding the modulus of each Fourier coefficient by the integral of the absolute multiplier to power $j$.

If $D_e(T)/T\to0$ for each fixed edge, take any subsequential limit $r$ of the productive fraction, extracting average post-debit holes $m(x)$ along a further subsequence. The stock balance is $(I-P)m=r\mathbf1_0$, since $h_t-h_{t-1}$ averages to zero locally and transport would take $b_t$ to $Pb_t$ up to the edge errors. As $m\ge0$ and $m(0)=1$, iteration gives $1\ge rG_*$. This bounds every such limiting rate above by $1/G_*$.

### Rule

For $e$ starting at $i$, assign the positive weight $w_e=2^{-4\|i\|_1}$. Their sum $W$ is finite by three geometric series. Let $\lambda_t=C/\lceil\sqrt t\rceil$ for any fixed $C>0$. For a candidate matching at round $t$ evaluate

$$
\Phi_t=\langle H_t,h_t\rangle+\lambda_t\sum_e w_e D_e(t)^2.
$$

The first term penalizes holes able to affect home most strongly. The second penalizes deviation from the flow target. For each mismatched edge take the reduction in this score from shipping on that edge, relative to leaving it idle. Sort positive reductions from largest to smallest, breaking ties by coordinate and direction. Accept the edge if both endpoints remain unused. Each accepted move sends exactly one unit. The score reduction adds over disjoint edges. The program uses exact integer comparisons. The recurrence $H_t=\mathbf1_0+P H_{t-1}$ gives denominator $11^t$. It also checks the recurrence against a direct sum of path weights for the first ten kernels.

### Lower bound and control of edge errors

Each accepted edge can block at most ten others of no greater gain. The selected gain is therefore at least one eleventh of the sum of positive candidate gains. This is at least one eleventh of the sum of **all** gains. Compare with any random matching in which each edge is selected with probability $1/11$, for example the previous mutual-priority construction. Its expected total gain is exactly one eleventh of the signed sum. Thus the deterministic score is no greater than the comparison's conditional mean, starting from the same state. Randomness enters only this inequality.

In that comparison the mean next holes are $Pb_t$. Each edge difference increment has mean zero and magnitude at most one. Its expected square adds at most one to the previous squared difference. Using $P H_t=H_t-\mathbf1_0+p_{t+1}$ and $b_t(0)=1$ gives

$$
\langle H_t,Pb_t\rangle
=\langle H_{t-1},h_{t-1}\rangle
+\langle p_t,h_{t-1}\rangle+Y_t H_t(0)-1+\langle p_{t+1},b_t\rangle.
$$

The two new inner products with $p$ are $O(t^{-1/2})$ because there are at most $t$ holes. The edge penalty increases in conditional mean by at most $\lambda_t W$ since its coefficient is decreasing. The deterministic comparison now yields

$$
0\le\Phi_T\le G_*\sum_{t=1}^{T}Y_t-T+O(\sqrt T).
$$

Hence the limiting inferior productive fraction is at least $1/G_*$. Also $\Phi_T=O(T)$, so on every fixed edge $|D_e(T)|=O_e(T^{3/4})$. This justifies the vanishing mean errors required in the upper bound. Together they force the limit $1/G_*\approx0.359706911$, or $2/(3G_*)\approx0.239804607$ renewals per nominal beat.

**Implementation limits.** The proof presumes an infinite initial stock in total, lossless whole cargo, exact arithmetic, a distinguished home, time-dependent weights, cumulative signed information at every relevant edge and enough time to settle competing proposals. No physical implementation costs are priced. The proof controls each fixed edge asymptotically. It does not give a uniform bound over the growing region or exact instantaneous P1 transport. The first 96 rounds produced 55 productive rounds at $C=64$ and 44 at $C=1024$. These short runs verify ledgers and the greedy bound at every step. They do not estimate the limiting rate accurately.

## 4. What a phase difference can and cannot convey

[channels.py](channels.py) · [log](channels.txt)

The shared receiver's progress difference is $2/60$. As an additional, explicitly chosen coupling let a balanced two-mode probe acquire a relative angle difference $\theta=\alpha/30$ in radians. Neither the balanced probe nor $\alpha$ follows from the clock ledger. A change of global phase would reveal nothing.

For two equally likely prepared histories use the states $(1,1)/\sqrt2$ and $(1,e^{i\theta})/\sqrt2$. Their overlap magnitude is $|\cos(\theta/2)|$. Diagonalizing the difference of their projectors gives eigenvalues $\pm|\sin(\theta/2)|$. Maximizing the correct binary decision probability selects its positive eigenspace, giving $(1+|\sin(\theta/2)|)/2$. At $\alpha=1$ this is 50.8333%. At the same coupling, a suitable common bias phase and a balanced recombination give output probabilities 0.508333 and 0.491667. An initial equal incoherent mixture stays at one half in each experiment. Randomly mixing diagonal phase shifts also preserves diagonality. This rules out creation of coherence by this restricted mechanism.

This is distinct from interference **between histories**. In an ideal balanced comparison of two histories with retained marks $m_0,m_1$, the output probability is $\|m_0+e^{i\varphi}m_1\|^2/4$. Identical marks allow full visibility, orthogonal marks give none. Perfectly distinguishable later renewal answers for the two prepared histories cannot be produced by processing the nearly identical phase-only states alone. A clock retaining exact accumulated progress has additional structure, and a physical mechanism would have to account for it. No inference is made that a C8 electromagnetic chain has occurred or that an unresolved individual outcome can be read before engagement.

## Replay

Run `sh verify.sh` in this directory with assertions enabled. It regenerates the five calculation logs and the timing illustration in a temporary directory. Tested with Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Last digits or figure formatting may vary by environment. [Verification script](verify.sh) · [Figure](receiver.svg) · [Return to the findings](PASSING_MEMORY.md)
