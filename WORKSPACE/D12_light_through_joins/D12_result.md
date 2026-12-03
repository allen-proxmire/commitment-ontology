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

**After the run (not registered).** The rms spread is set by a small tail, so two measures were added to the read: the half-width holding the middle 68% of the clean part, and the share of the packet lying in the clean band outside half to 1.5 times its median k. A pure stretch keeps the half-width at 4.6% of k. Further sets: T_j = 32 and 128 at k₀ = 0.2 (`d12_long.json`; both void by the edge check, 1.1 and 2.1 × 10⁻⁴), and k₀ = 0.1 and 0.05 at T_j = 64 with the packet and the line scaled (`d12_k01.json`, `d12_k005.json`). A set at T_j = 256 had the packet reach the end and was not kept.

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

---

# Second run — joins long against the wave's period (result)

Registration: the second part of [`D12_registration.md`](D12_registration.md), fixed before the run. Outputs `d12_p*_res.json`, pooled by `d12_pool2.py` (`d12_pool2_out.txt`); births alone in `d12_births_only_second_out.txt`.

**Outcome by the registered criteria: the stray share falls again.** At T_j = 512 it is 0.009 of its value at T_j = 64, the difference 7.1 s.e.; it falls at every step.

| T_j | stray share | of it, negative band | clean part's mean k ÷ (k₀/a) | half-width ÷ median: run, births alone | share beyond half to 1.5 of the median: run, births alone |
|---|---|---|---|---|---|
| 64 | 0.00110 ± 0.00015 | 0.00102 | 1.044 | 0.050, 0.051 | 0.027, 0.016 |
| 128 | 0.00023 ± 0.00003 | 0.00021 | 1.013 | 0.050, 0.049 | 0.013, 0.012 |
| 256 | 0.000061 ± 0.000009 | 0.000055 | 1.004 | 0.046, 0.050 | 0.009, 0.012 |
| 512 | 0.000010 ± 0.000002 | 0.000007 | 1.011 | 0.046, 0.044 | 0.003, 0.007 |

k₀ = 0.05 (126 places per wave at the start), H = 1/1600, N₀ = 8192, four histories each (seeds 301–304); births alone, twenty histories. Every joining time passes the edge check (share at the ends below 10⁻¹⁵). The floor with no births is 2 × 10⁻⁷. The runs last 2,450 to 3,920 ticks, the measured birth rate 0.93 to 0.64 of H.

- *The fall.* From joining time to joining time the stray share falls as T_j⁻²·³, T_j⁻¹·⁹, T_j⁻²·⁶ (each ± 0.3, consistent with one power): T_j⁻²·² ± 0.1 from 64 to 512. The births total the same in every run; the measured rate's change along the series moves the power by under 0.1.
- *The baseline.* At T_j = 64 the share, 0.00110 ± 0.00015, agrees within the errors with the first run's 0.00115 ± 0.00017 at about three times the measured birth rate (not registered; N₀, dt and the start differ).
- *The blur.* The half-width is births alone's throughout. The share moved further stands above births alone at T_j = 64 (0.027 against 0.016, births alone varying by 0.006 from history to history) and at or below it from 128 on.

**Reading.** At 126 places per wave the stray share falls as about T⁻²·² as the join is lengthened from half the starting period to the final period, to a part in 10⁵ for a fourfold stretch at T_j = 512, and what is left of the blur is the births' graininess. Light does not stand against the gradual join in this setting, at this wavelength. The share is not a function of the joining time over the period alone (at four starting periods, 0.00036 at 31 places per wave, a void set, against 0.000010 here).

**Limits.** One dimension; one wavelength and one birth rate; four histories a set; T_j = 512 only just outlasts the final period (503 ticks; the bands tell apart in half that); the measured birth rate and the runs' lengths vary along the series; the power is read from four points over a factor of eight in joining time and is not shown to hold beyond; a single pattern with no sea.

**A matched set at half the wavelength (after the second run; not registered).** k₀ = 0.1 (63 places per wave), T_j = 256, the rest as the second run (`d12_q256a.json`, `d12_q256b.json`; four histories): stray share 0.000055 ± 0.000007, against 0.000061 ± 0.000009 at 126 places per wave. At joins of 64 ticks the share rose by a half from 63 to 126 places per wave (0.00076 to 0.00115); at 256 ticks a rise is not seen (ratio 1.1 ± 0.2). Its parts still move opposite ways: the negative band's 0.000030 against 0.000055, the backward part 0.000024 against 0.000004. Two wavelengths, one joining time.

**Light across joins that overlap (after the second run; not registered).** k₀ = 0.05, T_j = 200, nominal H = 0.0053 (the setting of run D11's fourth run: a join of 0.4 of the expansion time, a third of the places in mid-join), four histories (seeds 501–504; `d12_ov200a.json`, `d12_ov200b.json`): stray share 0.00010 ± 0.00002, the clean part's mean k 1.003 of the pure stretch's, half-width over the median 0.042. Light crosses overlapping joins as separate joins of that length would by the second run's power (about 0.0001); no matched set.
