# Repeated supply, local readings and reversibility

[Plain-language results](REUSE.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md) · [Earlier relay and transport derivations](../moving_clue/METHODS.md)

## 1. A reusable link

[Ledger](reuse.py) · [Run log](reuse.txt) · [Prepared selector](wheel.py) · [Selector log](wheel.txt)

This extends the one-use relay with a shared return donor, a finite reserve and a choice of two return delays. The clocks and donor are assumed close enough for the two releases and the reserve gate to be local. The carrier has a 32-step cycle. Neither propagation across arbitrary separations nor a general implementation of P1 follows from this choice.

Each clock holds one unit. A third unit is assigned to circulation. Initially the inputs of A and B and the donor contain 1.5, 0.75 and 0.75 units respectively. The reserve holds $M$ whole units. The clock progress numerators are 55 and 0. The thresholds are 60 and $Q$. The program uses quarters for stock. A beat consists of the following operations.

1. Deliver any due cargo. For each clock below threshold add four times its current input in whole units to its numerator. A ready clock lacking stock keeps its progress.
2. If ready with at least one unit, replace the held unit from the input, subtract one threshold and increment that clock's count. The old unit releases 0.5 into the donor and adds 0.5 to permanent record. We choose this large illustrative share to make accounting explicit.
3. While the donor is at 1.25 and B's input is 0.75, advance a position modulo 32. On wrapping, dispatch one whole unit to B for delivery next beat. The donor falls to 0.25.
4. With donor 0.75, A at 0.5, B at 0.75 and no cargo, dispatch one reserve unit if available. It reaches A after one beat (S) or two (L). The selector can rotate on dispatch alone. The next choice is independent of any external date.

At every step the invariant in whole units is

$$
R_A+R_B+D+M_{\rm left}+\text{cargo in both directions}
+3+\tfrac12(n_A+n_B)=M+6.
$$

The first dispatch to B is funded by A's initial renewal. B's release restores the donor to 0.75. A reaches blocked progress 61 by beat 31 after its first renewal at the latest. Each refill then lets it renew leaving 1, and 30 further low-input beats restore 61. The slower outbound path always allows this. A completed cycle restores all three pools to 0.5, 0.75 and 0.75 and wraps the link. The reserve decreases and the renewal counts advance. There is no return of the entire system to its initial state.

For $Q=60$, B is ready before every arrival and renews at once. With $M=1023$ short returns it renews on beats $33j$ for $1\le j\le1024$. Afterwards no pool holds a whole unit and no dispatch is enabled. For $Q=108$ the first arrival on beat 33 brings progress to $32(3)+7=103$. The next beat brings it to 110, leaving 2 after renewal.

### What is stored

A preset delay list represents controlled inputs. In the autonomous variant the wheel holds that pattern explicitly and rotates on each reserve release. On each renewal B's comparator uses its previous and present local readings. Only the comparison output is logged for the investigator. No logged event controls a later transition. The prepared wheel is an input memory, and its operation, the comparator, stock tests and local transfers are unpriced assumptions. This is autonomous operation after preparation on a finite stock, with no claim about generating new information.

Encode 0 as SL and 1 as LS. With initial residual 2, the two choices give respectively $(4,2)$ and $(0,2)$ after the next two renewals. Every pair takes 68 beats. Even the intervening B renewal occurs at the same delay of 34 beats. The carrier, A, B, reserve and their counts thus agree after any fixed number of pairs if the next return choice is the same or the reserve is empty. When the next choice differs it can already be present in the outgoing refill. All 256 eight-bit words ended at beat 578 with identical ledger state and final comparator reading. Including the wheel distinguishes all 256. A separate latch that toggles whenever B renews with residual above 2 keeps only parity of the zeros, with 128 words in either class. The latch is optional and its trace would require additional storage.

A reversible boundary description on integer residuals is $(x,d)\mapsto(y,d)$ with $y=(x+s_d)\bmod7$, $s_S=2$, $s_L=-2$. The output label can be reconstructed by comparing $x$ and $y$ before discarding the previous reading. Keeping the output permits inversion by subtraction. All 14 cases were checked. This proves invertibility only for this boundary map. A reversible implementation could transfer a prepared label to a blank output by a swap. If 256 distinguishable inputs have an identical pure retained state afterwards, unitarity requires 256 mutually orthogonal states in everything else together. The wheel already supplies that distinction here. No additional copy in the permanent deposit is required by this argument. The model does not account for a physical overwrite or give an energy cost per bit.

## 2. Reading the return locally

[Local responses](local.py) · [Log](local.txt) · [Comparator](compare.py) · [Log](compare.txt) · [Six-arrival codes](six.py) · [Log](six.txt) · [Figure](figure.py)

