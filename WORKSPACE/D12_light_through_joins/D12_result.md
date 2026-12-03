# D12 — light across places in mid-join (result)

Registration: [`D12_registration.md`](D12_registration.md), fixed before the run. Script `d12_run.py`; outputs `d12_out_registered.txt` (the registered run as first printed), `d12_out.txt` and `d12_res.json` (the same run with the measures added afterwards; the registered figures are identical).

**Outcome by the registered criteria: between.** The control scrambles; at T_j = 64 the stray share and the redshift meet the lines for clean, and the spread in k does not. No registered joining time is clean.

| T_j | stray share | clean part's mean k ÷ (k₀/a) | rms spread ÷ pure stretch's | overall mean \|k\|/π |
|---|---|---|---|---|
| 0 (linked whole, empty) | 0.549 ± 0.003 | 6.9 | 210 | 0.376 |
| 1 | 0.533 ± 0.007 | 6.6 | 203 | 0.370 |
| 4 | 0.498 ± 0.002 | 6.1 | 200 | 0.336 |
| 16 | 0.099 ± 0.002 | 1.75 | 80 | 0.080 |
| 64 | 0.00062 ± 0.00006 | 1.036 | 6.3 | 0.0165 |

Four histories each (seeds 201–204), k₀ = 0.2 (31 places per wave at the start), stretch a = 4; a pure stretch gives mean |k|/π = 0.0159. Norm kept to the six figures printed.

- *Control.* Places linked whole and empty throw 55% of the packet out of the forward band, and the overall mean |k| is 0.376π: run G11's figure for empty births on the earlier walk was 0.377π. The run can tell.
- *Stray.* It falls from 0.50 at T_j = 4 to 0.0006 at T_j = 64. Lines: below 5% at 64, met; not rising from 16 to 64, met by the figures as found (T_j = 16 is void by the edge check, below).
- *Redshift.* At T_j = 64 the clean part's mean k is 1.036 of the pure stretch's and its median 0.99. Line: within 10%, met.
- *Spread.* 6.3 times the pure stretch's at T_j = 64 (5.3 to 7.9 by history). Line: below three times, not met. The line could not have been met at this size by any way of carrying: births alone give 14 times (below); the registration's "about doubles" was wrong.
- *Edge check.* At T_j = 4 and 16 the share within 50 places of an end is 3 × 10⁻⁴, above the 10⁻⁴ line, so by the registration those two joining times are void; the share is small against their stray of 0.50 and 0.10. T_j = 0, 1 and 64 pass in the mean.

**After the run (not registered).** The rms spread is ruled by a small tail, so two measures were added to the read: the half-width holding the middle 68% of the clean part, and the share of the packet lying in the clean band outside half to 1.5 times its median k. A pure stretch keeps the half-width at 4.6% of k. Further sets: T_j = 32 and 128 at k₀ = 0.2 (`d12_long.json`; both void by the edge check, 1.1 and 2.1 × 10⁻⁴), and k₀ = 0.1 and 0.05 at T_j = 64 with the packet and the line scaled (`d12_k01.json`, `d12_k005.json`). A set at T_j = 256 had the packet reach the end and was not kept.

*Births alone* (`d12_births_only.py`, forty histories a set): the same births with no step at all, a new place taking the midpoint of its neighbours, the packet read on the final line. This is what the graininess of births gives under ideal carrying.

| k₀, T_j | stray | of it, negative band | rms spread ÷ pure | half-width ÷ median: run, births alone | share beyond half to 1.5 of the median: run, births alone |
|---|---|---|---|---|---|
| 0.2, 16 | 0.099 | 0.019 | 80 | 0.18, — | 0.118, — |
| 0.2, 32 | 0.0102 | 0.0009 | 24 | 0.09, 0.100 | 0.063, 0.057 |
| 0.2, 64 | 0.00062 | 0.00034 | 6.3 | 0.14, 0.082 | 0.054, 0.042 |
| 0.2, 128 | 0.00036 | 0.00011 | 3.7 | 0.09, 0.067 | 0.013, 0.030 |
| 0.1, 64 | 0.00076 | 0.00065 | 6.4 | 0.062, 0.054 | 0.030, 0.019 |
| 0.05, 64 | 0.00115 | 0.00106 | 9.5 | 0.051, 0.047 | 0.022, 0.009 |

(Run: four histories; births alone varies by history with a standard deviation of 0.04 in the half-width and 0.014 in the share at k₀ = 0.2, T_j = 64, and gives an rms spread of 12 to 16 times the pure stretch's.)

- *The blur is the births'.* At T_j of 32 and more, the core's half-width and the share moved further are what births alone give, within the scatter of four histories; the run's rms spread is below births alone. The widening falls with wavelength (0.14, 0.062, 0.051 at 31, 63, 126 places per wave) as births alone do (0.082, 0.054, 0.047). The share moved further falls from T_j = 16 to 128 (flat between 32 and 64) and with wavelength; at k₀ = 0.05 it stands above births alone (0.022 against 0.009).
- *The stray share stalls and rises with wavelength.* From joining time to joining time it falls as T⁻³·³ (16 to 32), T⁻⁴·⁰ (32 to 64), then T⁻⁰·⁸ (64 to 128), the backward part 0.00024 at both 64 and 128 (T_j = 128 is void by the edge check, so the stall may be the line's end). At T_j = 64 it rises with wavelength: 0.00062 ± 0.00006, 0.00076 ± 0.00013, 0.00115 ± 0.00017 at k₀ = 0.2, 0.1, 0.05, the negative band's part 0.00034, 0.00065, 0.00106 while the backward part falls.

**Reading.** At k₀ = 0.2 in one dimension the gradual join does not scramble light: the fault that excluded empty births is gone once a join lasts some tens of ticks, and the redshift is the pure stretch's within 4% in the mean and 1% in the median. The blur in wavelength that is left is what the graininess of births gives at tens of places per wave, with ideal carrying or with this join. What belongs to the join is a stray share of about 0.1% for a fourfold stretch, most of it in the negative band at long waves, which at a fixed joining time rises with wavelength. The registered line for clean was not met, on a spread that births alone exceed.

**Limits.** One dimension; one birth rate; four histories a set; waves of 31 to 126 places, where light has some 10²⁸ or more; joins of at most 128 ticks, against the 10³⁵ or more the cold sea asks, so the joins here are short against or comparable to the wave's period and a join long against the period is barely reached; a single pattern with no sea; trends in joining time and wavelength rest on three or four points and are not fitted. Open: whether the stray share falls again when the join is long against the wave's period (k₀ = 0.05 with T_j of 256 or more on a longer line).
