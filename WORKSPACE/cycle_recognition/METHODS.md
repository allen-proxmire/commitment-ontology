# Cycle progress, delivery timing and accessible records

[Plain report](CYCLE_RECOGNITION.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md) · [Previous controls](../unclocked_supply/METHODS.md)

Run `sh verify.sh` using g++ with C++17, Python and NumPy in the repository. The script builds in a temporary directory, repeats all experiments, compares the five logs, and regenerates [the chart](timing.svg) with [figure.py](figure.py). Numerical last digits can depend on platform. This is an exploratory study, with independent seed blocks for replication. The results of separate tests with different inputs are not a common accuracy scale.

## 1. Continuous cycles and what can survive

[Event engine](cycle.hpp) · [Initial parameter scan](survey.cpp) · [Scan output](survey.txt)

Let x be progress from 0 to 1 and s an isolated speed. Each clock begins independently and uniformly distributed in x, with s uniform in 1 ± 0.03 in the main comparisons. An isolated clock with s = 1 completes one cycle per time unit. Following the C2 free-share dependence, use dx/dt = s(F/P)/0.6. The default local working stock P is 2.5 including one already engaged unit, so F is normally 1.5. We treat a separate operating reserve, an outgoing supply and retired receipts as outside the working stock. The conceptual distinction and its physical implementation remain assumptions.

Every successful renewal replaces one held unit, records 0.5 and releases 0.5 to F. A finite adjacent store immediately supplies another 0.5 in the baseline. Each renewal before the sending cutoff also dispatches a separate whole unit. The two ends of a pair send to one another. Flight time is uniform about d with half-width 0.03. Independent trip variation and the initial states use a seeded generator. Arrival starts a temporary response lasting w. The incoming unit exits to an inert account after handling, except that in the added-supply control it is available during handling. The simulations assume an available channel to the intended neighbour, rather than deriving the persistence of that channel between flights.

- Rule 1 temporarily holds one local unit. F = 0.5, giving speed s/3. If progress reaches one with less than one free, it stays ready. When the hold ends the renewal occurs immediately. No accumulated overshoot is awarded during the wait.
- Rule 0 leaves the local clock unchanged. Rule 2 holds half a unit and allows payment at F = 1. Rule 3 makes the delivered unit available, so F/P = 2.5/3.5 during handling.
- Rule 4 is a mathematical control. It keeps the one-third speed but permits payment despite the shortage, deliberately relaxing the funding constraint. It is not a proposed funded transition.

Time advances to the next arrival, release, completed progress or end of the interval. First release expired holds, then handle arrivals, then process funded renewals. The engine checks that the one-flight and one-response limits are respected. The default ledger starts each endpoint with 2.5 working, 64 for replenishment and 128 for dispatch. At the end of preparation, after n renewals, m launches and k deliveries, the corresponding balance including records and receipts is 2.5 + (64 − n/2) + n/2 + (128 − m) + k. The sum over both places is conserved. No record is recycled.

The survey scans 12,000 trials per row. Its 24-bin distance is the empirical total variation distance of two histograms, biased upward at finite sample size. It is exploratory. The main comparison uses a moderate response duration w = 0.30, d = 0.15 and a 3% speed spread from the scan, not the strongest duration tested. End direct dispatches after 16 nominal cycles. Wait until 16 + d + 0.03 + w + 0.001 so that all in-flight units have landed and all locks have cleared. Continue both clocks normally during that interval. At this point all default clocks have the same working supply. Previously spent reserves and cumulative records can differ. Neither is consulted for recognition.

### A reason to distinguish slowing from waiting

If initial phases are independent uniform variables and the entire history of future rates is independent of them, adding any integrals of these rates modulo one preserves the independent uniform phase law. This remains true even for correlated external rates. It follows by conditioning on the histories and translating two uniform circles. This argument fails if the cycles themselves determine the times of future pulses. It also fails if a waiting boundary maps many starting phases to one result.

For s = 1 and w = 0.30 a lock permits 0.10 progress. Any arrival at x between 0.90 and 1 leaves the next payment fixed at release. The interval of x values collapses to a single outcome. A pure slowdown preserves differences across an isolated pulse. In the feedback network a rate-only interaction can still have an effect. The examples support the waiting mechanism without proving it necessary.

## 2. Separate evidence from use

[Classification](receipt.cpp) · [Output](receipt.txt) · [Two actual offers](meeting.cpp) · [Counts](meeting.txt)

Each trial generates two independent former pairs A–B and C–D. A is the receiver, B the former sender and D the stranger. The main feature scores use A and B or A and D in paired replays. No sender ID enters a feature. A silent interval advances phase modulo one at each isolated speed. The next sender renewal occurs after (1−x)/s. The alternate two-hop route has total flight time equal to the indicated mean plus two independent uniform deviations in ±noise. The two counterfactual deliveries use identical delays in the classification test. No copied phase, time or event log is carried. The receiver's state just before delivery is obtained by advancing its own phase for the full waiting and flight interval. Default top-ups allow isolated intervals to be evaluated analytically. The time bound and starting reserves cover these continuations.

The diagnostic called ideal in the log uses the binned difference of the two cycle positions modulo one before the sender renews. It is a specified feature and does not represent a mathematical upper bound. The arrival column uses only A's binned position z at receipt. The half test records z ≥ 0.5. The wait test asks whether (1−z)/s is less than w/3. This is the actual waiting condition for a full lock after arrival, applied as a common probe across preparations. Reading a bin, remembering an outcome or building the classifier inside a particle would require further assumptions.

