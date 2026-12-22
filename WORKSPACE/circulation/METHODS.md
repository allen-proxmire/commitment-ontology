# Return visits, repeated draws, waiting losses and kinetic energy

[Plain report](CIRCULATION.md) · [Prior calculation](../return_memory/METHODS.md) · [CO appendix](../../TECHNICAL_APPENDIX.md)

These are separate conditional models. The ledger follows the earlier C1-inspired renewal rule with a half-unit record debit for illustration. All source-identification scores refer to known alternative classical preparations, equal first-winner priors unless conditioned, and the best decision using the indicated observation. No source label is carried in a shipment. No selected C10 outcome before engagement is inferred.

## 1. Circulation without a progress-sensitive switch

[Visits](visits.py) · [Log](visits.txt)

Keep the earlier two-encounter setup. B starts with stock 0.75 and progress 2. Low beats add 3. A whole arrival raises stock to 1.75 and high beats add 7. A clock at or above 108 freezes its progress until it can take a unit. On payment subtract 108, return 0.5 locally and put 0.5 in record. The two ready source clocks have threshold 114. They draw from a shared 1.75. Their respective donors start at 0.75 and each can launch a unit after receiving a half return from its source.

Add a carrier on a closed path with $m$ positions. It advances one position per beat when the receiving point is unoccupied. It pauses on every high-stock beat including the payment beat. A locally released half becomes accessible to the common pool when the carrier is at position zero. This is a contact condition. The half stays local, and the moving unit is additional stock. The circuit and interruption are assumptions. P7a specifies a candidate moving stock. Net P1 flows do not specify the path, the number of visits per time or the loading protocol.

Let the launch phase be $p$. A at index 0 or C at index 1 goes first, with an independent zero or one stall on each trip. For first index $i$ and first stall $j$ there are $l=32+i+j$ empty beats before delivery. The lag to release is

$$
d=(-p-l)\bmod m.
$$

The three possible first remainders are 4, 0, 3. At $m=3,p=0$ the lags are 1, 0, 2 respectively. No progress is read to choose the lag. On the second trip the other source supplies the unit. The subsequent low interval has length $32+(1-i)+k+d$ with second stall $k$. Apply the same clock rule. Final remainders in order A00, A01, A10, A11, C00, C01, C10, C11 are 5, 1, 5, 1, 2, 5, 4, 0. Guess A at 1 or 5. The old predicate of first remainder 3 is equivalent to final 0 or 4. Each case agrees with the [previous full two-draw ledger](../return_test/feedback.py). The lag never exceeds two in this comparison.

Two controls establish what was added.

- If a route starts afresh on B's release and its future operation never depends on pre-release state, any lag independent of the first history mixes common-lag experiments. For the conditional channel with the other source next, all common lags give at most 6/8 identification. Four or more low delay beats saturate the relevant map. An unrevealed independent mixture cannot beat the maximum because a fixed decision's success is affine in mixture weights.
- Without the pause, phase includes the high beats too. There are 34, 34 or 35 beats to the first renewal. The first two histories have identical phase. With the pause, aligned success requires an appropriate phase reference. For periods 1 through 64, enumerating all positions, seven source successes and eight predicate successes occur together exactly for $m\ge3$ and $p+33=0$ modulo $m$. For $m>3$ these are timing-channel comparisons conditional on the other source winning next. Longer waits can invalidate that condition in an actual race. The test does not claim those long-period scores for unconstrained competition.

For fixed $m$ and a uniformly unknown phase, the lag distribution is identical across histories. For $m=3$ the best pooled success is 13/24. A completed return always leaves the carrier at zero, providing a boundary for the next encounter. There can still be idle beats before either source draws.

## 2. Repeated autonomous competition

[Two independent Python implementations](repeat.py) · [Log](repeat.txt) · [Population census](census.cpp) · [Log](census.txt)

### State, boundary and budget

