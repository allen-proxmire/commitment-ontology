# What must possibility do to sustain a relationship?

20 December 2026 · Commitment Ontology research note following [the flow and curvature tests](../flow_curvature/FLOW_CURVATURE.md) at `b34bfef`. All proposed rules below are experiments. The [technical appendix](../../TECHNICAL_APPENDIX.md), grades and falsifiers stay unchanged.

**The useful distinction is between keeping something moving and spending it permanently.** Two places can pass equal amounts in opposite directions. Both remain active while neither gains anything. A measurement of net flow alone cannot tell us whether the relationship is busy or idle.

The strongest test was to let the same stock that feeds relationships move. Two rules agreed perfectly at first. Once the stock settled, one lost all timing contrast between the regions. The other kept a difference because it retained a separate role for the clock. Both clock rates were supplied. Neither rule explains where the clocks came from.

![Sixteen-hop timing in two regions and distance errors with and without recalibration](comparison.svg)

## 1. What does maintenance cost?

[Budget calculation](feed.py) · [Output](feed.txt)

In units of one quantum, let $P$ be total possibility at a place, $F=NP$ its free share in the static comparison, $N=1-h$ the clock factor and $R$ the amount retained as record. Use $P_0=5$ for examples. The reference tick remains an input.

C7 already describes a relation as passage that lasts while fed. P7a counts a stock in motion. P1 gives a **difference** of flows, $J=\ln(F_i/F_j)$ in unit conductance. For any nonnegative $b$, opposite mean rates $b+\max(J,0)$ and $b+\max(-J,0)$ give exactly that difference. No value of $b$ follows. A finite feed and a return time would constrain it. If every transfer has an exactly matched reverse transfer on the same link, that part carries zero net current. A source still needs a way to receive a surplus.

### Reversible passage, record and replacement

- **Reversible one-for-one exchange.** The returning unit can be a different unit. A pair of equal counterflows leaves both amounts unchanged, with no compulsory new record under the passage reading. A moving reserve can remain occupied indefinitely in this idealization.
- **A small permanent cost per exchange.** If every maintenance act is a commitment with a positive retained share, its repayment needs a source. On a closed uniform degree-six web with shared feed, each place needs three units. Start with five. Charge an illustrative 0.01 per link renewal, split equally. There are three link equivalents per place. After 66 full rounds 3.02 remain. Round 67 would leave 2.99 and cannot be completed while keeping every link supplied. With mean renewal rate $(P/5)^2$ and $N=1$, integrating $\dot P=-3(0.01)(P/5)^2$ gives 111.11 reference ticks to the floor. This is a different clock for the same accounting. The cost is a trial value.
- **Return somewhere else.** Moving the refund from one place to another can take local balances from $(3,5)$ to $(2,6)$. The total survives. The first place cannot fund its three-unit share. Timing matters too if the return is delayed.
- **Return a record.** Identical units can trade labels within a given allocation. Counts $(1,0)$ and $(0,1)$ have the same total but answer “where did something happen?” differently. A swap of identical tokens preserving every local count has no measurable effect on those counts. Converting a retained record back to possibility reduces $R$ unless a new record replaces it. In a one-for-one replacement the count can stay constant, but that count alone cannot distinguish the replacement from inactivity. Whether anything else retains the history needs a rule. The current C3 keeps records and excludes their amount from $P$.

Between births, the candidate closed accounting gives $\Delta\sum P=-\Delta\sum R$. If each paid renewal costs at least $\epsilon>0$ and the active web requires at least $B$ units of $P$, there can be at most $(\sum P_{\rm initial}-B)/\epsilon$ such renewals on that fixed web. A positive cost at each event without a positive lower bound need not exhaust a finite stock. More generally it is the cumulative cost that matters. Births, changing links or a new release rule change this bound. A paid web can stop with possibility left. Neither complete exhaustion nor a return of everything follows. A universal reset would require a separate account of which distinctions survive the transition. No cosmological cycle is modeled here.