Each feature is trained on N cases per class. A bin votes for the class more often seen in training, with a tie receiving half credit. Score a fresh N trials using the average of the two correctness scores within each trial. Standard errors are empirical paired standard deviations divided by the square root of N, conditional on training. The main seed 200124 and repeat 1000021 each use 100,000 training and 100,000 test trials. The 24-bin arrival scores are 0.595485 and 0.596355, each with standard error about 0.00108. The break cutoff variation is uniform in 14–18. The reset control replaces both phases with independent uniforms after preparation. The other response rules and parameter variants are comparisons, not independent replications of a single hypothesis.

For fixed speeds a delay L between preparation and access adds (s_A−s_B)L to the initial phase difference modulo one. Equal speeds preserve it. For distributed speeds the effect can weaken or reverse with L. The measured curve need not be monotone. The 32-cycle arrival score is 0.503635 and the 60-cycle score is 0.502417 in the main sample.

### Actual access without classifying

The two-offer experiment has no trained reader. Both senders use their next renewal after access opens and independent two-hop delays. Offers wait outside working stock until accepted or expired. At each receiver renewal accept the earliest live offer, if any, and stop scoring after the first acceptance. The interval is closed at arrival and open at expiry. The accepted unit replaces the unit that would otherwise have been drawn locally. An unused unit retires. Two offers are accounted for as used plus retired. The code evaluates only until the first use or both expirations. It does not model subsequent dynamics. This admission rule is distinct from the temporary lock used during preparation and for the waiting diagnostic.

The swapped replay exchanges the two senders' progress alone at the end of preparation, keeping their speeds and flight draws fixed. It is a causal intervention on the simulation. The main fresh trial block used seed 521314. The second used 1724314. Counts of possible uses for the two candidates include cases where both would be eligible, and must not be summed as mutually exclusive winners. The 50,498 and 35,232 wins are 33.67% and 23.49% of all trials. Among the 85,730 trials with any acceptance, 58.90% went to B. None of these percentages measures identification accuracy.

## 3. Whole refills, with all released fractions available

[Modified funding](refills.cpp) · [Output](refills.txt)

Let the record debit be 1/q, q in {2,4,8}. Start with F = 2−1/(2q). At renewal draw one and immediately return 1−1/q to the same pool. If the unencumbered remainder is below one, draw exactly one from the finite refill reserve. In terms of completed renewals n, the resulting F is 2−(0.5 + (n mod q))/q outside holds. This is the explicit recurrence checked at every update. The whole reserve has supplied floor(n/q) units, so F + n/q + reserve is constant. Launches and receipts still balance across each pair. During a lock subtract one from the free numerator and leave total P at the pre-lock value 1+F. The speed between events uses this instantaneous share. The model gives no independent derivation of the on-demand reserve. In particular this is not a proof of the P1 ratio flow for arbitrary supply pairs.

After the final releases, continue analytically until each next sender renewal and each potential receiver renewal. A restricted subset requires equal n modulo q at A, B and D. The matched counts are conditional on the histories, so also report all starts. For the asynchronous cutoff variant each endpoint independently stops dispatching uniformly between times 15 and 17. Evaluate the cleared state after the latest possible release. Cohort totals in the last columns cover all four clocks before testing, repeated in the subset row for reference. The short-route asynchronous result is 31,573 former versus 23,752 stranger in 100,000 trials. The matched subset has 5,722 former versus 4,662 stranger, with 12,087 unused. At mean travel 0.90 the matched counts become 5,846 versus 6,495.

## 4. Phase noise and repeated circulation

[Noise model](retention.py) · [Results](retention.txt) · [Earlier loop](../unclocked_supply/loop.py)

Restrict the earlier loop to its one-excitation sector. The two initial states differ by which of eight incoming carriers is occupied, first or fifth. The receiver and three rotating storage positions are initially empty. The transfer probability p = 0.5892513 comes from the earlier [outlet calculation](../live_routes/outlet.txt). Each lap preserves the ongoing swap index. The three possible phase settings are 0, π/2 and π. The reduced simulation matches all 192 prior noiseless bank scores within 0.00000006.

Evolve the difference of the two density matrices. After each lap replace a fraction f of it by its diagonal in the site basis, modeling an unread environmental observation with probability f. An optional common loss probability multiplies this difference by 1−loss because both histories give the same lost vacuum weight. For the bank, take the 4-by-4 submatrix and include the local vacuum difference, the negative trace of that block. The equal-prior optimal success is one half plus one quarter of the sum of absolute eigenvalues including the vacuum contribution. Check monotonicity of distinguishability for the full accessible loop. The bank alone can lose and regain a signal.

At f = 0.01 with no loss all three phase settings give bank scores within 0.000001 of chance by lap 4,096. This is one particular open-system model with no empirical calibration. No claim is made that all environmental coupling destroys records. The environment is unobserved. For a separate isolation estimate, one bank position holds the accessible difference p² after the first lap. Disconnect it and apply independent symmetric bit errors with probability e per lap. After L more laps, the advantage over guessing is p²(1−2e)^L/2. This assumes a switch, protection and its error rate. Neither isolation nor C3's permanent record follows from circulation alone.

These tests remain exploratory work in WORKSPACE.
