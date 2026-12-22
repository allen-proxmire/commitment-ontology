"""Independent angle sweep, an ideal-trigger control and a boundary check."""
from device import trace, summary, pi, np, evolve
from active import setup
from supply import run
from meter import operators
from readout import rho
from collections import Counter
from math import log

if __name__ == '__main__':
    groups = Counter()
    schedules = [operators((j, j+3)) for j in (1, 2)]
    for i in range(1800):
        angle = i/10
        result = []
        for j, operators_j in enumerate(schedules, 1):
            p = trace(angle*pi/180, j, 3, 0, 11)
            paid = summary(p)[0][3]
            assert next(t for t, g in enumerate(operators_j, 1)
                        if np.trace(rho(angle)@g).real>=4) == paid
            result.append(paid)
        groups[tuple(result)] += 1
    print('0 to 179.9 degrees, step 0.1, fourth payments, cases')
    for k in sorted(groups):
        print(k, groups[k])
    print('different', sum(v for (a, b), v in groups.items() if a != b))
    # Without a record of when the controller fired, a one-time query at beat 1
    # distinguishes the programs if it can see the trigger record.
    from device import trigger
    assert trigger(.5)[1][0][2] == .5 and trigger(0)[1][0][2] == 0
    for j in (1, 2):
        p = evolve(j, 3, 7*pi/24)[1]
        print('ideal sign pulse after counting trigger expenditure separately', j, summary(p[:10])[0])
    # Earlier report mixed the last A beat and the last feed.
    for k in (1.5, 2., 3.):
        m = setup(1, k)
        x, y = (run('L'*i, m) for i in (21, 22))
        assert abs(x['credit']+.15*k*log(2)) < 1e-12
        assert abs(y['credit']+.05*k*log(2)) < 1e-12
        print('previous cycle k, before / after final feed',
              k, round(x['credit'], 9), round(y['credit'], 9))