### Can existing flow protect the feed?

Repeat the seven-place fully connected core, one private leaf each, starting at free amounts 3.6 and 2. Equal splitting requires 3.5 per core place. If the leaf covers its entire spoke, three suffice. The 21 internal links make this latter bound exact under symmetry. For total export $y$ per core place set $a=3.6-N_c y$, $b=2+N_l y$. Integrate $dt=dy/\ln(a/b)$ to each floor. Internal currents vanish. These are continuous mean rates.

| Core and leaf clocks | Reach 3.5 | Reach 3 | Requested export at 3 | Reach 3 with throughput cap |
|---|---:|---:|---:|---:|
| 0.98, 0.99 | 0.186 | 1.975 | 0.141 | 2.367 |
| 0.99, 0.98 | 0.184 | 1.929 | 0.145 | 2.323 |
| 0.72, 0.40 | 0.248 | 2.100 | 0.251 | 2.935 |

For the cap, allow at most one net quantum at a successful meeting of the two ends, with rate $ab/25$ from section 2. Initially P1 requests 0.588 and the cap permits 0.288. Even that generous allowance only postpones failure. A strictly reciprocal exchange alone permits no net export. Stopping net export at the floor protects this example, but overrides a still positive P1 current. The last two cases favor the more engaged end throughout, so the stronger P4 sign does not repair this. P4 stays open.

Reserving a share within free passage changes what can be exported. Deducting it from every reading would also change clocks and static flux. At $P=5,N=0.8,d=6$, $F=4$. The original clock reads $4/5$. Subtract three before reading and it gives $1/5$, or $1/2$ after renormalizing the vacuum. Two places with $F=4$ and degrees six and two would acquire a current $\ln(1/3)$ instead of zero. A commitment that can temporarily borrow the feed needs a replacement or a rule for what happens to the relation while it waits.

## 2. Can local exchange give the required response to acceleration?

[Exchange and wave checks](exchange.py) · [Output](exchange.txt)

Try an extra rule. In one reference tick an end is ready with probability $f=F/P_0$ in the range $0\le f\le1$. Take the two ends independently. A meeting has probability $p=f_i f_j$. A passive marker advances one edge at a meeting. In a uniform patch with $P=P_0$, $f=N$ and the mean directional speed is $N^2$. For two ends ready 80% of the time this gives 64%, but shared timing could give anything from 60% to 80%. Independence is a substantive assumption. Having the feed continuously reserved could itself change readiness.

For a **separate coherent comparison**, replace waits by their mean delay $T=1/p$ per relation. Let a right and left pulse carry signed field $v=r+l$ and signed flux $q=Y(r-l)$. Here $Y$ is how much flux a unit traveling amplitude carries. The two directions acquire opposite phases $\pm\omega T$ across the link. To first order in frequency the transfer matrix has off-diagonal entries $i\omega T/Y$ and $i\omega TY$. Matching $v_x=q_t/A$, $q_x=M v_t$ gives

$$
A=Yp,\qquad M=Y/p,\qquad \sqrt{A/M}=p.
$$

The code extracts both coefficients from the finite-frequency matrix. Neither the construction nor the extraction uses a spatial stretch. This coherent comparison omits the spread of actual random waits. It assumes lossless propagation and continuity of both field and flux at a boundary.

| Closure at $N=0.8$ | $A$ | $M$ | Reflected field at entry from vacuum | Transmitted field |
|---|---:|---:|---:|---:|
| Same transported amount per completion per unit amplitude, $Y=p$ | 0.4096 | 1 | +0.2195 | 1.2195 |
| Same flux per amplitude, $Y=1$ | 0.64 | 1.5625 | 0 | 1 |
| Keep unit wave stiffness, $Y=1/p$ | 1 | 2.4414 | −0.2195 | 0.7805 |