Observe the system immediately after access to a return and any resulting replenishment, before the sources next update. Each state contains three progresses, the common balance, the two donor balances and the carrier position. The sources have distinct fixed offsets between integer B beats. We include both orders. A source at its own beat adds four times the common stock when below 114, then pays if ready and funded. The first eligible one takes a unit. Its donor receives 0.5. If that would leave the donor at 0.75, the reserve delivers one extra whole unit. Dispatch one unit to B. This toggles the donor between 0.75 and 0.25. The depleted donor's refill is immediate in the baseline. Delayed transit is tested separately.

When the common pool starts at 1.75 or 1.25, one draw leaves 0.75 or 0.25. The second source therefore has to wait. B's half-unit return raises the balance to 1.25 or 0.75. In the latter case the reserve replenishes with a whole unit, restoring 1.75. There are no discretionary injections between these events. The starting common level and the reserve threshold are substantive choices.

Both source clocks continue gaining while waiting. For a source taking the unit on beat $t+\alpha$, with $0<\alpha<1$, travel takes $32+i$ units plus any stall. B next samples it on beat $t+33+i$ plus the stall. The carrier advances during low intervals, freezes during unloading, and advances again while a return is pending. The Python step map jumps over constant-gain intervals. Its independent beat-by-beat check covers 20,000 random configurations, including alternative periods, thresholds, pauses and transit times.

Count three held units and three moving units, the latter for the two forward links and the return circuit. Add all free stock, dispatched cargo, the return pending locally, remaining reserve and the two half-records per completed exchange. This total is invariant. Python checks the free-stock boundary change plus the record increment against the reserve draws, and checks all interim stocks in the direct simulation. At most two reserve units are needed per exchange. A repeated internal cycle of length $P$ must use exactly $P$ reserve units. The finite examples can start with $2N$ reserve units for $N$ exchanges. No infinitely funded closed process is implied.

### Exact cycles

Start with independent integer progresses in $[0,113],[0,113],[0,107]$, both source offset orders and every carrier position. For $m=3$ there are 8,421,408 cases. Group identical post-first states with multiplicities, follow the exact deterministic map to the first repeated state, and identify rotations by their smallest state. The offset order remains part of the internal state. No reserve amount, accumulated record or absolute time is included in the cycle key. The cycle calculation describes the rule for as long as sufficient reserve remains.

Eight eventual cycles occur in the main case. The longest transient is four exchanges. The winner alternates on every cycle. The last possible consecutive win is exchange two. Exactly 334,936 starts have a repeat. Hence a decision using current winner and known exchange parity, extrapolating strict alternation to the start, succeeds with probability

$$
1-\frac{334936}{8421408}=0.960228028\ldots .
$$

The always-available return comparison $m=1$ also alternates, with internal periods 4 and 12. With equal routes and $m=3$, B's progress is uninformative by source-exchange symmetry even though the winners alternate. A prepared 4,096-exchange run in Python uses source progresses 107, B progress 2, A earlier, travel lengths 32 and 33, and carrier phase zero. It uses 140,727 beats. The Python and C++ clocks use the same update order.

### Availability of the clue

[Probability propagation](noise.cpp) · [Log](noise.txt) · [Initial reference control](reference.cpp) · [Log](reference.txt) · [Figure](figure.py)

Use each source's unnormalized joint mass at an observation key. Sum the larger mass for each key and divide by total mass. This is optimal success with that observation and the specified preparation distribution. The score is a capacity to discriminate in this test, not evidence that a separate reader is present.

At fixed exchange 512 the immediate B renewal flag alone gives 84.95% in the steady main case. Mix exchanges 429 through 512 uniformly *before* making the decision. This covers a whole number of both limiting periods and samples by exchange, not by elapsed time. The immediate flag alone then gives 50%. With odd or even also known it gives 82.87%. Separate the following observables at the incoming delivery.

- The common pool after the draw is rich (0.75) or poor (0.25). With a 1.75 start it is rich on odd exchanges. It stays at that balance until the local half is released.
- A direct handover requires both an immediate renewal and a carrier at zero. In all late steady main cases tested, a direct handover occurs exactly for C. This equivalence is asserted at every relevant transition. The two routes are distinguishable because of their different travel times.

