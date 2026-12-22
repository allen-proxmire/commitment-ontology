"""Feedback service for the previous unequal clocks. Finite whole packets."""
import common  # locate the inherited solver
from supply import run, Setup
from fractions import Fraction as Q
from math import log


def feedback(steps, budget, delay=.2):
    # Reduced dynamics on the balanced cycle, checked against full event logs.
    out, commands = [], []
    left, right, A, B, bank = Q(2), Q(2), Q(0), Q(0), 1
    used = aux = 0
    for t in range(1, steps+1):
        A += left/(1+left)
        if A >= 1:
            A -= 1
            if bank:
                left, right = left-1, right+Q(1, 2)
            else:
                left, right = left+Q(1, 2), right-1
            bank = 1-bank
        if t % 3 == 0:
            B += left/(1+left)
            if B >= 1:
                B -= 1
                left -= Q(1, 2)
        # One bit of remote information when right=1, no table of future dates.
        if left == right == 2:
            continue
        if used == budget:
            break
        assert (left, right) in ((1, 2.5), (2.5, 1), (2, 1))
        half = max(left, right) > 2
        port = 0 if left > 2 else 1
        used += 1
        aux += int(half)
        out.append((t+delay, port, .5 if half else 1.))
        commands.append((t, float(left), float(right), port, int(half)))
        # Half release makes a 3:1 imbalance, followed by one internal hop.
        left = right = Q(2)
    return tuple(out), commands, aux


def simulate(cycles, budget, k=2., delay=.2, tb=3.):
    feeds, commands, aux = feedback(21*cycles, budget, delay)
    m = Setup(2., 3., k, ta=1, tb=tb, policy='alternate', loss=.5, feed=feeds)
    rows = []
    # Stop one beat later to include the last pulse. That beat has no payment.
    horizon = 21*cycles+1 if budget >= 14*cycles else (commands[-1][0] if commands else 0)+4
    for s in 'LR':
        y = run(s*horizon, m, detail=True)
        off = next((i for i, (z, _) in enumerate(y['samples'], 1) if z!=(2., 2.)), None)
        rows.append((off, y['count']))
        if delay==.2 and tb==3. and k in (1.5, 2., 3.) and budget>=14*cycles:
            assert off is None
            assert y['count']==(14*cycles, 5*cycles)
            assert y['f']==(2., 2.) and y['bank']==1 and not y['flights']
            assert len(commands)==14*cycles and aux==9*cycles
            assert sum(r[1].startswith('send-') for r in y['log']) == aux
            assert y['received']==9.5*cycles==sum(y['rec'])
            assert abs(y["credit"]-.05*k*log(2)) < 1e-8
            assert y['received'] + aux/2 == len(commands)
            events = {round(r[0], 10): r for r in y['log'] if r[1].startswith('feed-')}
            for t, l, r, dest, half in commands:
                e = events[round(t+delay, 10)]
                assert e[1]=='feed-'+'LR'[dest]
                f = list(e[2:4])
                f[dest] -= 1-half/2
                assert f==[l, r]
            assert len(events) == len(commands)
    return len(commands), aux, rows


if __name__ == '__main__':
    print('beat, post-event free at L/R, port (L=0), local half release')
    for line in feedback(21, 14)[1]:
        print(*line)
    for k in (1.5, 2., 3.):
        for n in (1, 100):
            print('k, cycles, whole units, releases, (first deviation, counts) L/R',
                  k, n, *simulate(n, 14*n, k))
    for b in (13, 14, 27):
        print('finite reserve, through last command + 4', b, *simulate(2, b))
    # Outside the proven set, replay old commands open-loop only.
    for delay, tb in [(.1, 3.), (.7, 3.), (.2, 3.006)]:
        try:
            print('open loop, delay and B interval', delay, tb,
                  *simulate(10, 140, delay=delay, tb=tb))
        except ValueError as e:
            if 'zero free stock' not in str(e):
                raise
            print('open loop', delay, tb, e)