The reflected amplitude is $(1-Y)/(1+Y)$. All three have speed 0.64 and conserve the incident flux of wave energy in the step test, $r_{\rm refl}^2+Yt_{\rm trans}^2=1$. Reflected **sign** distinguishes cases that intensity alone cannot separate. This is an independent prediction inside each closure. No microscopic scattering law yet selects one. P1's steady conductance and P7a's stiffness cannot simply be identified with the wave coefficient without an assumption.

**How far the match goes.** With unit wave stiffness, independent readiness and reference stock the calculated $M=N^{-4}$ equals $W^3/N$ on the shortcut $W=1/N$. The fixed-ratio case gives the optical pair $(N^2,N^{-2})$ on that same shortcut. The speed alone does not select gravity. The [previous static test](../flow_curvature/FLOW_CURVATURE.md) already found nonzero scalar curvature for the exponential shortcut in vacuum, where the tested static slice requires zero. Carrying that shortcut forward leaves this failure intact.

Against the stronger spherical benchmark $W=4/(1+N)^2$, at $N=0.8$ the required speed is 0.648, stiffness 0.98765 and $M=2.35210$. The independent model gives 0.640, 1 and 2.44141. The speed shortfall is exactly $N(1-N)^2/4$. A correlation of $(1-N)/4$ between equal Bernoulli readiness indicators would close just that speed gap. This is a requirement inferred from the answer. It supplies neither a cause of correlation nor the missing stiffness or tensor equations.

## 3. Does a ruler improve when more relationships span the same trip?

[Initial design](DESIGN.md) · [Webs](web.py) · [Output](web.txt) · [Frozen calibration](scale.py) · [Output](scale.txt)

Use the previous normalized heat overlap with the unweighted link Laplacian. Set physical smoothing parameter $s=1/4$ and spacing $1/m$ in a periodic box of side eight. With $H=\exp(-s m^2 L)$ the raw length is $\sqrt{-4s\ln[H_{ij}/\sqrt{H_{ii}H_{jj}}]}$. A Poisson expansion computes the half-time pulses and their inner products give $H$ on the probes. This is a geometric diagnostic. It does not time a physical signal.

Keep the same origin and six destinations at distances $1,1,1,\sqrt2,\sqrt3,2$. Start with one place per cell jittered up to 0.48 cell per axis. As a follow-up use random points thinned by rejecting any point with an earlier candidate within 0.72 cell, as in the earlier study. Insert the exact probes. Use either the union of six nearest neighbors or links mutually selected among eight nearest neighbors. The second controls degree. Coordinates are used to create and score the webs. The estimator sees adjacency and probe IDs, with the spacing and smoothing scale supplied.

Per family and spacing fit one multiplier by least squares on fractional errors from four independent calibration webs. Score twelve different webs, taking each web's RMS fractional error over all six destinations. All 192 irregular graphs across the two families, two link rules, three spacings and sixteen seeds were connected. Link rules on the same cloud share their points. Refinements are independent draws. The post-hoc final column keeps the coarse multiplier and changes only the prescribed spacing and web.

| Median error | 1/2 | 1/4 | 1/6 | Range at 1/6 | 1/6 with coarse multiplier |
|---|---:|---:|---:|---:|---:|
| Jittered, union | 17.7% | 10.8% | 6.1% | 3.4–10.2% | 10.7% |
| Jittered, mutual | 17.5% | 10.3% | 6.3% | 2.7–11.0% | 8.9% |
| Thinned, union | 17.5% | 9.4% | 5.1% | 3.3–16.7% | 18.7% |
| Thinned, mutual | 15.6% | 9.0% | 4.8% | 2.8–24.2% | 20.4% |

On a regular cube with no fitted multiplier the errors are 8.63%, 2.02% and 0.88%. On irregular webs calibrated distances usually improve. On thinned webs the absolute scale drifts enough to reverse the trend. The thinned mutual multiplier moves from 0.924 to 1.168. A scale correction supplied independently at each resolution is doing real work. Nothing here establishes an emergent three-dimensional world, convergence, or a rule generating the web. The degree-capped webs can cover half-links at $F=5$ and at $F=4$. The unconstrained union need not.

