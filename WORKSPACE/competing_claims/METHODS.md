# Competing claims — methods and limits

[Plain-language report](COMPETING_CLAIMS.md) · [CO rules](../../TECHNICAL_APPENDIX.md) · [Earlier queue experiment](../shared_returns/METHODS.md)

The numbers below concern models in arbitrary units. We separate three requirements.

1. Equal input density operators with independently initialized apparatus give identical statistics. This is required by the standard quantum description.
2. The newcomers’ binary grant records could have identical statistics even on different inputs. This stronger condition is optional and motivates the allocation tests.
3. A physical mechanism might implement the proposed operation locally, funded by the relationship and consistent with C1, C3, C8 and C10. Establishing the first two does not establish the third.

## 1. One prospective allocation

[claims.py](claims.py) reuses [the 12-layer prefix of the carry walk](../before_engagement/carry.py), with the [controller](../paid_echo/device.py) and [supply accounting](../generated_visits/supply.py). Time at layer 12 is 84/11. There are no further clock checks before the refill at 7.7. The link score is saturated toward the left and its right source has only 0.85, so there is no intervening dispatch. The six-by-two matrices Vᵢ map the two input amplitudes to the site and store in the detailed label i. Their effects Gᵢ = Vᵢ†Vᵢ sum to identity. A label includes the request dates, payment history and remaining progress. Summation within a label is already coherent.

At 7.7 replace the two-unit refill by one unit on the left. Pause the priority advance rule for this decision. Admit two due probes D and P on the left and allow an unfunded A request to join there regardless of the former sponsorship preference. Existing reserved units stay reserved. Each funded claim needs one whole unit and immediately returns ½. The comparison ends at this prospective assignment. No assumptions are made about subsequent funding under the intervention.

| Sector | Free left after refill | Claims | Slots | Chance P wins fairly |
|---|---:|---|---:|---:|
| B, a unit is already banked for A | 1.15 | DP | 1 | ½ |
| A, unfunded A is waiting | 1.65 | ADP | 2 | ⅔ |
| C, no bank and no A waiting | 1.65 | DP | 2 | 1 |

Here B denotes a **sector effect**, distinct from the earlier clock named B. All sectors close with 0.65 free on the left. The right balance, bank, earlier record and new record bring each total to five. B, A and C sum the Gᵢ in the three sectors. A proposal is represented by appending an orthogonal subset label with amplitude 1/√m for each of the m legal subsets. Keeping the original row makes this an isometry. A service effect is obtained by summing over outcomes. This is a quantum comparison, with no accessible label assumed before engagement.

The fair effect for a grant to P is F = I − B/2 − A/3. The no-A control I − B/2 excludes the pending claim for this allocation only. For the prefix h with A’s fourth payment at beat 10, let T be the whole prefix effect and W the pending part. The joint effect for h and P winning is T − W/3. Divide the joint probability by tr(Tρ) to condition. Prefix h occurs with probabilities 0.05902756 and 0.05913939 at 81° and 82°. The conditioned range across inputs comes from the eigenvalues of T^(−½)(T − W/3)T^(−½). The selected prefix contains 48 pending and 27 nonpending rows. The full experiment uses all 302.

Inputs are (cos d, i sin d) in the inherited basis. The equal mixtures of d and d+90° are I/2. All 13 joint schedule and subset outcomes agree between the 81° and 82° mixtures to numerical precision. The unconditioned distant reference of an entangled pair remains I/2. For two nearby pure inputs separated by d the maximum single-event probability difference is sin|d| here. If an event must be impossible on the first, its effect annihilates that state, giving the sharper bound sin²d on the second. The extreme one-sided classical example in [lottery.py](../shared_returns/lottery.py) cannot literally be assigned to inputs one degree apart. Its preparations were distinct classical carries.

These checks use standard effects, density matrices and trace distance as in Watrous, [chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). They do not imply that arbitrary new C3 records may be read. In particular, if a unitary left each of two nonorthogonal states unchanged while giving the apparatus pure markers u and v, inner-product preservation would require their nonzero overlap to equal itself times ⟨u|v⟩. The markers would be identical. A readable difference requires a changed joint state or extra information.

### What count-only service can hide