If rich and direct, guess C. If poor and indirect, also guess C. Otherwise guess A. Each observation alone is uninformative in the mixed sample. Together they give 96.02%. This is a joint observation at an adjacent shared point. No assumption that B alone senses the common pool is licensed by that score. For a 1.25 start the first convention flips. Optimizing knowing that alternative gives 98.00%. Giving the two starts equal prior weight and hiding which was used gives 50.99%. Identical routes give 50% even with the original level known. The comparison is about the first winner relative to a prepared origin.

For noise, branch once per shipment into the two possible travel durations, propagate joint first-winner weights through the exact state map, and merge coincident states by addition. No sampling of delay paths is used. Independent one-beat delays with probabilities 0, 0.01, 0.1 and 0.5 give the values in the main report. The port scores are optimized separately for each noise law.

### Donor intervention

[Swap experiment](access.cpp) · [Log](access.txt)

After three draws the first source has drawn twice in every steady main case. This follows whether the order starts ABA or AAB, with letters here denoting abstract first and second claimants. Thus the donor at 0.75 belongs to the first winner and the other is at 0.25. To test consequences, exchange the two balances after round three, keeping their sum fixed. With instantaneous replenishment, B's fourth progress and immediate flag are unchanged for every start. Now let only a donor needing a refill incur extra transport time. The competitor has already paid and no other claim can occur meanwhile. With one extra beat the swap changes B's fourth remainder in 7,844,610 starts and its immediate response in 2,011,393. A change under intervention does not guarantee increased inference accuracy. In fact the extra beat reduces the unswapped immediate-flag score from 84.95% to 61.10%.

## 3. What accounts for the difference between clocks?

[Simulation](distance.cpp) · [Log](distance.txt) · [Earlier network](../return_memory/METHODS.md)

Use the earlier infinite cubic, mutually preferred random edge matching. All slots start full. A neighbouring saturated site makes two half-debit renewals whenever full. At the test site $F$ takes values 0.5, 1 or 1.5. Between transports, progress accumulates continuously at $vF/1.5$ until one. Pay immediately when ready with at least one unit, replace the held unit and debit 0.5 net. A ready clock below one stock unit stops accumulating. Multiple renewals per interval are allowed. The same seeded priorities drive paired and isolated runs. We move only holes in the binary network. The pitch $2T+23$ separates coordinates through horizon $T=512$ including the largest initial offset. The model retains the previous closure at intermediate test stock 1. In the rerouting control its neighbours exclude that site before ranking edges instead of discarding its scheduled match. No intermediate stock moves in either version.

Write $E=\int F/1.5\,dt$, $W$ for the part of this integral while ready but blocked, $x$ for terminal progress and $N$ for completed payments. The simulation checks $N+x=v(E-W)$ and whole stock balance every round. Between isolated case 0 and paired case 1,

$$
\frac{\bar N_0-\bar N_1}{\bar N_0}
=\frac{v(\bar E_0-\bar E_1)+v(\bar W_1-\bar W_0)+\bar x_1-\bar x_0}{\bar N_0}.
$$

This is an accounting identity. The two contributions can interact because a clock changes the stock it samples. At distance one and 512 rounds, contributions in percentage points are

| Speed | Supply | Blocked | Remainder | Total |
| ---: | ---: | ---: | ---: | ---: |
| 0.25 | 9.513 | 0.972 | 0.082 | 10.568 |
| 1 | 9.547 | 5.956 | 0.037 | 15.540 |
| 3 | 8.879 | 14.910 | 0.016 | 23.805 |

There are 512 trials per comparison. With $q=\bar N_1/\bar N_0$, the paired standard error is the sample deviation of $N_1-qN_0$ divided by $\sqrt{512}\bar N_0$. At distance eight the three slowdowns over 512 rounds are 0.324%, 0.594% and 0.965%, with standard errors of about 0.039, 0.031 and 0.030 percentage points. At 128 rounds they were only 0.042%, 0.070% and 0.157%. These transients preclude an asymptotic claim. In the slow-clock rerouting comparison at distance one the estimate changes from 10.568% to 10.608%. This control tests handling of rejected links only. It does not remove the temporary port closure.

