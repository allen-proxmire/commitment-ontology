# How the starting trace was tested

[Plain-language results](START_TRACE.md) · [Previous methods](../circulation/METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

All results concern conditional models. The first two experiments use a half-unit debit per renewal and fixed travel rules. The clock and energy experiments are separate. A score is the fraction of correct answers about two possible classical histories with equal prior weights. Repeated observations on one run are correlated. Neither the timing rules nor the new switch are derived from CO.

## 1. Exact census with immediate replacement

[Code](origin.cpp) · [Counts](origin.txt) · [Exchange map](../circulation/census.cpp)

Repeat the previous two-route census. Enumerate $114^2\times108\times2\times3=8,421,408$ starts per initial shared level, covering A, C and B progress, source order and carrier position. Use steady travel. Hide the observation number uniformly over 429 to 512. The code combines histories with identical states and keeps their multiplicities. For each observation class, a best score sums the larger of the two truth counts, then divides the sum by the total count. The 1,414,796,544 weighted observations in the main case are exact for this ensemble.

Let H mean a high shared start (1.75 versus 1.25), R mean 0.75 left after drawing (versus 0.25), D mean the two small pools differ, J mean same-beat handover to the common pool on arrival. Each draw adds half to just one donor, whose other changes are whole units. For equal initial donors, D is the parity of the draw count n. Each preceding B payment has returned half before the next draw. Consequently, in units of one,

$$
Q=Q_0-n+(n-1)/2+\text{integer},\qquad
D_A+D_C=D_{A0}+D_{C0}+n/2+\text{integer}.
$$

Thus $H=(R=D)$ and the guess for C having gone first is $J=D$. This second rule is scored against the actual first draw. It can fail when the opening winner repeats. The table uses after-draw stock, before B hands anything back. The full-boundary comparison uses the seven entries of the prior exchange map after handover plus J, excluding logs, reserve, record and counts.

Control 1 keeps initial shared plus donor stock at 2.75. Low uses two 0.75 donors. High uses a 0.25 and a 0.75 in either order. Double the weight of low for balance. Control 2 mixes both donors independently and equally over 0.25 and 0.75. Because reserve service here is instantaneous, flipping an initial donor only flips its later balance. Both controls give 50% for H from R and D, 51.40% for H from the full boundary and 52.60% for first winner from the full boundary. This bound applies only to that boundary and ensemble.

## 2. One lane for deliveries and reserve service

[Lane](lane.cpp) · [Traffic](lane.txt) · [Phase test](phase.cpp) · [Phase results](phase.txt)

Use integer quarters throughout. Initial stock is 5 or 7 in common, 3 at B, 1 or 3 per donor and 128 whole units in reserve. The three-position return carrier is a fixed background stock, omitted on both sides of the conservation check. The optional two-position circuit reserves four extra quarters, explicitly counted. Its position has no influence on the lane. Each step checks all available, held, in-flight, switch and reserve stock plus irreversible record against the initial sum.

1. Deliver a due unit. On delivery to B take readings before increasing B's progress or paying. At time zero only the source and dispatch steps operate.
2. Advance the three-position circuit if B has less than one whole unit. Increase B's progress by its stock in quarters if below 108. If ready and funded, subtract 108 progress and four quarters. Add two quarters each to record and the local return buffer. Flip the optional switch. At circuit position zero return the buffer to common stock.
3. Visit A and C in the chosen order. Apply the same accumulation and payment test with threshold 114 and the shared balance. Each payment gives two quarters to record, two to that source's donor and creates one delivery order. Readiness freezes progress until funded. Excess progress is retained.
4. If the lane is empty choose the first eligible request cyclically, beginning after the last grant. The five ports are A delivery, C delivery, common refill, A refill and C refill. Sample the initial pointer. A donor with an order ships if funded and requests reserve stock otherwise. Debit at dispatch. Shipping to B takes 33 or 34 beats by source. A reserve trip takes the indicated whole delay and, in noise tests, may take one extra beat. No simultaneous shipments. The moving half returns use the separate collection circuit.
5. In the early policy the common pool requests stock below one. In the credit policy include buffered halves and half per outstanding order or delivered unit waiting at B in the threshold calculation. This requires knowledge of pending obligations at the scheduler. Only actual stock can be spent. The rule can require coordination beyond B's own readings. Stop when the reserve and lane are empty, B and common are below one, all buffered halves are released and no funded order can ship.

At a B arrival let S count source payments, P earlier B payments, U the number of held halves and L the outstanding deliveries including units present at B. The code verifies $L=S-P$. Let R now indicate a fractional common balance of 0.75 and D indicate mismatched donor fractions. Write M for initial donor mismatch. Then

$$
R=H\oplus((P-U)\bmod2),\qquad D=M\oplus(S\bmod2),
$$

$$
R\oplus D\oplus(L\bmod2)\oplus(U\bmod2)=H\oplus M.
$$

Whole-unit traffic leaves this identity intact. This reconstructs one bit about the combined starting stock. It requires access to several places. In the matched-total control this bit is constant, so predicting it has no evidential value.

### What is observable at B?

[Opening gaps](gaps.cpp) · [Scores](gaps.txt) · [Four arrivals](opening.cpp) · [Scores](opening.txt) · [Readiness](ready.cpp) · [Scores](ready.txt) · [Switch](wheel.cpp) · [Scores](wheel.txt) · [Arbitrary beats](local.cpp) · [Scores](local.txt)

Use fixed seeds, uniformly sampled integer phases and both the sampled source preparation and its clock-and-order reflection. Both starting levels and donor variants for one seed belong to the same training or test group. These are paired simulations, not independent samples of nature. Except in the phase scan, preparation 0 fixes both donors at 0.75, 1 uses the matched total, 2 crosses both independent donor levels. The lane log uses mixed 0 or 1 for fixed or crossed donors. The phase scan names its preparations, samples random donors when marked random and ties the matched orientation to the reflection. The other matched tests cross both orientations.

- The lane log counts switches from draw 2 to 3 onward, also the last eight transitions. Contested means at least two requests eligible at a dispatch. Multiple means L above one. Old and corrected guesses use the immediate-service rule and the identity above. Local symbols use B progress clipped at threshold, carrier position, whether stock exceeds 1.75 and the interarrival gap less 32 clipped at five. The first arrival uses gap code zero.
- At each delay the phase scan guesses high if the three-position carrier is at $2(\text{delay}+1)\bmod3$ immediately before B's payment step. This exploratory rule was inferred from example trajectories. Its failures are retained. A delivery date is unavailable to the rule.
- Learned scores use a lookup table, choosing the training majority for each observation and awarding half credit for unseen words and ties. Each policy and delay gets separate training. Gaps compares the opening sequence with six-gap windows lying in arrivals 33–96. Its mixed test uses 16,384 runs. Opening uses 4,096 new mixed test runs, with exact gaps or four readiness and position readings. Readiness means progress at least 108 before the high beat. For gaps x,y,z the fitted rule predicts high if $35\le z\le38$ or if $z\ge42$, $x\ge34$ and at least one of $x\ge49$, $z\ge50$, $y\ge42$ holds. Thresholds were chosen from the earlier eight-beat training data. Its perfect result in one new setting falls to 87.45% for seven-beat refills. The single threshold on z is reported for simplicity.
- Ready checks the fourth reading on another seed. Wheel tests one present reading, without gap, arrival number, phase of the three-position carrier or source label. A reserved unit starts on side 0 and moves to the other side on each payment, so the side is P modulo two. Guess high when readiness equals the side. In the main middle window this gives 100% for H, 50% for first C. Flipping the initial side complements every guess with no change in supply dynamics. Equal mixing of sides gives exactly 50%. We assume a fixed initialization and no further cost or feedback. This tests a possible local representation, not an autonomous mechanism to initialize or interpret it.
- Local samples every beat 2000–3999 before any incoming shipment is processed. With both donors high, the eight-beat credit rule gives 81.72% for H from B progress, position, stock and held returns, 89.48% including time since last delivery. With the small pools unknown those scores become 50.27% and 50.32%. These observations exclude the optional switch. Reading a pre-payment state at an arrival is different from sampling a random beat. Arrivals themselves already constitute causal contact in this model. The model does not implement C8 engagement or select a future outcome.

## 3. Waiting and clock progress

[Clock experiment](slow.cpp) · [Results](slow.txt)

Keep the [previous cubic network](../circulation/METHODS.md) and closed intermediate port. Run 256 paired histories per speed with stratified initial progress and identical transport priorities for isolated and exposed copies. Every round a saturated consumer empties its full slot. Neighbours rank edges by a shared random priority and exchange on mutual choice. Only holes need to move. The pitch separates coordinates up to 1024 rounds. The program checks the missing stock against both consumers' payments every round.

Use $F=0.5,1,1.5$, speed v at full supply, progress rate $vF/1.5$ while unblocked. At readiness spend one if possible and recover half. Count completed payments and separately earned progress $X=\text{payments}+x_{\rm end}-x_{\rm start}$. If Y is the corresponding exposed total, report $1-Y/X$. Integrating the potential progress rate and subtracting the part blocked at readiness reproduces earned progress. The two reported loss components divide the respective differences by isolated earned progress. The paired standard error uses residuals $Y_i-(Y/X)X_i$ across histories. It estimates sampling variation within this design. It excludes finite-duration and model effects. The slowest clock one step away gives 9.72% at 512 rounds and 9.36% at 1024. The reported slow-clock rates are progress estimates. Completed renewals alone can differ materially over short runs.

## 4. Which motion law follows?

[Energy calculation](bands.py) · [Results](bands.txt) · [Earlier contact model](../circulation/motion.py)

P1 specifies a candidate hop amount and a ratio law for net flow. P5 constrains free translations and mean direction. P7a treats the moving feed as a stock. P2 supplies a local energy bound, P6 a draw prescription for specified carriers, and C6 a particular step for matter. None of these statements alone identifies the returning unit with a free matter mode or fixes a kinetic band for that unit. A microscopic identification would impose additional constraints. In particular, ratio flow away from equilibrium has not been derived for either illustrative Hamiltonian below.

Keep the charged system, light mode and contact potential V of the earlier test. In its dimensionless units, set $x=1-\cos k$, $v=1/33$ and

$$
E_a(k)=f_a(x)=vx+a(x^2/2-2x^3/3+x^4/4).
$$

For $0\le a\le1$, $f'_a=v+ax(1-x)^2>0$. These even finite-range bands are translation invariant, have the same leading small-k coefficient and zero minimum, and obey $|dE/dk|\le v+4a/(3\sqrt3)<1$. At $k=\pi/2$ all have speed v and zero curvature, while $E=v+a/12$. The added terms allow hopping up to four sites. With nearest-neighbour real hopping alone, inversion symmetry and zero minimum at zero, the one-band law would reduce to the cosine case. Finite-range kinetic coupling is a modelling assumption, without a proof of a microscopic causal hop rule.

For channel energy $e=E-\epsilon_j$, evaluate the outgoing on-site resolvent by summing over the roots r of $f_a(r)=e$,

$$
g(e)=\sum_r\frac{1}{f'_a(r)\sqrt r\sqrt{r-2}}.
$$

Use principal roots and the outgoing upper boundary value for an open real root. Solve $\psi=(I-gV)^{-1}u$ for incident ground channel u and diagonal g. For each open channel with velocity $v_j$, the reflected amplitude is $b_j=-i(V\psi)_j/v_j$ and transmission is $u_j+b_j$. Multiply their summed squared magnitudes by $v_j/v$. Closed channels enter the solve. Check probability and energy balance, closed-channel quadrature, the earlier nearest-neighbour answer, removal of the contact or electromagnetic coupling and enlargement from 8 to 12 oscillator levels.

The first gap is 0.09139689. At $a=0$ the launch energy is 0.03030303. At $a=0.84$ it is 0.10030303, with excitation probability 0.13789739 and mean transfer 0.01266164. This is an energy-budget test of a coupled system, with no free-photon or engagement inference.

## Replay

Run **sh verify.sh** from this directory with the circulation and return_test siblings present. The runner builds temporary C++17 executables, compares nine logs, runs the Python scattering checks and reproduces [the diagram](timing.svg) from [its source](figure.py). Requires g++, Python, NumPy and SciPy. Last numerical digits can depend on the environment.
