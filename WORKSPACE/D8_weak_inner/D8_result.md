# D8: an inner direction weaker than space (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question (D7): a ring whose relations conduct far worse than space's would let a field spread from one wall reach the far wall weakened, as 2exp(−|k|L/√η) with η the ratio of ring to space conductance. Does a weaker inner direction pay off anywhere else in CO, or cost anything?

**Setup.** B4's ring (r = ½, walls ±0.5) with every hop along the ring scaled by η: the sin part, the Wilson part and the Wilson term's diagonal share. Space hops unchanged. First with the walls kept at ±0.5, then with the walls scaled too (±0.5η).

**Results.**

| case | η | leftover mass at k = 0 (L = 8) | wall state at small k | gap to the next state |
|---|---|---|---|---|
| walls ±0.5 | 1 | 0.008 | one-handed, speed 1.01 | 0.56 |
| walls ±0.5 | 0.3 | 0.21 | gone (speed 4.4, \|γ₅\| 0.23) | 0.26 |
| walls ±0.5 | 0.1, 0.03, 0.01 | 0.40, 0.47, 0.49 | gone | 0.41–0.49 |
| walls ±0.5η | 0.1 | 8.1 × 10⁻⁴ (= η × 0.008) | one-handed, E = \|s(k)\|, up to W ≈ η | 0.056 (0.56η) |
| walls ±0.5η | 0.01 | 8.1 × 10⁻⁵ | the same, up to W ≈ η | 0.0056 (0.56η) |

**Reading.**
1. The walls need the ring's hops to be at least comparable to the wall mass. With the walls at ±0.5, a ring weaker than about η = 0.5 loses its one-handed states. This is the domain-wall condition M < 2rη.
2. With the walls scaled to match, the ring problem at k = 0 is exactly η times the η = 1 one, so the rate per place stays 0.437 and the leftover mass and the gap scale with η. The in-plane terms are not scaled, so the one-handed region shrinks to W(k) ≲ η.
3. The cost. The ring's other states, which carry the same charges as the wall states, come down to about 0.56η ħc/ℓ. Weakening fields down to energy E at the far wall needs √η ≲ LℓE/(3ħc). The ring states then sit at about 0.56 L²ℓE²/(9ħc): about 0.2 eV for E = 100 GeV, L = 16, ℓ = 2.4 × 10⁻³¹ m, and lower for a smaller ℓ. Light charged fermions at that mass are not seen, so with a ring of tens of places this is excluded when the weaker ring carries matter's step as well. The cost grows as L²: ring states above 100 GeV need L of about 10⁷ places, against about 10¹³ with η = 1. A weaker ring shortens the needed ring; it does not bring it to tens of places. The one-handed region, W ≲ η, then ends near √2·L·E/3, about 750 GeV for the numbers above.
4. If only the spreading's conductance is weaker (the step's hops along the ring unchanged), nothing else in CO changes. It would be a posit doing one job. By the criterion for adding a quality (worth it only if it cascades), not taken.

**Net.** A second conductance along the inner direction pays off nowhere else. Tied to matter's step, on a ring of tens of places it is excluded by light charged ring states; it cuts the ring needed for decoupling from about 10¹³ places to about 10⁷, not to tens. Untied, it does one job. On a short ring the diffusion route to decoupling the mirrors closes; it stays open only with a ring of millions of places. Gapping the mirrors by interactions (weak_mirrors.md) is the route left for a short ring.

Files: `d8_run.py`, `d8_out.json`.
