"""Path Q, one join: the energy left against the joining time at longer times and on two rings (after d11_screen.py)."""
import d11_run as D, d11_screen as S
D.PATH = 'Q'
for L, Ts in ((240, (64, 128, 256)), (480, (64, 128))):
    prev = None
    for T in Ts:
        E, npair, nlow, nst = S.one_join(L, T, 'Q', dt=0.5)
        s = "" if prev is None else "  (power %.2f)" % (__import__('numpy').log2(prev / E)); prev = E
        print("ring %d, joining time %3d: energy left %.3e, pairs left %.3e%s" % (L, T, E, npair, s), flush=True)
