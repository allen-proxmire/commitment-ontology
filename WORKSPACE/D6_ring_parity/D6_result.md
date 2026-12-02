# D6: what exchanges the two walls (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question: what, in the ring's own rules, tells its two walls apart?

**Setup.** B4's ring: three space directions × an inner ring of 2L places, mass +½ on one half and −½ on the other, r = ½, L = 12. Free fermions.

| check | result |
|---|---|
| (a) ring parity Π: space reflection (k → −k, matrix β) with the ring reflected about the middle of a half | exact: ΠH(k)Π† = H(−k) to machine zero |
| (b) what Π does to a wall state | moves it to the other wall (weight 0.981 ↔ 0.0006) and flips its handedness (−0.9996 → +0.9996), same energy |
| (c) ring reflection alone; space reflection alone | neither is a symmetry (no 4 × 4 matrix makes ring reflection alone one) |
| (d) charge conjugation, C H(k) C† = −H(−k)* | not possible place by place on the ring; exists once the ring is reflected too (one solution, exact) |
| (e) the two together, CΠ | acts place by place: it keeps each wall |
| (f) a spin-blind directed hop around the ring, ε(S − S†)/2i, ε = 0.1, 0.3 | breaks Π, C and time reversal; the two walls still match in energy, width and leftover mass to six digits. Two wall-swapping symmetries survive: Π with time reversal (ΠT), and Π with γ₅ (which sends H to −H). Not a removable phase twist |

**Reading.**
1. The two walls are exact mirror images. Reflection of space, taken with the ring, swaps them. So does the conjugation C, which maps a particle on one wall to an antiparticle on the other. Doing both keeps each wall. (A wall state's own antiparticle, its hole, sits on the same wall with the opposite handedness: one wall holds left-handed particles and right-handed antiparticles.)
2. So anything that acts on one wall only breaks reflection and breaks conjugation, each fully, and need not break the two together. That is the weak interaction's own pattern: P and C broken maximally, CP permitted. On the ring that pattern is not an extra input; it is what "one wall" means. CP is permitted, not guaranteed: a one-wall coupling with complex strengths can still break it, as the weak interaction does.
3. At the free level nothing on the ring tells the walls apart: the mass profile, the hops and the Wilson turn are all even. Being odd under Π is not enough. The directed hop is odd under Π and under C and the walls still match (f), because ΠT survives. What tells the walls apart must break every wall-swapping symmetry at once: Π, C, ΠT and Π with γ₅.

Files: `d6_run.py`, `d6_out.json`.