## 4. Can the same activity explain timing, causality and survival?

[Coupled ring](coupled.py) · [Output](coupled.txt) · [Front and cubic checks](exchange.txt)

Put 64 places on a ring. Half have imposed $N=0.8$, half $N=1$. Start with five units everywhere. Use $P_i(t+1)=P_i(t)+J_{i-1,i}-J_{i,i+1}$, with the P1 log ratio evaluated at the start of each tick. Check conservation, eligibility and the mean throughput cap. Move a passive marker across sixteen interior links in each half, at most once a tick. Evolve the entire arrival probability distribution. This is a comparison of mean stock and a timing probe. It omits integer joint schedules, field backreaction and a detector.

| Mean crossing times in reference ticks | Slower clock | Faster clock |
|---|---:|---:|
| Stocks maintained at five, both rules | 25 | 16 |
| Two free shares, launch at tick 100 | 24.495 | 16.343 |
| Two free shares, launch at tick 1,000 | 20.945 | 19.485 |
| Two free shares, launch at tick 10,000 | 20.25 | 20.25 |
| One clock and one free share, launch at tick 10,000 | 22.5 | 18 |

In the forced case external compensation keeps $P$ constant. In the closed ring the equilibrium free amount is $320/\sum_i(1/N_i)=40/9$ everywhere. Total $P$ differs across regions. Any rate based only on the two free amounts and identical bare links now loses the contrast. This conclusion holds for any such rate function, independently of the product guess.

The last row is a post-hoc control. One end initiates at its clock rate and the other accepts according to its free share. Average the roles to give $(N_i f_j+N_j f_i)/2$. In a uniform patch this is $Nf$, which equals the P7a weak speed when $W=1/f$. It preserves equal **local** elapsed times, $0.8(22.5)=1(18)=18$, when the free amounts equalize. If the clock is itself defined solely by $F/P_0$, the distinction disappears. The test deliberately holds $N$ independent during relaxation. Establishing whether the clock and the receiving share are distinct physical constraints is now a sharper question than fitting the speed. Extending the reference-stock clock identification outside its original conditions is unresolved.

**Front versus average.** At $p=0.64$ eight hops average 12.5 ticks. The first possible arrival at tick eight has probability $0.64^8=0.02815$. No path gets there by tick four, unlike the earlier two-substep stencil. There is still early support relative to the slower mean. After 64 hops the mean is 100 ticks and the standard deviation is 7.5. No sharp front at the inferred slower speed follows. These are marker probabilities, not detector records.

**Three directions.** Equal lossless lines on a cubic web with a single continuous field and sum of outward fluxes zero give $\cos(\omega T)=(\cos k_x+\cos k_y+\cos k_z)/3$ by summing the endpoint currents proportional to $v_j-v_i\cos(\omega T)$. The long-wave speed is $p/\sqrt3$, only 0.57735 even in vacuum. In fact one nearest-axis hop per tick bounds the diagonal speed by $1/\sqrt3$ in these units. An isotropic speed of one in those same units is impossible under that support rule. The directional calculation in section 2 is a line result. Changing the allowed moves or time calibration would need independent justification.

**Decision.** Keep reversible maintenance as the simplest comparison. Treat a permanent cost, a changing membership of the web, and record release as distinct experiments. There is no single successful rule yet. The next discriminating test is to run an actual local commitment clock while the stock relaxes, without supplying $N$ separately, and count successful handoffs and reflected phases from the same dynamics. In particular, determine whether an occupied relationship can lend its feed to a commitment and still transfer a signal during that commitment. That would address the common budget, the two clock readings and the missing wave response together.

## Reproduce

Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From this directory run the following commands. The last calculation uses the preceding text outputs.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in feed exchange web scale coupled; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure source](figure.py) · [Comparison](comparison.svg)
