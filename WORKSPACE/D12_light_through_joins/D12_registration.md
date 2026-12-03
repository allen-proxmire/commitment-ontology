# D12 — light across places in mid-join (registration, before the run)

**Question.** Under the gradual join (chosen, candidate: a new place's relations grow in, the links through it at α, its neighbours' direct link at 1 − α²), a new place starts with nothing of a passing pattern and carries α times its neighbours' amplitude only once the pattern has adjusted to it. Run G11 found that a place born empty and linked whole at once scrambles ordinary light, and that a place born carrying the mean of its neighbours does not; that was on the earlier walk, with places born whole. Does light cross a line growing by gradual joins as cleanly as a pure stretch? If not, the gradual join fails on the clean redshift of distant light.

**Set-up** (`d12_run.py`; the step and the join are `../D11_horizon_bath/d11_run.py`'s, path Q). A line of N₀ = 1024 places, open ends, the massless step H = σ_x sin k + σ_z r(1 − cos k), r = ½, flow by Taylor series (order 10, dt = ⅛, so that T_j = 1 is a smooth step and not a staircase). One packet in the positive band at k₀ = 0.2 (G11's light), width 60 places in |ψ|², moving right from the quarter point (so that it ends more than a thousand places from the far end). Each settled link splits at rate H = 1/400 per tick until the line holds 4N₀ places (stretch a = 4, as G11); a new place enters with zero amplitude and joins over T_j with a smooth step. When the last join has settled the line is even and the packet is read in k.

Joining times T_j = 0, 1, 4, 16, 64 ticks, four histories each (seeds 201–204). T_j = 0 is the control: the place linked whole at once and empty, G11's excluded rule.

**Read.** The share of the packet in the positive band at 0 < k < π/2 ("clean"); the rest ("stray": the negative band, the positive band moving backwards or at k ≥ π/2, half the k = 0 bin); the clean part's rms spread in k against the pure stretch's (the starting spread over a); the mean k of the clean part against the pure stretch's k₀/a = 0.05; the overall mean |k|, for G11's figures (0.064π to 0.018π for the mean rule; 0.377π and 37% above π/2 for empty births).

**Criteria, fixed before the run** (means over the four histories).

- *The control must scramble:* stray above 20% at T_j = 0. If not, the run cannot tell and is void.
- *Clean at a given T_j:* stray below 5%, the clean part's mean k within 10% of k₀/a, and its spread in k below three times the pure stretch's (random births stretch the packet's own stretch of line by 4 give or take about 7% in one history, 3.5% in the mean of four, which alone about doubles the spread).
- *Light passes clean:* clean at T_j = 64 (the joining time of run D11), with the stray share not rising from T_j = 16 to 64. Rising and falling are judged only where the stray share exceeds 1% and the difference exceeds the standard error over the four histories; below 1% at both it counts as flat, and flat does not fail. Then the rate at which stray falls with T_j is reported, since light crosses far more than one fourfold stretch.
- *The gradual join fails on light:* stray above 20% at T_j = 64, or stray not falling between T_j = 4 and 64.
- *Between:* reported as found, with the least T_j that is clean.

**Checks in the run.** Norm kept; less than 10⁻⁴ of the packet within 50 places of an end, else that joining time is void; with no births the packet reads clean to 10⁻⁷ after 200 ticks and moves at the step's speed (done).

**Limits known in advance.** One dimension; one wavelength; one birth rate; a single pattern with no sea; births only on settled links (on the last step of growth the leftmost picks are kept, a handful of some 3,000 births); the read is after the joins settle, so it says what the joins leave, not what the light looks like in mid-join.

---

# Second registration — joins long against the wave's period (before the run)

**Question.** The first run left one thing against the gradual join: at a fixed joining time of 64 ticks the stray share rose with wavelength (0.00062, 0.00076, 0.00115 at 31, 63, 126 places per wave), most of it in the negative band. Every join there was short against, or comparable to, the wave's period; for light the join is far longer than the period. Does the stray share fall again once the join outlasts the period?

**Set-up.** As before (`d12_run.py`, path Q), with: k₀ = 0.05 (126 places per wave at the start, 503 at the end; periods of 126 and 503 ticks; the gap between the bands is 2k, so the time for the bands to tell apart is half the period, 63 to 251 ticks), width 240 places, N₀ = 8192 growing to 32768, the packet started at 3N₀/8 (by the birth schedules alone the runs last about 2,400 to 3,900 ticks and the packet ends 13 or more of its widths from the far end, with no backward light near the near end), dt = ¼ (with no births over 3,900 ticks: norm to 5 × 10⁻¹⁵, stray 2 × 10⁻⁷, the floor). The birth rate is lowered to H = 1/1600, so that few places are in mid-join at once (H T_j = 0.04 to 0.32) and the question is kept apart from that of overlapping joins. Joining times T_j = 64, 128, 256, 512, four histories each (seeds 301–304). T_j = 64 is the baseline at this birth rate. The same births with no step (`d12_births_only.py second`, twenty histories a set) are run beside it.

**Read.** The stray share and its parts (negative band, backward, k ≥ π/2), as before; the half-width and the share moved further, beside births alone.

**Criteria, fixed before the run** (means over four histories; the s.e. of a difference is √(s.e.₆₄² + s.e.₅₁₂²), unpaired).

- *A joining time counts* only if less than 10⁻⁴ of the packet lies within 50 places of an end in the mean; else it is void.
- *The stray share falls again:* at T_j = 512 it is below half its value at T_j = 64, the difference more than three s.e. Then the loose end is closed in this setting, and the fall from 64 to 512 is reported.
- *It does not fall:* at T_j = 512 it is not below half its value at T_j = 64, and not below that value by more than two s.e. Then the join leaves a share that longer joins do not remove at this wavelength: against the gradual join for light.
- *Between:* anything else, reported as found. If T_j = 512 is void, a fall at T_j = 256 by the first line closes the loose end, and anything else at 256 reads between. Secondary read: whether the share falls at every step, 64 > 128 > 256 > 512.

**Limits known in advance.** One dimension; one wavelength and one birth rate; T_j = 512 only just outlasts the final period; four histories; the measured birth rate falls with the joining time (about H/(1 + 2HT_j), births being on settled links only), so the runs' lengths and the overlap of joins vary along the series; lowering the birth rate changes two things at once against the first run (overlap of joins and the stretch per period), so a difference from the first run's 0.00115 at T_j = 64 is not read as either alone.