For a binary effect X, define its span as the difference of its largest and smallest eigenvalues. This is its maximum probability variation across inputs. A count-only service rule uses fixed probabilities for each list of eligible claimants and available slots. All usable slots must be filled. A and the two newcomers can have different priority. In sector C both newcomers win. In sector B only one wins. In sector A either both newcomers win, or A takes one slot and a newcomer takes the other.

The average of the two newcomer effects must be I − B/2 − tA where 2t in [0,1] is the chance that A wins in sector A. The larger individual span is at least the span of the average by convexity. Equal treatment of the newcomers attains this bound. Subtract half the trace times identity from each of A and B to get a,b. The squared span of their weighted sum is twice its squared Frobenius norm, so the optimal t is −tr(ab)/(2 tr(a²)), clipped to [0,½]. Here t = 0.36883275345. The residual span is 0.0002871471. [privacy.py](privacy.py) checks 4,851 policies in addition to the minimization. Withholding a slot when possible can instead guarantee exactly one newcomer a turn, but skips an available grant whenever sector C occurs.

### A fitted rule and a stronger obstruction

[remainder.py](remainder.py) splits A into L and H according to whether the remainder beyond readiness is below 0.1 or at least that much. Let l and h be A’s two win probabilities. The effect for exactly one newcomer winning is B + lL + hH. To make it proportional to identity, solve for equal diagonals and vanishing imaginary off-diagonal. The full matrices, including real off-diagonals, are checked afterwards. At unrounded l ≈ 0.62338665 and h ≈ 0.81748912 all three newcomer outcome effects are scalar to 10⁻¹². This was an exploratory threshold scan. It leaves a conditional span of 0.06761 inside the beat-10 prefix and does not protect A's receipt.

[robust.py](robust.py) enumerates all 66 pairs of distinct pulse dates on beats 1–12 plus no pulses. These are externally chosen times of the inherited opposite exchange gates. Their source need not be the earlier two-payment trigger. Inputs and supply settings stay fixed in form. The program also fits bounded linear programs over bins of remaining progress and exact detailed histories. The objective minimizes the largest absolute coefficient error (diagonal difference and twice imaginary off-diagonal, optionally also a shared mean). The printed eigenvalue spans are evaluations of the resulting solution. Held-out values use one optimizer choice and are not lower bounds. The last column is zero by convention when no schedules remain.

**Direct obstruction without an optimizer.** For pulses 1 and 12 let Δ be the value on the 135° input minus the value on the 225° input. These preparations are orthogonal. Let uᵢ ∈ [0,1] be an independently chosen probability that A gets a slot in pending row i. The effect J of exactly one newcomer winning satisfies

    J = B + Σᵢ uᵢGᵢ
    ΔJ ≥ ΔB + Σᵢ min(0, ΔGᵢ)
       = 0.04591462026 − 0.01827526954
       = 0.02763935072  (rounded).

The same magnitude appears for both winning. The two newcomers’ individual probabilities sum to 2 − Pr(J), so at least one changes by at least 0.01381967536. This is a bound on rules diagonal in the detailed row labels, with no extra test of the six-component state inside a row. The earlier count-only result concerns pulses 1 and 4. The settings differ.

### Coherent cancellation

For a single known schedule stack all pending row matrices into W. Then W†W = A. To make J = cI, the pending sector must contribute cI − B. This is feasible for an unrestricted coherent operation inside that sector precisely when

    0 ≤ cI − B ≤ A
    λmax(B) ≤ c ≤ λmin(B + A).

Here A is invertible. Set Q = W A^(−½), with Q†Q = I. Apply the effect Q E Q† on the pending sector, where E = A^(−½)(cI − B)A^(−½). It lies between zero and identity and pulls back to cI − B on the input. Use its positive square root and that of the complement for a two-outcome operation. When just one newcomer wins, split the choice evenly. The three newcomer effects are (1 − c)I, cI/2 and cI/2.

The interval shared by all 67 schedules is approximately [0.372511, 0.497252]. A first choice of 0.5 failed the upper bound. We chose 0.45 after the sweep and checked every schedule. The common scalar does not supply a common device. Q and E depend on the schedule. [witness.py](witness.py) builds the full pending isometry for pulses 1 and 12. Removing cross-row coherence first and applying the same effect gives a gap of 0.03880519 for the witness pair. This calculation permits control across different earlier histories and both sites. If the histories reside in inaccessible permanent records, the operation cannot assume that access. Only probabilities of the reported win patterns are protected. No claim is made for every joint measurement with other systems.

