"""Desk: the first epoch under T_j = c/H.  Numbers only; inputs from OPEN_DIRECTIONS_notes/the_beginning.md
(growth per tick at the epoch's end 0.4% to 66% in length; growth in length 350 to 760; H falling as a^-1.5 through the epoch;
(H tau)^2 = (2/3) delta eps, eps = 0.66 at the epoch's end) and from the fifth and sixth runs (energy a birth leaves)."""
import numpy as np
lP = 1.616e-35
print("epoch's end  | growth A | H tau at start | c/H at end, at start (ticks; c = 0.39) | epoch lasts (ticks) | growth within the first tick")
for Ht_end, A in ((0.004, 350), (0.004, 760), (0.66, 350), (0.66, 760)):
    Ht0 = Ht_end*A**1.5; dur = (2/3)/Ht_end
    a1 = A*min(1.0, (1.5*Ht_end)**(2/3))           # t(a) = (2/3)(a/A)^1.5 / H_end = one tick
    print("H tau %.3f | %4d | %8.0f | %7.2f  %.1e | %6.1f | x %.0f of %d (%.1f of %.1f e-folds)" % (Ht_end, A, Ht0, 0.39/Ht_end, 0.39/Ht0, dur, a1, A, np.log(a1), np.log(A)))
print("\nwhere a join of at least one tick fits at the epoch's end: H tau <= c, with (H tau)^2 = (2/3) delta eps, eps = 0.66")
for c in (0.39, np.log(2)/3, 1/3):
    d = 1.5*c*c/0.66; l = lP*np.sqrt(4*np.pi/d)
    print("  c = %.3f : delta <= %.3f , l >= %.1f Planck lengths = %.2e m" % (c, d, l/lP, l))
print("\nafter the epoch (radiation: H tau falls as 1/a^2): leftover of births against the radiation, per place")
print("  radiation per place eps_rad = 1.5 (H tau)^2 / delta ; steady leftover (3/4) eps_b per kind (births_and_the_sea.md); one dimension's eps_b carried over")
for Tj, eb in ((10, 1.83e-2), (20, 5.86e-4), (40, 6.72e-6), (80, 7.48e-7), (160, 1.13e-7), (320, 1.19e-8)):
    Ht = 0.39/Tj; print("  T_j %3d ticks (H tau %.4f): (3/4) eps_b / eps_rad = %.3g x delta per kind" % (Tj, Ht, 0.75*eb/(1.5*Ht*Ht)))