### One stored reading suffices

Let $x\in[0,7)$ be the residual immediately after a B renewal and let $Q=108+e$, with $|e|\le1$. The next shipment arrives 33 or 34 beats later. B gains 3 on 32 or 33 low beats, then 7 on arrival. The totals including $x$ are $x+103$ and $x+106$. Neither path reaches threshold on the low beats. At most one extra high beat is needed. The new residual is therefore

$$
y=(x+s_d-e)\bmod7.
$$

Store $i=\lfloor x\rfloor$ and compute $j=\lfloor y\rfloor$ at the next renewal. The modular difference $(j-i)\bmod7$ lies in $\{1,2,3\}$ for S and $\{4,5,6\}$ for L. This proves the result for arbitrary real starting progress in the interval. The new reading replaces the old one. No global date, input label, framing signal or count of low beats is read. The simulation still uses discrete beats. The receiver has its own reference and the decoder is designed for these particular gains and travel times. A single current residual alone allows either path if the previous residual is unknown.

Seven previous-reading states are also necessary **for a first-step decoder given only a function of the previous reading and the new residual, with unknown threshold anywhere in this band**. For each of the 21 different pairs of integer starting readings, the code finds two allowed thresholds giving the same next reading under opposite paths. A memory merging that pair must err on one. This lower bound does not apply to a calibrated clock, access to arrival flags, or a decoder learning its speed over time.

The numerical tests include all 1,792 nominal eight-delivery streams, 112 single deliveries per threshold on an eighth-unit mesh, and 1,024 consecutive unbalanced deliveries at each of seven thresholds. One extra beat on S exactly reproduces L. Longer delays can alias either symbol or yield a zero difference. This is a decoder of actual supply timing under two choices, with no identification of origin or cause. For $Q=60$ shifting A's preparation from 55 to 53 moves the first ten arrival dates one beat later while B retains zero residual and always pays immediately.

### Only the immediate response is readable

At $Q=108$ an immediate renewal occurs for $x\ge5$ on S and $x\ge2$ on L. SL and LS are distinguishable by the immediate flags only at integer starts 2, 3 and 4. Instead compare SSSLLL and LLLSSS. For three identical returns the number of waits is

$$
w=\left\lceil(3a-x)/7\right\rceil,\qquad
a=Q-103\ \text{for S},\quad a=Q-106\ \text{for L}.
$$

This follows by subtracting $a$ and adding 7 on each wait to remain in $[0,7)$. At nominal speed there are at least two waits for SSS and at most one for LLL. After six arrivals the subtractions total 21, forcing exactly three waits and a return to $x$. Elapsed time is $3(33+34)+3=204$ beats. A ring modulo eight stepping forward on an immediate payment and backward otherwise visits 5 or 7 versus 1 or 3 at the midpoint and returns to zero at the end. It needs the receiver's own count modulo six aligned after priming. The readout is available at the third arrival. Keeping it after the block would require a further operation.

Exhausting all binary path words through length six gives nine disjoint pairs at length six and none shorter when both words must restore every starting residual and the decoder sees only the response trace with unknown starting residual. Integer starts represent the seven unit intervals at nominal threshold. The program checks all 64 six-bit strings at all seven starts, and a 1,024-bit primed run ending on beat 208,930 with 6,145 renewals per clock and 6,145 units in record.

One wrong delay anywhere spoils exact restoration of progress. At each of the first three positions it also misclassifies four of 14 start and bit combinations. For $|e|\le1/3$, $3a_S\ge14$ and $3a_L\le7$, so a fresh three-response majority still works. The six-step residual now shifts by $-6e$ modulo seven. The cumulative ring need not return to zero. At $e=0.1$ it got 240 of 448 test bits right versus 448 for the three-response window. That window requires keeping two prior flags and replacing old readings. The one-reading method above avoids the block boundary and cumulative drift.

## 3. Two averages of the same fluctuating supply

[Profile calculation](profile.py) · [Values](profile.txt) · [Green function](../moving_clue/crowd.py)

Use the infinite cubic lattice, stocks 0.5 and 1.5, and the two deterministic transport algorithms of sections 2–3 of the [previous analysis](../moving_clue/METHODS.md). Each productive round at the origin consumes one movable unit in two renewals. Sample after consumption and before transport. For one saturated consuming site the limiting fraction of low samples is

$$
m(x)=G(x)/G(0),\qquad
G(x)=\int_{[0,1]^3}\frac{\prod_j\cos(\pi x_j u_j)}{4\sum_j\sin^2(\pi u_j/2)}\,d^3u.
$$

