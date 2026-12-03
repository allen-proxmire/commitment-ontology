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
