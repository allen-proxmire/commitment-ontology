"""A two-payment trigger and reversible work storage. Model units."""
from fractions import Fraction as Q
from common import TA, pi, sin, cos, np, trace, summary, evolve, base, replace
from motion import ring, M, R

# Real energy basis (low then high), battery levels 0,1,2.
D = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
E = np.array([M, M+2*R])[:, None]+2*R*np.arange(3)
U = np.diag(np.exp(-1j*TA*E.ravel()))
assert np.allclose(D @ np.diag(np.exp(-1j*TA*E[:, 0])) @ D,
                   ring(TA)[np.ix_([0, 4], [0, 4])])
S = np.eye(6)
for a, b in [(1, 3), (2, 4)]:
    S[[a, b]] = S[[b, a]]
assert np.array_equal(S @ S, np.eye(6))
assert np.linalg.norm(S@U-U@S) < 1e-14
assert np.linalg.norm(S@np.diag(E.ravel())-np.diag(E.ravel())@S) < 1e-14


def trigger(initial):
    """Free, held, records and carry, read after each sample. Stop at two."""
    free, held, record, x = Q(1), 1, Q(0), Q(initial)
    states, pulses = [], []
    for t in range(1, 7):
        if held:
            x += free/(1+free)
            if x >= 1:
                pulses.append(t)
                x -= 1
                record += Q(1, 2)
                free += Q(1, 2)
                held = int(len(pulses) < 2)
                free -= held
        assert free+held+record == 2 and 0 <= x < 1 and free > 0
        states.append((free, held, record, x))
    return tuple(pulses), states


def evolve_device(theta, pulses, size=11, angle=pi/2, probe=None):
    # Labelled work levels, no duplicated system. Second gate is inverse.
    state = np.kron(D @ [cos(theta), 1j*sin(theta)], [0., 1., 0.])
    control = cos(angle)*np.eye(6)-1j*sin(angle)*S
    assert np.linalg.norm(control.conj().T@control-np.eye(6)) < 1e-14
    weights, states = [], []
    for t in range(1, size+1):
        state = U @ state
        if t in pulses:
            state = (control if t == pulses[0] else control.conj().T) @ state
        pos = D @ state.reshape(2, 3)
        p = float(np.linalg.norm(pos[0])**2)
        weights.append(min(1., max(0., p)))
        if probe is not None:
            pos = probe(t, pos)
            state = (D @ pos).ravel()
        states.append(state.copy())
    return weights, states


def progress(y):
    return [e[11] for e in y['log'] if e[1]=='beat-A']


def common_log(y):
    return [e[:11]+e[12:] for e in y['log'] if e[0] <= round(7*TA, 10)]


def pair(degrees=52.5, size=11, setup=base, angle=pi/2):
    theta = degrees*pi/180
    for offset in (Q(1, 2), Q(0)):
        pulses, ctrl = trigger(offset)
        p, states = evolve_device(theta, pulses, size, angle)
        if angle == pi/2:
            assert np.max(np.abs(np.subtract(p, trace(theta, pulses[0], 3, 0, size)))) < 1e-13
        ts, y = summary(p, setup)
        yield pulses, ctrl, p, states, ts, y


if __name__ == '__main__':
    for v in [Q(1, 2), Q(0)]:
        gates, states = trigger(v)
        print('initial carry', v, 'fires', gates, 'final', *states[-1])
    assert trigger(Q(1, 2))[1][-1] == trigger(0)[1][-1] == (1, 0, 1, 0)
    print('noncommuting ideal Z: norm of energy commutator',
          round(float(np.linalg.norm(np.diag(E[:, 0])@np.fliplr(np.eye(2))
                       -np.fliplr(np.eye(2))@np.diag(E[:, 0]), 2)), 6))
    ideal = [summary(evolve(j, 3, 7*pi/24)[1][:10])[0][3] for j in (1, 2)]
    assert ideal == [9, 8]
    print('ideal local signs, fourth A', ideal)
    print('work store, angle in degrees, pulses, A beats, carry at six, before debit at ten')
    for deg in (0., 52.5, 81.5):
        a, b = pair(deg)
        assert common_log(a[-1]) == common_log(b[-1])
        assert max(np.linalg.norm(x-y) for x, y in zip(a[3][4:], b[3][4:])) < 1e-13
        for pulses, ctrl, p, states, ts, y in (a, b):
            g = progress(y)
            assert abs(g[5]-1-(sum(v for _, v in y['samples'][:6])-3)) < 1e-12
            print(deg, pulses, ts, round(g[5]-1, 9), round(g[9], 9))
            for t, state in enumerate(states, 1):
                prob = np.abs(state.reshape(2, 3))**2
                between = pulses[0] <= t < pulses[1]
                assert np.allclose(prob.sum(axis=0), [.5, 0., .5] if between else [0., 1., 0.])
                assert abs(np.sum(prob*E)-(M+3*R)) < 1e-13
        assert [a[4][3], b[4][3]] == {0.:[10, 10], 52.5:[10, 11], 81.5:[9, 10]}[deg]
    print('angle sweep, same final joint state, fourth payments')
    for fraction in (0., .25, .5, .75, .9, 1.):
        x, y = pair(angle=fraction*pi/2)
        assert np.linalg.norm(x[3][5]-y[3][5]) < 1e-13
        print(fraction, x[4][3], y[4][3])
    # An interval test for actual trigger offsets, not idealized pulse dates.
    for i in range(34):
        early, late = trigger(Q(50+i, 100)), trigger(Q(i, 100))
        assert (early[0], late[0]) == ((1, 4), (2, 5))
        assert early[1][-1] == late[1][-1]
    print('matched trigger offsets: 34/34 same end state')
    for dest in (0, 1):
        for pulses, _, p, _, _, _ in pair():
            # Feed only once the final controller unit has been released.
            ts, y = summary(p, replace(base, feed=((pulses[-1]*TA+.15, dest, 1.),)))
            z = next(r for r in y['log'] if r[1]=='beat-A' and abs(r[0]-6*TA)<1e-9)
            assert abs(sum(y['f']) + sum(y['rec']) + int(y['bank'] is not None)
                       + len(y['flights']) + 1 - 6) < 1e-12
            print('send remainder to', 'LR'[dest], pulses, 'A', ts,
                  'stocks and transfer credit at six', *(round(z[i], 7) for i in (2, 3, 7)))