The earlier balance gives $m(x)=L G(x)r_0$ and $m(0)=1$, so the transport scale $L$ cancels. Near zero the Fourier symbol in angular coordinates is $|k|^2+O(|k|^4)$. The leading inverse transform of $1/|k|^2$ gives $G(x)\sim1/(4\pi |x|)$, hence $|x|m(x)\to0.31487023$. The code checks quadratures of orders 72 and 96 to absolute difference below $10^{-9}$ for the listed fractions. Finite-distance anisotropy remains, with $m=0.063708$ at (0,0,5) versus 0.062909 at (0,3,4).

For instantaneous free stock $F$ and background $S=1.5$, averaging the log contrast in the P1 flow gives $U=\langle\ln(S/F)\rangle=m\ln3$. Compare three **different** prescriptions.

- Applying the static clock formula in the appendix to that averaged field gives $N_{\rm static}=e^{-U}=3^{-m}$.
- A passive probe adding the instantaneous free fraction with equal round weights, no blocking, no draw and no feedback has $N_{\rm sample}=\langle F/S\rangle=1-2m/3$.
- Inserting a second equally demanding site changes the supply. The two-site balance has equal rates $1/[L(G(0)+G(x))]$. Relative to an isolated consumer its rate is $N_{\rm pair}=1/(1+m)$. Both routing scales were checked numerically. This service rate counts successful renewals in a particular gated model.

All three slowdowns $1-N$ have inverse-distance leading terms. The second divided by the first tends to $(2/3)/\ln3=0.606826$. The third divided by the first tends to $1/\ln3=0.910239$. The arithmetic mean of the free fraction exceeds its geometric mean for $0<m<1$. The discrepancy survives in the leading coefficient because the fluctuations remain finite in depth as their frequency vanishes. For a unit dip from a general $S>1$ the passive ratio becomes $1/[S\ln(S/(S-1))]$, approaching one for small relative dips. This last comparison varies the size of a dip relative to the background, without rederiving transport for a new clock.

CO's static formula does not by itself prescribe an averaging rule for this driven supply. The comparison fixes the field normalization in advance. Fitting a separate coupling could absorb one leading coefficient. Neither universal free fall, the physical normalization of gravity nor a choice of microscopic clock has been derived.

## 4. Loss of local reversibility

[Coherent checks](undo.py) · [Values](undo.txt)

Separate from the stock ledger, take a pure equal superposition of two alternatives correlated with normalized marker states $m_0,m_1$ on accessible parts A and inaccessible parts E. Allow a different unitary on A controlled coherently by each alternative. Require recovery of the relative phase for arbitrary inputs, with no postselection, replacement state or control on E. The maximum observable fringe contrast after this operation is

$$
V_{\max}=\max_{U_A}|\langle m_1|(U_A\otimes I)|m_0\rangle|
=\|\operatorname{Tr}_E |m_0\rangle\langle m_1|\|_1 .
$$

The singular value decomposition aligns left and right singular vectors and attains the sum of singular values. Unit contrast requires identical marker states up to phase after the controlled action, so the two density matrices on E must coincide. Conversely if they coincide, expand both purifications in the same eigenbasis on E. Their matching Schmidt coefficients permit a unitary on A mapping one set of partner vectors to the other. This establishes sufficiency under the stated control assumptions.

One escaped orthogonal copy gives zero recoverable contrast even with a second copy in hand. For markers $(|00\rangle\pm|11\rangle)/\sqrt2$ each half alone has the same reduced state for either sign. With one half in hand a controlled sign change restores full contrast. With both halves inaccessible, contrast is zero. For independent escaped copies of overlap 0.98 the contrast is $0.98^k$, changing smoothly through counts 49, 50 and 51. Undoing a single controlled copy with all parts available returns the original plus and blank state with probability one. Inserting an unread branch projection first changes that probability to one half.

C8 separately proposes a broad contact $|V|<\hbar\Gamma/4$ and a chain reaching $N$ quanta through the system's own qualifying electromagnetic hand-ons. A drive-supplied step does not count. The coupling $V$ here is unrelated to fringe contrast. Fifty is illustrative. No correspondence between our marker count, supply events and that chain has been established. These examples separate a limit on access from a proposed physical update. They do not create a pre-existing outcome under C10 or identify ledger progress with quantum phase.

## Replay

From this directory run **sh verify.sh** with Python 3.12, NumPy and Matplotlib installed. The reference run used Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Keep the sibling moving_clue directory for the lattice kernel. The script reruns the assertions, compares seven text logs, then regenerates the [diagram](readings.svg) in a temporary directory. Different plotting versions can change SVG serialization. Tests are deterministic.
