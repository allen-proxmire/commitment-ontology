"""D12, second run: pools the two halves (seeds 301,302 and 303,304) of each joining time."""
import json, numpy as np
print("Tj | stray mean +- s.e. | per history | negative band, backward, k>=pi/2 | clean mean k/(k0/a), median | half-width/median | share beyond | edge max | H_eff/H | ticks")
S = {}
for T in (64, 128, 256, 512):
    rows = []
    for h in 'ab':
        R = json.load(open('d12_p%d%s_res.json' % (T, h))); rows += R['res'][str(T)]
    cfg = R['cfg']; a = cfg['a']; k0 = cfg['k0']
    st = np.array([x['norm'] - x['clean'] for x in rows]); m = lambda q: np.mean([x[q] for x in rows])
    S[T] = (st.mean(), st.std(ddof=1)/np.sqrt(st.size))
    print(T, '| %.6f +- %.6f' % S[T], '|', np.round(st, 6), '| %.6f %.6f %.6f' % (m('neg'), m('back'), m('high')),
          '| %.3f %.3f' % (m('kclean')/(k0/a), m('q50')/(k0/a)), '| %.3f' % np.mean([0.5*(x['q84'] - x['q16'])/x['q50'] for x in rows]),
          '| %.4f' % m('tail'), '| %.1e' % max(x['edge'] for x in rows), '| %.2f' % (m('H_eff')/cfg['H']), '| %d' % m('t_end'))
d = S[64][0] - S[512][0]; se = np.hypot(S[64][1], S[512][1])
print("512 against 64: ratio %.4f, difference %.6f = %.1f s.e.; exponent 64 to 512: %.2f" % (S[512][0]/S[64][0], d, d/se, np.log(S[64][0]/S[512][0])/np.log(8)))
for A, B in ((64, 128), (128, 256), (256, 512)): print("exponent %d to %d: %.2f" % (A, B, np.log(S[A][0]/S[B][0])/np.log(2)))
