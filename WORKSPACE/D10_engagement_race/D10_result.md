# D10: which engager takes a pattern: a race at C8's own rates (2 Dec 2026)

Not registered: a desk run; no ruling rests on it (C8's wording is the question it raises). Lead 1 of kastner_inspiration.md: can C8's "which engager takes it is drawn from |a|² at the engagers' places" follow from C8's own contact rule, as Kastner gets |a|² from two factors of the coupling?

**C8's contact, per engager.** A pattern's amplitude a(e_i, t) at engager i's place, coupled by V_i to a final state of width Γ_i. For |V_i| < ħΓ_i/4 the contact leaks the pattern's norm into engager i at

J_i(t) ≈ R_i |a(e_i, t)|², R_i = 4V_i²/(ħ²Γ_i),

from the slow eigenvalue λ ≈ −2V²/(ħ²Γ) of λ = −Γ/4 ± √((Γ/4)² − (V/ħ)²).

**Three readings compared.**
- *Race:* engager i fires first with chance P_race(i) = ∫ J_i dt. The hazard is the flux over what survives; the Born identification (chance = possibility there) is applied to the flow of norm.
- *Draw clause alone:* the time of engagement from the total rate, then the engager drawn from |a(e_i, t)|² alone.
- *With line weight:* the engager drawn from R_i |a(e_i, t)|². This reads C8's two clauses together ("at the weight of its line shape" and the draw), and it is the fairer reading of C8's text.

Standard quantum mechanics with absorbing detectors gives the race, through the Born rule applied to the detectors' final states.

**Setup.** 1D step H = sin k σ_x + (m + r(1 − cos k)) σ_z on a ring of 60 places (r = ½). Each engager is a two-component final state centred on the pattern's level, coupled at one place. The flux is computed exactly; no sampling. The final states are centred on the pattern's level only in case A. In B and C the packet's energy (about 0.63) is off the final states' lower part (−0.7) by more than Γ, so R_i is not the actual rate there; the comparisons hold because the engagers differ only in V.

**Results.**

| case | \|a\|² at the engagers | race | draw clause alone | with line weight |
|---|---|---|---|---|
| A: pattern held on three places, engagers alike (V = 0.05, Γ = 1) | 0.5, 0.3, 0.2 | 0.5, 0.3, 0.2 | 0.5, 0.3, 0.2 | 0.5, 0.3, 0.2 |
| A: the same, engagers unlike (V = 0.05, 0.02, 0.08; Γ = 1, 0.5, 2) | 0.5, 0.3, 0.2 | 0.5, 0.3, 0.2 | 0.357, 0.529, 0.114 | 0.499, 0.304, 0.197 |
| B: packet moving past three engagers alike | — | 0.0102, 0.0132, 0.0149 | 0.0106, 0.0134, 0.0143 | 0.0106, 0.0134, 0.0143 |
| C: packet split onto two engagers, V = 0.05 and 0.10 | equal | 0.0062, 0.0251 | 0.0152, 0.0161 | 0.0077, 0.0236 |

(B and C: shares of the whole pattern taken during the run; the rest passed by.)

**Reading.**
1. *Alike engagers, or a held pattern: all readings agree.* With engagers alike, every reading gives the same shares. With the pattern held on places that exchange nothing and a run long enough for everything to be taken (T ≫ 1/R_i), the race gives |a_i|² whatever the couplings. That follows from conservation alone: what sits at a place ends at its engager.
2. *The draw clause, read alone, fails when engagers differ.* It gives 0.36, 0.53, 0.11 against 0.5, 0.3, 0.2 (A, unlike), and equal shares where the race gives a ratio of 4, the ratio of V² (C). With the line weight it comes within 1.5% in A and within 25% in C, where the final states lag a passing packet.
3. *What this gains, and what it does not.* The import is unchanged: the race needs the same Born identification C8 already uses ("the |a|² draw identified"), applied to the flow of norm into each engager instead of to amplitudes. What changes is the weighting. The draw goes from |a|² to R_i|a|² with R_i = 4V_i²/(ħ²Γ_i), the two factors of the coupling Kastner points to, and it is stated as a race in time. The Born rule is not earned here, in CO or, by the same measure, in her account.
4. *Not new physics.* This is how continuous detection works in standard quantum mechanics. The gain is a corrected C8 wording.

**Candidate wording for C8 (no ruling).** "Each possible engager takes up the pattern at the rate its contact allows, J_i = R_i |a(e_i)|² with R_i = 4V_i²/(ħ²Γ_i); the first engagement of this race is the one that happens (the Born identification, applied to rates)," in place of "which engager takes it is drawn from |a|² at the engagers' places." Same import; corrected weighting.

Files: `d10_run.py`, `d10_out.json`.
