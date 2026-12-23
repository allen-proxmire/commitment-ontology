# Calculations, controls and reproduction

[Plain-language report](PATH.md) · [Earlier methods](../three_way/METHODS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

## Common experiment

One whole contains 1,024 parts. A site begins with 776 parts plus any visitors. Its progress $x$ runs up to one at speed

$$r(f)=\frac{7}{3}s\frac{f}{1+f},$$

where $f$ is free possibility in wholes and $s$ is uniform from 0.97 to 1.03. Initial progress is uniform on $[0,1)$ except in prepared tests. At completion the site needs a whole visitor and enough fractional stock to pay 32 parts. It resets progress, increments count $n$, and ordinarily sends all visiting wholes out. Replacing the previous engagement leaves a net 32 parts in record. The code checks free, queued, travelling and recorded amounts together. The witness has its own balance check. Travel costs, the detailed full flow law and a price for sensing are outside this model.

Unless otherwise indicated the line starts with two units per link. Initial directions are independent fair choices. Remaining travel time is a uniform fraction of a fresh trip. A trip on a directed link has a uniform duration between $0.8d$ and $1.2d$. Copies share the draw for each successive trip on the same directed link. Diverging histories can use those draws at different times. For each condition combine the two seed blocks in its log unless training and testing are separated. These are simulated frequencies under chosen distributions.

At time 6 the changed copy moves the center forward by half a cycle if below halfway, backward otherwise. Define the change $e_i$ as the difference in $n_i+x_i$ between the two copies. We require $|e_i-e_j|\le 1/8$ on every link at time 14 for relative recovery. A common shift passes. For the regular pattern, check each site's last three payments by time 14 separately in the unchanged copy. At each, the incoming count from each neighbour must equal one. The sites need not renew simultaneously. Neither score implies permanent stability.

## Incoming and outgoing paths

[entry.txt](entry.txt) uses the most recent admitted arrival time on an incoming path. While that visitor is still present and the specified interval has not elapsed, duplicates bounce at once. Admission after clearance adds the new whole to usable stock. Payment clears all visitors, so an old timestamp cannot block an empty entrance. Mode 21 directs each outgoing unit independently by coin. Mode 22 splits as evenly as possible, assigning an odd remainder by coin. At the longest interval all 131,708 duplicate attempts in mode 21 bounced. This supplies a physical interpretation of a reserved place while occupied. It assumes a path can block another unit.

[census.txt](census.txt) counts arrivals to any interior site already holding one visitor in the original reserved model from time 6 onward. With $d=0.40$ after a kick, when the candidate's link had zero other units moving and the opposite link had one, the receiver accepted 15,239 times and rejected 181. These are events within histories. To see the ambiguity, take a left arrival. If the held visitor is from the left, the right neighbour can hold the other right unit. If it is from the right, the left neighbour can hold the other left unit. Both assignments preserve two per link and the same moving counts. The receiver would need additional information to apply the duplicate rule in all cases.

[mouth.txt](mouth.txt) uses mode 20. At payment all visitors leave usable stock. For a two-exit site the $k$th launch occurs at $t+k\Delta$, beginning with $k=0$. Select the entrance with fewer previous outward launches of age less than $\eta$, breaking ties by coin. The rule ignores incoming origin. Endpoints have only one path and send immediately. Scheduling these launches at payment is valid here. At most eight units leave, so $7\Delta+\eta\le0.34$, shorter than the minimum time to the next local renewal, $1/((7/3)1.03)>0.41$. Each flight lasts longer than the maximum visibility of 0.06. No fresh decision depends on a future arrival. A scheduled unit remains unavailable until arrival.

For exactly two departing units, the first chooses freely. With $\eta\le\Delta$ the second chooses freely too, giving probability $1/2$ of a split. For $\eta>\Delta$ the first is still visible and the second takes the other path. Larger batches may repeat paths. The program tests the cutoff with a numerical tolerance of $10^{-10}$. The 0.40 comparison also had 1,189 of 2,000 regular in **both** copies with the longer window, versus zero with the short one.

[exits.txt](exits.txt) tests the information needed at departure without explicit spacing. Among 4,000 random starts at $d=0.40$, independent choices gave zero regular lines. Choosing by outward traffic counted only before the group started gave one. Updating after each departure using only the current group gave 3,099. Including older flights also gave 3,099. Following the less crowded choice with probability 0.9 and otherwise tossing a coin gave 1,222. These are modes 14 through 17 and 19. Mode 18 restricts older flights to age 0.08. [form.txt](form.txt) independently checks even splitting (13) against coins (14). Initialization 0 means two units per link, 1 random allocation, 2 all on a single random link. With even splitting, 2,773 of 4,000 single-link starts became regular at 0.40.

### When can we remove a reservation without changing the times?

[free.txt](free.txt) switches rules at time 6. Mode 0 allows one shared place, 2 reserves one per neighbour, 4 pools two at an interior site, 8 pools two and divides a pair, 12 accepts everything and returns by origin. With prior mode 2, changing to unrestricted even splitting (13) matched the continuing mode 2 in 3,994 of 4,000 undisturbed runs at 0.40. The comparison checks each payment time within $10^{-9}$, final counts, progress, stock, held origins and total flights. It does not compare pending arrival times. Agreement across both copies fell to 2,834. Recovery fell from 3,202 to 2,796.

[bounds.txt](bounds.txt) gives a sufficient condition. Start with one payment at each site and one unit sent each way on each link. Let $t$ be a site's last payment and $a,b$ the next arrivals from the two sides. Let $u,v,w$ be its rates with zero, one and two visitors at fractional stock $(776-32k)/1024$ after payment $k$. If both arrive in this cycle with no other arrival, integrating the three successive rates gives

$$t'=\frac{1+ut+(v-u)\min(a,b)+(w-v)\max(a,b)}{w}.$$

For an end use $w=v$ and repeat the single arrival. The expression increases with every time argument. Iterate lower and upper bounds $L,H$ using the shortest and longest trips $l,h$ respectively. For each directed link from $j$ to $i$ require

$$L_j+l>H_i,\qquad H_j+h<L'_i,\qquad L'_j+l>H'_i.$$

These inequalities put the current arrivals inside the intended cycle and the next ones beyond it. By induction both rules receive the same set, pay together across copies, and send one each way. This argument concerns instantaneous even splitting. With $d=0.40$ and a 0.10 lead at center, all 2,000 speed draws passed through twelve rounds with travel variation of ±1%. At ±20% none certified six rounds, although all 2,000 sampled schedules actually matched for twelve. Failure of a conservative bound is inconclusive.

## Witness, then reader

[witness.txt](witness.txt) starts A and B just paid, each sending one unit. A begins at 0 or at −0.10. W starts at time zero. The A-to-B unit visits it halfway through the selected journey. W uses no other supply. The transit calculation includes the stop once and adds its waiting time to the ordinary flight. The simulator can compute this stop in advance because W evolves autonomously between ordered visits. Route 0 is the first trip, 1 the second, −2 every trip. The columns paid_A and paid_B denote W's payments in ordinary and early histories, respectively. Recovery must hold at nine samples from 12 to 14, spaced by 0.25. In 2,009 of the 2,011 changed one-pass cases at wait limit 0.12, A and B also matched their respective payment counts at time 14. All 2,011 had an overlapping interval after payment 13 and before 14.

Let $u,v$ be W's initial rates without and with a visiting unit, $t$ its arrival time and $h$ the waiting allowance. W pays exactly when its initial progress satisfies

$$x\ge\max(0,\min(1,1-ut-vh)).$$

The implementation checks this event on each one-pass run. With no clipping, starting 0.10 early changes the threshold by $0.10u$. The expected count of altered outcomes was about 2,012.3. Observed was 2,011. With equal prior odds the best accuracy using only this binary payment on the sampled histories is $(7593+20000-5582)/40000$.

[probe.txt](probe.txt) and [read.txt](read.txt) reuse those histories. A separate whole is supplied to the reader at time 14. It circulates between visits and returns to the reader after each. W has reached the progress limit without another visitor. The initial read visit triggers immediate payment. One timed return after 0.50 gives overlapping waits across different speeds. After 1.25 every witness is ready, so the waits are all zero.

For the three-visit test let $k=0$ or $1$ be the unknown earlier payment count. Let $u_k,v_k$ be rates with speed multiplier set to one at stock $[776-32(1+k)]/1024$ without and with the visiting unit. The return intervals from release are $g_1=0.25$ and $g_2=0.95$. Progress never reaches the cap before either return over the allowed speeds. For measured waits $X,Y$,

$$s(g_1u_k+Xv_k)=1=s(g_2u_{k+1}+Yv_{k+1}).$$

Eliminating the unknown speed gives two predictions, one for each possible prior payment count,

$$Y_k(X)=\frac{Xv_k+g_1u_k-g_2u_{k+1}}{v_{k+1}}.$$

Choose whichever is closer to the observed second wait. Across the speed range the first wait is between 0.4909 and 0.5395. The two straight lines stay more than 0.00952 apart on that interval. Their slopes are under 1.007. Rounding both waits to 0.005 introduces at most $(1+1.007)0.0025$ error relative to the correct line. This bound alone does not guarantee a perfect score at 0.005. The reported perfect score at that resolution is empirical. At 0.002 the corresponding bound is below half the separation. Only the measured waits are rounded. The return intervals themselves are exact. No extra payment or unknown initial stock is allowed.

## Return gaps and distance

[detect.txt](detect.txt) uses the reserved model, trains on 8,000 balanced pairs of ordinary and altered histories, then freezes the more frequent class for each bin, defaulting to ordinary on ties. Testing uses 8,000 fresh pairs. The reported rows use two sites, uncertain flag 1, feature 4. The first due B payment after an independent uniform trigger between 6 and 9 resets progress without debit. B either releases as usual (1) or holds until next renewal (2). At each arrival from B between 6 and 14, A can read $n+x$ just before admission. Successive differences are binned in eighths, saturating at 14 with 15 reserved for missing data. The learned feature stores the minimum and maximum bins. Other features use the first gap, first three, next three, or final clock reading.

[memory.txt](memory.txt) uses fixed rules on the same test pairs. Feature 0 flags a repeated integer reading. Feature 2 flags any successive difference of at most four in the clock readings rounded down to eighths. The comparison can be streamed by counting ticks since the last arrival, saturating at five, with a first-arrival state and a persistent alarm. Seven counter states fit in three bits plus one alarm bit. Feature 0 only needs a tick-since-arrival flag plus initialization and alarm. This is a logical storage comparison. Sensing, the learned table, and physical memory costs are unpriced. The detector is an observer of possible local readings.

[reach.txt](reach.txt) uses the reserved rule on 5, 9 and 17 sites. A loop transfers one unit from each outermost line link to the closing link. Geometry 0 is a line, 1 a loop. Total travelling plus held units equal twice the line's number of links. Shift magnitudes are 1/16, 1/8, 1/4 and 1/2, with the same direction convention as the half-cycle test. Take the largest absolute change on either side at each distance across 32 quarter-unit samples, then average over 1,000 runs. A check excludes propagation earlier than 0.32 time units per link. Finite sampled peaks can miss short excursions.

## Reproduce

Use the [base commit](https://github.com/allen-proxmire/commitment-ontology/tree/47f2ff084c3bae67ecc761d8a5f72091027d30f4) with this directory under WORKSPACE. From the repository root run `sh WORKSPACE/incoming_path/verify.sh` using Python 3 and a C++17 g++ compiler. The script generates a temporary header from the prior studies, builds thirteen programs and compares their logs and the SVG byte for byte. Each log shares its base name with its C++ source. The SVG is generated from the departure experiment. The archive contains this study and instructions for obtaining the base versions.
