"""D11, fifth registration: table of the sea's leftover energy and its slopes in H_eff."""
import json, glob, os, numpy as np
def L(name):
    p = 'd11_sea_%s.json' % name
    return json.load(open(p)) if os.path.exists(p) else None
print("Tj seed | 1/H_eff | e per place | per birth | low (|E|<3H_eff), high | thermal yardstick | e/thermal | quanta per place | n, births")
E = {}
for Tj in (10, 20, 40, 80, 160):
    for s in (601, 602):
        r = L('c%d_%d' % (Tj, s))
        if r is None: continue
        E[(Tj, s)] = (r['H_eff'], r['per_place'])
        print("%3d %d | %6.1f | %.4e | %.4e | %.3e %.3e | %.3e | %7.2f | %.3e | %d %d" % (Tj, s, 1/r['H_eff'], r['per_place'], r['per_birth'],
              r['per_place_low'], r['per_place_high'], r['thermal_per_place'], r['per_place']/r['thermal_per_place'], r['quanta_per_place'], r['n'], r['births']))
print("slopes d ln e / d ln H_eff, each history:")
for a, b in ((10, 20), (20, 40), (40, 80), (80, 160)):
    out = []
    for s in (601, 602):
        if (a, s) in E and (b, s) in E:
            out.append(np.log(E[(a, s)][1]/E[(b, s)][1])/np.log(E[(a, s)][0]/E[(b, s)][0]))
    print("  Tj %3d to %3d:" % (a, b), ' '.join('%.2f' % x for x in out))
print("comparisons:")
for name, ref in (('sp20_601', 'c20_601'), ('sp40_601', 'c40_601'), ('dt20_601', 'c20_601'), ('size40_601', 'c40_601'), ('size80_601', 'c80_601')):
    r, q = L(name), L(ref)
    if r is None or q is None: continue
    print("  %-11s 1/H_eff %6.1f  e per place %.4e (ref %.4e, ratio %.3f)  per birth %.4e (ref %.4e, ratio %.3f)" % (name, 1/r['H_eff'], r['per_place'], q['per_place'], r['per_place']/q['per_place'], r['per_birth'], q['per_birth'], r['per_birth']/q['per_birth']))
