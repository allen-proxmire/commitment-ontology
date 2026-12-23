# Shared funding, causal timing and a test after separation

[Plain report](LIVING_EXCHANGE.md) · [CO rules](../../TECHNICAL_APPENDIX.md) · [Previous timing experiment](../cycle_recognition/METHODS.md) · [Prior budget argument](../maintenance/MAINTENANCE.md)

Run `sh verify.sh` with g++ supporting C++17 and Python 3. The script builds in temporary storage and compares all eight program outputs, the feedback log and [the diagram](six.svg) with the saved copies. The [figure generator](figure.py) reads the example log. Last digits and standard library permutations may depend on platform. All quantities are in model units. This is an exploratory comparison of proposed dynamics, not a derivation of a unique CO step.

## 1. Use the moving supply at renewal

[Engine](relay.hpp) · [Example](example.cpp) · [Trace](example.txt) · [Closed trials](closed.cpp) · [Log](closed.txt)

Each site holds one engaged unit, an amount F locally free and progress x in [0,1]. Between events progress increases at (7/3) s F/(1+F), capped at readiness. The factor normalizes the speed to s at F = 0.75. This is a C2-inspired free-share clock with no continuous contribution from flights between sites. Initial progress is uniform and s is uniform in 1 ± 0.03, independently at each end. A completed clock waits if there is no accessible whole unit. A ready site can use an arriving unit immediately. A site at zero free stock makes no progress between arrivals. We assign no finite rate contribution to an instantaneous encounter. This choice matters for the dormant case.

One unit is always travelling until the first failed return. Its initial destination is fair and the remaining fraction of the first crossing is uniform. Later durations are independent uniform draws within 20% of d, normally 0.30. If unclaimed, a unit reflects immediately. If claimed, it becomes the new engagement. The previous engagement releases 1−δ locally and δ becomes permanent record. Dispatch one from the resulting pool if possible. This is an immediate replacement of the moving stock, with no identity test. Otherwise stop the direct link. No reseeding, expiry window, independently scheduled dispatch or domestic top-up is used.

Stock is represented in 1/1024 units. The engine checks the sum of free stock, two engagements, the moving unit if present and accumulated records at every landing. It also checks the number of arrivals and departures. The example fixes both speeds at one, starts at progress 0.85 and 0.30, sets d = 0.30 without variation and uses δ = 1/4. The quarter cost and other powers of two are test choices, not estimates of the physical value.

### Finite versus indefinite operation

As long as the return succeeds, a renewal reduces that end's free stock by exactly δ. Consider equal starting stocks f strictly between zero and one. Let k be the integer part of f/δ for δ positive.

- If f = kδ, each end renews exactly k times in this model. Until its last renewal the positive rate and bounded return times ensure each end can finish. Afterwards both free stocks are zero. Flights continue but work stops.
- If kδ < f < (k+1)δ, each end can fund k renewals with a return. The first subsequent claimant renews once more and cannot restore the feed. The pair therefore completes at most 2k+1 renewals. The other place need not have exhausted its own k chances.
- If δ = 0 the same stock is restored after every replacement. For positive f and speed, each end renews again after at most one progress interval plus one bounded round trip. This is a control outside the positive permanent cost premise.

For f = 768/1024 and δ = 32/1024, the first case gives 48 total renewals. At f = 776/1024, the second gives at most 49. All 4,096 trials at d = 0.30 reached 49. The eight extra crossings in the dormant rows verify continued reflection and are included in the reported times. The wait column sums time spent ready across both sites while rates are positive, divided by total renewals.

The general budget argument predates this study. With finite starting stock, no net imports and fixed positive debit, total renewals are finite whatever the routing. The new result distinguishes continued movement, repeated engagement and loss of the link. It depends on the rule for instantaneous passage at zero availability.

### Correlation versus influence

[Matched comparisons](exchange.cpp) · [Recognition log](exchange.txt) · [Intervention log](feedback.txt)

At a chosen observation time, label the most recent sender and the current target from the direction of flight. Compare the true pair with an alternative target from another trial in the same target renewal count, hence the same free stock. A random cyclic permutation within each stratum ensures the same marginal sample of targets. Omit singletons. This is a counterfactual pairing diagnostic. It assumes that the remaining flight time stays fixed when the target changes.

Bin each progress into 12 equal intervals with readiness separate. Train a frequency comparison on N trials and evaluate it on a fresh N, weighting the true and substituted cases equally. Each bin votes for the more common class in training, with half credit for a tie. Inputs are the two progress bins, remaining-flight and receiver-progress bins, or a single indicator of whether arrival finds the receiver ready. At time 16 with 80,000 test cases the first and last scores are 64.765% and 50.671%. The repeat gives 64.5803% and 50.6919%. This is information for an observer with the named inputs. The clocks have no built-in decoder.

Now change A's initial progress by half a turn modulo one. Match all subsequent random flight draws. With fixed travel conditions, before any failed return B encounters exactly the same timetable and its own initial state is unchanged. Its trajectory agrees by induction. We checked the first 60 crossings. In a separate control each departure duration is multiplied by (1+initial free)/(1+sender free after dispatch). At d = 0.30 this additional delay law changed B's decision on at least one landing in 2,856 of 30,000 pairs. The multiplier is illustrative.

## 2. A second transferable unit

[Two-unit dynamics](second.cpp) · [Counts](second.txt)