### Repeated requests

[repeated.py](repeated.py) studies tentative consultations of one unchanged readiness control. Conditional on the three sectors, the chances of a tentative grant are q = (½, ⅔, 1). For k grants out of n, the joint effect is the sum of the three sector effects weighted by their respective binomial probabilities. The probabilities are linear in ρ. This also follows by using the same orthogonal control and attaching n proposal registers before reading anything. Distinct preparations of I/2 agree for every n.

The failing alternative uses Binomial(n,tr(Fρ)) for each pure preparation before mixing. For eigenvalues p and q of F, compare an equal mixture of its eigenstates with an equal mixture of their plus and minus superpositions. Both prepare I/2. At n = 2, the difference in the chance of two successes is (p − q)²/4. Total variation over the three counts is (p − q)²/2. This is positive for any nonscalar effect, however small its span. The plotted values use total variation, half the sum of absolute probability differences. Preparing independent copies or repeating a classical experiment with a retained recipe label would supply extra information and is outside this test.

## 2. A progress carrier on the relationship

[carrier.py](carrier.py) reserves one whole circulating unit. Cargo is extra. A sole unit alternating ends crosses in both directions equally over complete circuits, so it cannot by itself deliver a sustained net flow while continuing to shuttle. Other paths or replenishment can change that accounting. This is one possible use of P7a’s moving stock. Its internal degree of freedom, comparison rule, and zero additional irreversible cost are assumptions.

At the beginning, middle and end of a lap of duration T the carrier applies three local additions to its internal score. With a common reference P₀ the combined increment is

    κT [½ ln(R₀/P₀) − ln(Lmid/P₀) + ½ ln(R₁/P₀)].

The reference cancels. For steady inputs this is exactly the integrated P1 current. Authorize a whole cargo at a signed unit crossing on a completed lap and subtract that signed unit. At a steady positive rate J starting from zero, first authorization is T ceil(1/(JT)). This assumes stock is available and the increment is below one per lap. No fractional cargo is held. The closed example counts comparison laps, suspending comparisons until delivery is settled. A reverse order must travel back to the left. It is not an instantaneous transport simulation. Both flight and settlement balances include the single maintenance unit. Repeated reversal of the imbalance there illustrates overshoot. For log R = ln 2 + 0.3t² and log L = ln 2 + 0.2t² over [0,1], κ = 1, the difference from the exact integral is T²/15.

**An indistinguishable pair for any single reader with those visit times.** Use T = 1, κ = 1 and two laps. Case one holds R = 2 exp(¼) and L = 2 exp(−¼). Case two holds both at 2 exp(¼ cos(2πt)). The reader samples R at integer times and L at half-integers. The observations coincide exactly. The true net integrals are 1 and 0. These are imposed histories with external supply changes. No local record of those changes is shown to the reader. This obstruction applies even to a randomized reader given identical initial state and no side information. Faster visits fix this particular alias. Arbitrary temporal variation can still defeat a fixed alternating sample pattern.

Two opposed feeds sample at the same half-lap instants, meet to compare and carry forward one joint result per interval. In the two examples, four half-lap increments give 1 and 0. A decision is allowed at the end of the interval. This needs simultaneous marks and a combining operation. Quadrature error remains possible on other inputs. With total stock 3½, a protected free unit and one feed, there is room for one whole cargo. With the same protection and two feeds there is room for none. This budget example is independent of the imposed histories.

**Precision requirement.** At a lap boundary consider the possible signed scores j/M for integers −M < j < M. Assume each is reachable with identical other accessible state. A common future of constant increments +1/M or −1/M gives different first-dispatch dates for every distinct pair. Hence exact operation needs at least 2M − 1 distinguishable internal states across available memory. This is a conditional memory dimension bound, not a count of possibility units. A phase wrapping after one unit confuses +¼ and −¾. A two-mode pure state proportional to (1, exp(iπz)) avoids that particular wrap. But the two scores 0.727878 and 0.803326 from the [finite reserve](../shared_returns/reserve.py) give overlap 0.9929855. A single copy alone allows optimal equal-prior discrimination only about 55.91% of the time. Extra reference systems, approximate decisions or additional memory change the question.

## 3. Recovery during the interaction

