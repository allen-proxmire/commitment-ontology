"""D11, fifth registration: table of the sea's leftover energy and its slopes in H_eff."""
import json, glob, os, numpy as np
def L(name):
    p = 'd11_sea_%s.json' % name
    return json.load(open(p)) if os.path.exists(p) else None
print("Tj seed | 1/H_eff | e per place | per birth | low (|E|<3H_eff), high | thermal yardstick | e/thermal | quanta per place | n, births")
E = {}
for Tj in (10, 20, 40, 80, 160, 320):
    for s in (601, 602):
        r = L('c%d_%d' % (Tj, s))
        if r is None: continue
        E[(Tj, s)] = (r['H_eff'], r['per_place'])
        print("%3d %d | %6.1f | %.4e | %.4e | %.3e %.3e | %.3e | %7.2f | %.3e | %d %d" % (Tj, s, 1/r['H_eff'], r['per_place'], r['per_birth'],
              r['per_place_low'], r['per_place_high'], r['thermal_per_place'], r['per_place']/r['thermal_per_place'], r['quanta_per_place'], r['n'], r['births']))
print("slopes d ln e / d ln H_eff, each history:")
for a, b in ((10, 20), (20, 40), (40, 80), (80, 160), (160, 320)):
    out = []
    for s in (601, 602):
        if (a, s) in E and (b, s) in E:
            out.append(np.log(E[(a, s)][1]/E[(b, s)][1])/np.log(E[(a, s)][0]/E[(b, s)][0]))
    print("  Tj %3d to %3d:" % (a, b), ' '.join('%.2f' % x for x in out))
print("comparisons:")
for name, ref in (('sp20_601', 'c20_601'), ('sp40_601', 'c40_601'), ('dt20_601', 'c20_601'), ('size40_601', 'c40_601'), ('size80_601', 'c80_601'), ('size160_601', 'c160_601')):
    r, q = L(name), L(ref)
    if r is None or q is None: continue
    print("  %-11s 1/H_eff %6.1f  e per place %.4e (ref %.4e, ratio %.3f)  per birth %.4e (ref %.4e, ratio %.3f)" % (name, 1/r['H_eff'], r['per_place'], q['per_place'], r['per_place']/q['per_place'], r['per_birth'], q['per_birth'], r['per_birth']/q['per_birth']))

# sixth registration: slopes of the energy per birth against T_j, the sparse comparisons, the share of one join alone
PB = {}
for Tj in (10, 20, 40, 80, 160, 320):
    for sd in (601, 602):
        r = L('c%d_%d' % (Tj, sd))
        if r: PB[(Tj, sd)] = r['per_birth']
print("energy per birth against T_j, d ln / d ln T_j:")
for a, b in ((40, 80), (80, 160), (160, 320), (80, 320)):
    print("  Tj %3d to %3d:" % (a, b), ' '.join('%.2f' % (np.log(PB[(a, sd)]/PB[(b, sd)])/np.log(b/a)) for sd in (601, 602) if (a, sd) in PB and (b, sd) in PB), '(paired histories)' if (a, b) == (80, 320) else '')
print("overlapping (mean of 601, 602) over sparse, per birth:")
SP = {}
for Tj in (20, 40, 80, 160):
    r = L('sp%d_601' % Tj)
    if r and (Tj, 601) in PB and (Tj, 602) in PB:
        SP[Tj] = r['per_birth']; m = 0.5*(PB[(Tj, 601)] + PB[(Tj, 602)])
        print("  Tj %3d: sparse %.4e  overlapping %.4e (%.4e, %.4e)  ratio %.3f  [601 alone %.3f, 602 alone %.3f]" % (Tj, r['per_birth'], m, PB[(Tj, 601)], PB[(Tj, 602)], m/r['per_birth'], PB[(Tj, 601)]/r['per_birth'], PB[(Tj, 602)]/r['per_birth']))
for a, b in ((20, 80), (80, 160), (20, 160)):
    if a in SP and b in SP: print("  sparse slope against T_j, %d to %d: %.2f (one history stretched)" % (a, b, np.log(SP[a]/SP[b])/np.log(b/a)))
ONE = {10: 1.7981e-02, 20: 6.1277e-04, 40: 1.0362e-05, 80: 1.2519e-06, 160: 1.5218e-07, 320: 1.7393e-08}   # d11_sea_one_join_out.txt, line of 480
print("share of one join alone (line of 480):")
for Tj in (10, 20, 40, 80, 160, 320):
    v = [PB[(Tj, sd)]/ONE[Tj] for sd in (601, 602) if (Tj, sd) in PB]
    if v: print("  Tj %3d:" % Tj, ' '.join('%.2f' % x for x in v), ' sparse %.2f' % (SP[Tj]/ONE[Tj]) if Tj in SP else '')