Two units start in flight with independently randomized initial positions and directions. Both can supply actual renewals. One returns immediately as before. Compare two versions of the second. In the control it also returns immediately. In the other version it becomes part of F on arrival and stays at the site until the next renewal. A ready clock can use it immediately. After renewal, return a whole unit from the pool. The extra unit thus affects the rate through the same free-share formula. The between-site travel law in both cases is unchanged. The arrival of the continuously moving feed while the extra unit is present ordinarily finds the clock unfinished and reflects. A coincident ready time gives priority to the waiting unit. The two roles are imposed, no particle identity is carried.

The preassigned random draws index successive trips on each channel. Changing A's progress leaves initial stocks, speeds, B, and both sequences of travel durations fixed. The next event is the earlier arrival or a funded renewal during a stay. Initial free stock is 776/1024 each, with δ = 32/1024 unless zero is specified. We assert at every event that local F equals initial stock minus local record plus the extra unit if present. The other unit is always moving. The test horizon is short enough for every required return to be funded. This experiment makes no extrapolation of the positive-cost rule after return failure.

At d = 0.30 over 16 time units, 28,896 of 30,000 changed runs differ in B's sequence of payment times by more than 1e−8 or in payment count. Counts alone differ in 7,324. In the independent block the corresponding numbers are 28,894 and 7,289. Both immediate returns give zero in the first sample. The original two-unit runs averaged 29.50 payments with a stay, 28.73 using the extra unit and 0.77 using the continuous feed. The payment totals therefore rely heavily on the extra channel. We did not establish that two units are necessary. The control comparing stock-dependent duration shows another way to carry an influence.

## 3. Where replacement stock enters

[Nearby stores](surroundings.cpp) · [Log](surroundings.txt)

The immediate return on the pair gives matched, alternating passage. Its long-run net transfer rate is zero while the unit keeps moving. This does not enforce a nonzero P1 log current between unequal ends. We keep that explicit limitation and test an additional channel to a finite store at each site. This is a separate one-unit study, starting at F = 832/1024, δ = 128/1024, store size F plus 1, 4 or 8. Store and site exchange a whole unit down the gradient at rate k times the absolute log of the stock ratio whenever the larger stock contains a unit. When both are below one that rule can block a nonzero request. Store transfers are instantaneous and require no additional moving stock in this approximation.

Sample independent exponential times while the stocks are constant. Recompute at every discontinuity. A funded clock can renew on its own, applying the same permanent debit. Every step checks the closed total including the neighbouring stores. Stop at the earlier of time 32 or failed return. Record whether the link survived and both clocks renewed at least once during [28,32]. In the control, set aside the same moving unit as inaccessible and run until 32. There the survival column denotes reaching the horizon, not link existence. No further stock is created.

At store size 4.8125 per side and k = 0.10 the connected test gave 9,686 joint successes and the control 2,696 per 10,000. At k = 0 in the connected version there were none. At high supply rates more renewals can be local and the pair may depend less on the link. The fraction depends strongly on the chosen endpoint and inventory. Conservation requires cumulative net imports to cover permanent losses beyond any available initial slack. It does not entail a source, a conductance or a viable transfer schedule.

## 4. Information during and after exchange

[Bit test](bit.cpp) · [Log](bit.txt) · [Long and stopped controls](persistence.cpp) · [Log](persistence.txt) · [Independent continuation](split.cpp) · [Log](split.txt)

Initialize A uniformly in its first half or half a cycle later. Keep B and all other inputs identical. No bit is added to the unit. Use the same train/test voting protocol as above on an independent sample of paired histories. Read progress in 12 bins with a separate ready bin. Other columns also test renewal counts or two-site readings, which require more access. The bit log gives paired standard errors conditional on training. The observation time is supplied to the experimenter. The decoder is retrained separately at each time and noise setting. This measures a recoverable distinction, not an autonomous message readout.

At time 16 the progress-only B scores with a stay are 0.647550 ± 0.001701 and 0.647130 ± 0.001307 in two seed blocks. Travel spread is ±20%, clock speed spread ±3%. The uncertainty scan hides a uniform timing displacement from the reader. At a ±0.5 displacement the score is 0.5430. In the long runs, cost is set to zero to avoid exhausting the finite supply. For equal rates and ±20% travel spread the time-512 B score was 55.62%, compared with 65.76% with identical rates and no travel variation. With ±3% speed spread and ±20% travel spread the time-512 result was 50.72% on 5,000 pairs. These examples do not give a physical lifetime.

At separation remove both moving resources, including one in residence, leaving F equal to initial stock less record. In the stopped control advance until ready. F is below one, so no renewal follows. In the active control immediately reassign the two whole units to private paths. Each unit now reflects from a passive end and visits only its own particle. The first residual time is uniform in [0,0.6], subsequent round trips have two independent legs of mean 0.30 and the specified relative jitter. Only B needs simulation after separation. Its returning unit supports a renewal on readiness and is sent back immediately. Check F plus record is unchanged, the return is funded and the two counterfactuals share identical post-cut delays. Neither former partner can affect the other after this cut.

In each of the two main post-cut blocks there are 30,000 training and 30,000 test pairs. At four time units after separation every B had completed at least one further renewal. The progress-only scores were 59.50% and 59.24%. After 16 more time units from the cut they were 53.51% and 53.50%. These are timed observer readings. The weaker late distinction does not demonstrate permanent storage, and the initial signal could be carried partly by differences in remaining F or counts as well as progress.

All proposed rules, controls and results remain in WORKSPACE.