[echo.py](echo.py) treats a single local proposal. In the order DP, AP, AD the unopposed state is (1,0,0) and the contested state is (1,1,1)/√3. Two controlled rotations generate the latter. For balanced readiness alternatives, fringe contrast is the magnitude of the marker overlap. A controlled inverse restores unity before any grant is made. Keeping a protected P receipt partitions the vectors into P-won and P-lost. Only the first sector overlaps, by at most √(2/3). A reverse rotation in that sector attains it. Keeping the complete allocation bounds contrast by 1/√3. With n independent tentative markers under the same readiness control, the respective ceilings are the nth powers. These estimates assume deterministic operations leaving the control sectors separate. No C3 record is erased.

[online.py](online.py) is a different construction. It extends the [fixed-schedule comparison](../anonymous_returns/recovery.py) to delayed and conditional settings. At beat t compute Eₕ = Σ Vᵢ†Vᵢ for each payment prefix h using the walk truncated at t, passing only refills that have already arrived. Start at K = I. For parent g and child h implement

    F(h|g) = √Eₕ K_g⁻¹,      Kₕ = F(h|g) K_g.

All parents encountered were invertible. The child effects sum to the parent effect, so the F operators at each parent form a complete instrument. This is verified for both input columns. The largest completeness error was below 10⁻¹². Thus the accumulated map is the positive square root of each prefix effect at every step. Contrast uses the original real plus input and the two-dimensional output convention of the earlier comparison.

At time 7.7 supply one, two or three left units, unseen through beat 12. A fourth test selects one if A already paid four times, otherwise three. The latter uses the corresponding continuation for each actual prefix. When the controller replaces the detailed dynamics, it gets 96.81%, 96.58%, 96.92% and 96.79% contrast respectively at beat 15. The simulator needs the present rules and information from both sites. It need not preserve any unpublished internal carry or respond correctly to other interventions on that carry. This is a causal realization of the schedule statistics. It is not a new local inverse for the original walk.

## 4. An electrical comparison

[charge.py](charge.py) uses the earlier [two-site matter block](../paid_echo/device.py) with E₀ = 11/7 and E₁ − E₀ = 1 in model units. Start the newcomer on the left. A common extra phase exp(−iE₀t) cancels in its density operator. If receiving a grant instead enables t extra units of the full two-site evolution relative to waiting, the left-minus-right charge expectation is cos((E₁ − E₀)t). The duration difference is imposed. The occupied energy eigenstate control gives no change.

Represent a second charge meter initially along +X. A capacitive interaction exp(−iθ Z ⊗ Z) gives the +Y output probability (1 + ⟨Z⟩sin(2θ))/2. This follows directly by rotating the meter conditionally on the two positions. See the [Wisconsin charge-qubit model](https://wiki.physics.wisc.edu/siliconqubittheory/index.php?title=Capacitively_Coupled_Charge_Qubits) for the physical comparison. The apparatus, timing and coupling are supplied. We do not derive this apparatus from P1 or compute its backreaction on supply.

At θ = π/8 the difference between wait and grant is sin(2θ)sin²(t/2). Apply the [earlier detector comparison](../before_engagement/detector.py) to just the bright meter output. With ħ = Γ = 1, |V| = 0.05, opening rate 0.01, N = 50 subsequent autonomous electromagnetic transfers at rate 0.01 and duration 5100, the conditional completion chance is 0.51862297. The overall effect is this factor times [p_wait I + (p_grant − p_wait) F]. The mixture equality survives. Setting the coupling to zero eliminates the response. The chosen C8 boundary or wholly drive-supplied transfers eliminate that completion route. These calculations give no automatic identification of P1 cargo with light, no derived N, and no prediction that renewal halts or restarts relative motion.

## Reproduction

Run from this directory within the repository, using Python 3, NumPy, SciPy and Matplotlib with assertions enabled. [paths.py](paths.py) imports the earlier experiments. The 67-setting sweep takes longest.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in claims privacy remainder robust witness repeated carrier echo online charge
do
    python "$name.py" > "/tmp/$name.check"
    diff -u "$name.txt" "/tmp/$name.check"
done
python figure.py
```

[figure.py](figure.py) regenerates both SVGs and temporary previews. No random draws are needed. Last digits can vary. Linear programs with multiple optimal settings can return different validation spans. The specific obstruction and the coherent construction are checked independently of the optimizer.
