# Testing a fluctuating supply

[Plain-language results](DRAIN_AND_PUMP.md) · [Previous calculations](../kept_answers/METHODS.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

## Status and conventions

P1 gives the net flow for positive free stocks, with a whole quantum per hop a candidate. C1 and C3 supply the renewal and return accounting. C7 proposes passing as the relation, P7a proposes a minimum moving stock, C2 gives the clock rate in terms of the free share and C8 proposes an engagement criterion. The implementations below explore extra assumptions. They do not change those rules.

Use one quantum as the unit. The free balance is $F$. An already running clock replaces one held unit, releases $1-δ$ at the same place and adds $δ$ to record. Its held balance is constant and omitted on both sides of the ledger. We choose $δ=0.5$ unless specified. The working response $g(F)=F/(1+F)$ represents a free share with one fixed unit outside the free stock. For several clocks this is a response proxy only. CO gives $1-h=F/P$ and does not generally fix $P=1+F$. The amounts, timing, common preparation and clocks' sampling schedules are model choices.

A beat adds $g(F)$ to unfinished progress. A ready clock needs at least one free unit, subtracts one from progress on success and keeps the excess. A blocked clock retries on its next beat without adding progress. The continuous passive meters integrate $g(F)$ instead. They never debit the pool. A passive reading and an active renewal are different experiments.

## 1. What P1 alone says about fluctuations

Use positive stocks, constant conductance $k$, common time weights and finite means of their logarithms. Orient positive flow from $S$ to $F$. Write $G_X=\exp\langle\ln X\rangle$. Then

$$
\langle J\rangle/k=\langle\ln S-\ln F\rangle=\ln(G_S/G_F).
$$

The logarithm is strictly concave. At equal arithmetic means, a constant source and variable target give strictly positive mean inward flow. Equal geometric means give zero, even if both ends vary. With two variable ends the direction depends on both geometric means. A varying conductance would weight the comparison. This uses P1 instant by instant, which requires a separate justification if P1 describes only a coarse average.

At $S=1$ and equal times at 0.5 and 1.5 the mean is $(\ln 2-\ln 1.5)/2=0.143841036$ in units of $k$. Even $S=0.9$ gives positive mean flow for this imposed history. The actual signed shipment count follows the integrated rate up to a bounded residual only if the implementation retains that residual without losing progress to clipping or denial. A bounded number of units in transit gives the same asymptotic delivered current. For a bounded target with mean drain $d$, constant source and no other net flows, conservation then requires

$$
G_F=S\exp(-d/k).
$$

At zero drain the arithmetic mean of a nonconstant target must exceed $S$. At positive drain equal arithmetic means are possible. This equation concerns the long-run balance and does not guarantee any prescribed history can actually occur.

**Response check.** [averages.py](averages.py) · [output](averages.txt). A separate smooth calculation switches a reversible load so that $F=z-a$ then $F=z+a$ for equal durations. Integrate $dz/dt=k\ln(S/F)$ and solve for a periodic starting value. At $S=1$, $k=a=0.5$ and half-duration 0.5, mean $F=1.117591699$ and mean gain is 0.500037286. About 0.11975 units go in and the same amount returns each cycle. The switching is imposed. This check has no whole-unit threshold.

**Clock check.** With $M=\langle F\rangle$, subtract the tangent of $g$ at $M$ and average to get

$$
g(M)-\langle g(F)\rangle=\frac{1}{(1+M)^2}\left\langle\frac{(F-M)^2}{1+F}\right\rangle.
$$

At fixed ordinary mean, the 0.5 and 1.5 pair gives 0.46667 against 0.5. Using a fixed denominator $P$ would give exactly zero difference for a linear rate. At fixed geometric mean $G$ instead, direct addition for two equal-duration levels gives

$$
\langle g(F)\rangle-g(G)=\frac{(M-G)(1-G)}{(1+2M+G^2)(1+G)}.
$$

The sign can reverse. Clock sampling at special times can also change the comparison. No universal clock correction follows.

## 2. A repeating clock supplied in whole units

[cycle.py](cycle.py) · [output](cycle.txt)

Here the drain times follow the clock and shipment times follow a signed accumulated flow. We construct one orbit. At time $a_*=0.10$ just after arrival, progress is 0.5 and stock is $H=m+0.5$. Renewals on beats 1 and 3 lower it to $m$ and $L=m-0.5$. Beats 2 and 4 make progress without renewal. On this schedule progress repeats if

$$
g(H)+2g(m)+g(L)=2.
$$

The increasing left side fixes $m=1.0624427099$. The time spent high, middle and low is 0.9, 2 and 1.1 beats. Choose a maintained source $S=m-a_*/4=1.0374427099$ equal to this time-weighted mean. Replace one unit externally at every launch. Each delivery pays for two half-unit losses.

Let $v_X=\ln(S/X)$. A signed score integrates $k v_X$. On reaching +1 the source sends and the score drops by one. The reverse threshold is −1. Choose

$$
k=[(1-a_*)v_H+2v_m+(1+a_*)v_L]^{-1},\qquad D=0.85/(k v_L).
$$

This gives $k=3.8868036113$ and flight time $D=0.3572032853$. Launch occurs at 3.742796715 and arrival at 4.10. Score at each arrival is 0.85. The minimum is −0.767557112. There is no reverse launch or denied shipment. Direct event checks cover 100 cycles and verify the free, airborne, externally supplied and recorded amounts at each beat. Mean delivered current is 0.25. The clock gains 0.5 per sampled beat against $g(S)=0.5091886534$ for a passive steady reference.

**Timing stability only.** Between two consecutive launches the integrated score increases by exactly one before the reset. Both launches fall in the low interval. Fixed flight times cancel from that integral. For arrival offsets $a_n$ on the same beat schedule,

$$
a_{n+1}-a_*=(v_H/v_L)(a_n-a_*).
$$

The factor is −0.66885843. Early and late arrivals alternate with shrinking error. For changed conductance $K$ add $(1/K-1/k)/v_L$ on the right. Each of nine conductance and delay pairs was checked for 40 cycles at 675 starts, offsets 0.03 through 0.17 and initial clock progress 0.40 through 0.84 in steps of 0.01. All maintained the tested schedule. Progress offsets persist. Exact mean equality is tuned, and even a common 0.01 shift in the three levels would change progress by about 0.0103 per cycle on the assumed schedule. This is an open system, with any constant relation stock outside the moving balance. No general stability or self-funding claim follows.

## 3. What a neighbour can distinguish

[pump.py](pump.py) · [output](pump.txt) · [timing.py](timing.py) · [output](timing.txt)

The two finite pools begin at 2 and 1. A signed score starts at zero and integrates $k\ln(F_L/F_R)$ with $k=1/\ln 2$. At either unit threshold send one unit in that direction if positive stock will remain. Cap the score at the threshold if blocked. Arrivals precede clock beats, then launches. Flight takes 0.15. At every event check free plus flying plus newly recorded stock against initial stock. The score uses both endpoints continuously. Section 4 tests a local alternative. With no withdrawals the two ends swap the high balance every 1.15 time units. This circulation is a feature of this implementation.

A clock on the left starts at progress 0.4 and renews at $a=0.25$ or 0.75, with beat spacing 2. At time 1 the balances are 1.5 and 1 in both histories. Newly recorded amount is 0.5 in both. Score is 0.68872 or 0.89624. The arrival time for a debit $δ$ before the first send is

$$
t_a=a+\frac{1-ka\ln 2}{k\ln(2-δ)}+0.15.
$$

For the baseline, reverse progress at arrival is 0.15 and the subsequent reverse rate is 2. The high interval therefore lasts 0.425. Its start shifts by 0.354755646. With zero debit the shift vanishes. The two-pool test only requires positive remaining stock and does not enforce a half-unit minimum reserve across the debit sweep.

A fresh right clock at progress 0.4 can renew on its first check at stock 2 and falls short at stock 1. Each test restarts from scratch because a success itself changes the supply. A uniformly random check in $[1,2.25)$ succeeds 34% of the time in either history. The windows disagree over 56.7609% of the interval. With two equally likely histories and access to the check time and result, optimal success is 78.38045%, versus 50% from the result alone. This is a comparison of prepared histories. It does not identify an unknown neighbour in a general network.

**Random dispatch control.** Match by conditioning on no launch by time 1 separately for each history. Ask only whether the first unit arrives by 1.5. Take a random threshold equal to the sum of $n$ independent exponentially distributed stages of mean $1/n$ in accumulated positive flow. For survival function $Q_n$, current score $z$ and $v=\ln(1.5)/\ln 2$, the conditional chance is $1-Q_n(z+0.35v)/Q_n(z)$. One stage gives 18.51383% for both. The probabilities of reaching the matched condition differ, 50.22% and 40.81%. The earlier history can matter in an unconditioned experiment. Conditional gaps at 4, 16 and 64 stages are 4.99, 20.58 and 54.40 percentage points. This test says nothing about retention after arrival.

**Local time.** [local.py](local.py) · [output](local.txt). Invert $p(t)=\int_0^t g(F_R)\,dt$ on each constant segment without probing the pool. The high intervals in local progress are [0.841067, 1.124400) and [0.663689, 0.947022). A second meter with identical rate and preparation has zero relative reading. Distinguishing the supplies requires an additional response. The comparison assumes a common start, no cost of sensing and no sample that alters the next sample. It uses a continuous proxy for part of a tick.

**Active neighbours.** [neighbours.py](neighbours.py) · [output](neighbours.txt). Start with 1.5 and 40.5 units, four clocks on the first side, unit periods and offsets 0.03, 0.27, 0.52, 0.88. Change only the first progress from 0.125 to 0.875. Each other progress ranges over 0.125, 0.375, 0.625, 0.875. Count renewals over 30 periods.

| Conductance | Same group total out of 64 | Fourth count changed among those |
|---:|---:|---:|
| 0.14 | 52 | 33 |
| 0.20 | 63 | 52 |
| 0.25 | 55 | 33 |
| 0.30 | 30 | 13 |

At 0.25 one run had 52 withdrawals, 26 units returned, 25 incoming and 26 newly in record. Local stock finished at 0.5. These are finite grid counts, with a finite reservoir and no claim of a general probability.

## 4. Can the moving feed carry the memory?

[courier.py](courier.py) · [output](courier.txt)

One continuously circulating unit is counted separately from the initial three spendable units and any unit of cargo. It crosses in 0.15 with immediate turnaround. Its last readings are initialized from the prepared endpoints. At a visit it uses the current stock here and the last reading there to advance the signed score by one flight duration times the estimated flow. It saturates at either threshold until it can send in the appropriate direction or the score reverses. It updates the departing balance after payment. No clock dates are supplied to the carrier.

First right arrivals are 1.95 and 1.35. The neighbouring clock gets opposite answers at 1.50 and 2.03. The reversal has moved compared with the continuous comparison. With $m$ subdivisions per unit, nearest rounding with ties away from zero gives at most $2m+1$ score values. Two subdivisions give no delivery in the window. Fifty reproduce these particular unrounded checks. Endpoint readings still require storage. A fee of 0.02 per flight diverts 0.30 to record over 15 launches and changes the return timing.

This uses one moving unit **given** internal state, a turnaround process and a separate supply of cargo. P7a by itself does not supply a readable register, its precision, a reset mechanism or the cost of travel. The courier is an alternative model, not a derivation of the continuous score.

## 5. Temporary distinction, interference and engagement

[trace.py](trace.py) · [output](trace.txt)

Condition a reversible two-state flip on the right supply being high at 1.50 and 1.85. The marker states are orthogonal after the first control and identical after the second. Both finish flipped. The control matrices are orthogonal permutations. Equal marker energies, external timing and no remaining copy of the intermediate answer are assumptions. Only this marker loses its distinction. Other degrees of freedom, including the source, may remain different.

For a separate phase check use a balanced reference mode and a second mode with phase $p=\int g(F)dt$. For two such states the magnitude of their overlap is $V=|\cos(Δp/2)|$. With equal priors the best binary guess has success $(1+\sqrt{1-V^2})/2$ by diagonalizing the difference of the two state projectors. The script checks the eigenvalues directly. Only a relative phase matters. With the shifted pulses the phase difference at 1.70 is 0.059126 radians, giving 51.48% success. At 2.15 it has vanished. A threshold sensor and a phase meter have different access to the same fluctuation.

For a larger effect compare the mirrored undrained shuttle histories with dwell $6π$ before each flight. At the first departure the two phases are $4π$ and $3π$. At the end of both flights and dwells the phases match. If this is the only distinguishing degree of freedom, the interference visibility can go from zero back to one. A retained orthogonal mark keeps that visibility zero. As a paid clock the two midpoint histories would already require 12 or 9 whole renewals, leaving 6 or 4.5 record units at the example debit. Both exceed the available three. The ideal meter is a conditional calculation.

The proposed C8 test also needs an eligible broad final state with $|V_{\rm coupling}|<\hbar Γ/4$ and a chain reaching $N$ through its own electromagnetic hand-ons. The four classification examples use 50 illustratively and exclude drive-supplied steps. They simulate no such channel. A P1 shipment, a C1 renewal and a C8 engagement play separate roles. Under C10 a calculation comparing two preparations cannot assign a settled individual outcome to an unresolved alternative.

## Reproduce

Run `sh verify.sh` here with assertions enabled. The script reruns eight calculations, compares their text output and regenerates both figures in a temporary directory. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Byte comparisons can vary with library versions and fonts. [Plot source](figure.py) · [Verification script](verify.sh)