## 4. Can the energy come from motion?

[Scattering calculation](motion.py) · [Log](motion.txt) · [Earlier energy model](../return_memory/exchange.py)

Keep the earlier three-fermion, two-site charged system with one light mode. Use its full interacting [oscillator Hamiltonian](../return_test/cavity.py) with link amplitude 0.01. The far rates are both $3/7$. The near left rate is 1. Write the corresponding matrices as $H_f,H_n$ in that order. No separate subtraction of the two ground energies is made. The contact potential is the unmodified difference $V=H_n-H_f$. The local rate mapping, a single contact site, choice of carrier Hamiltonian and the connection of its units to ledger beats remain assumptions.

Give a single mobile supply unit the infinite line Hamiltonian $t(2I-S-S^\dagger)$ where $S$ translates by one. Use $H_f$ off the origin and $H_n$ at it. The total Hamiltonian is time independent. Send the unit from the left with $0<k<\pi$, the charge and field in their far ground state. Incident kinetic energy is $E=2t(1-\cos k)$ and speed $2t\sin k$. Let $\epsilon_j$ be the far internal eigenvalues relative to the same far ground. The outgoing kinetic energy in channel $j$ is $e_j=E-\epsilon_j$. There is no outgoing flux unless $0<e_j<4t$.

In the far eigenbasis, put $D_j=i\sqrt{e_j(4t-e_j)}$ for open channels and $D_j=-\sqrt{e_j(e_j-4t)}$ below threshold. No channel can exceed the upper band for these incident states. If $u$ is the incident ground-channel vector, matching the two outgoing waves at the origin gives

$$
(D-V)a=Du,\qquad b=a-u .
$$

Here $a$ and $b$ are transmission and reflection amplitudes. Substitution into the origin difference equation is checked separately. Include evanescent channels in the solve, even though they carry no outgoing flux. The total outgoing weight is $p_j=(\operatorname{Im}D_j/\operatorname{Im}D_0)(|a_j|^2+|b_j|^2)$. Every run checks $\sum p_j=1$ and $\sum p_j(e_j+\epsilon_j)=E$ to $10^{-10}$. The mode change in the log is a channel average of the bare oscillator number relative to ground. At zero coupling the basis is chosen to diagonalize oscillator number within exact degeneracies. An arbitrary rotation of a degenerate doublet would create spurious apparent photons on diagonal averaging.

The lowest gap is 0.091397. If $4t$ lies below it, no incident momentum can leave an excited outgoing channel. The previous transfer amplitude used as $t$ gives bandwidth 0.003199. That identification is an illustrative comparison between different geometries. At $t=0.05$, momenta with $k/\pi=0.0979983$ and $0.9020017$ share speed $1/33$ but energies 0.004702 and 0.195298. Their total excitation probabilities are zero and 0.17918. The latter transfers mean energy 0.016455 and adds mean mode occupation 0.08959. A 251-point independent momentum mixture centered at $\pi/2$ with Gaussian width 0.25 gives mean deposited energy 0.01939 at the same $t$. That mixture averages probabilities, without detecting a particular outgoing photon.

For the displayed monochromatic tests, eight and twelve oscillator levels agree within $10^{-6}$ on the reported outcomes. Removing the local Hamiltonian change eliminates excitation. Removing the electromagnetic coupling eliminates added mode population. Scattering probes the available energy of an incident travelling state. It does not derive the dispersion of possibility from P1 or P7a, convert records back into free stock, or supply a C8 engagement.

## Replay

Run **sh verify.sh** in this folder with the sibling return_memory and return_test folders present. Reference versions are Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and g++ 14.2 in C++17 mode. The runner builds temporary executables, compares eight result logs and reproduces the diagram. Last digits and SVG serialization may depend on the environment.
