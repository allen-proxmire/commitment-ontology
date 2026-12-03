"""Desk check: which joins keep a zero-energy uniform state (lift part of the step only).
Checked on a complete web of m places (all links 1), equal links alpha, r = 1/2.
Places i with lift L_i, links s_ij; operator M = diag(L) - (r/2) S.  Before the join L_i = (r/2) sum_j s_ij,
so the uniform state has M psi = 0.  A new place n with lift L_n joins q mutually linked places with
links alpha; each direct link among the q is cut by D.  Smallest |eigenvalue| of M is printed."""
import numpy as np
r = 0.5
def gap(m, q, a, D, Ln):
    S = np.ones((m, m)) - np.eye(m)          # complete web of m places, all links 1
    L = (r/2) * S.sum(1)
    S2 = np.zeros((m+1, m+1)); S2[:m, :m] = S
    for i in range(q):
        for j in range(q):
            if i != j: S2[i, j] -= D
        S2[i, m] = S2[m, i] = a
    M = np.diag(np.append(L, Ln)) - (r/2) * S2
    return np.abs(np.linalg.eigvalsh(M)).min()
print("q  alpha  rule                         smallest |E|")
for q in (2, 3, 4):
    Ln = (r/2) * q                            # lift = r/2 per link when fully joined
    for a in (0.3, 0.7, 1.0):
        print(q, a, "cut a^2/(q-1), lift kept     %.2e" % gap(8, q, a, a*a/(q-1), Ln))
        print(q, a, "cut a/(q-1),   lift kept     %.2e" % gap(8, q, a, a/(q-1), Ln))
        print(q, a, "cut a^2 each,  lift kept     %.2e" % gap(8, q, a, a*a, Ln))
# a place of two links whose lift is that of a place with 2d links (a cubic web in d dimensions)
for d in (1, 2, 3):
    a = 1.0
    print("two links, lift r*d, d=%d: cut a^2/d -> %.2e ; cut a^2 -> %.2e" % (d, gap(8, 2, a, a*a/d, r*d), gap(8, 2, a, a*a, r*d)))
