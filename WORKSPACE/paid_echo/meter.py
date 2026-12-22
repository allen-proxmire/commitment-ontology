"""Turn a weighted history into a quantum observable and a timing instrument."""
from device import D, S, U, pair, evolve_device, np, pi
from readout import rho
from common import summary

I = np.eye(2)
# Embedding of site amplitudes into energy x middle battery level.
embed = np.kron(D, np.array([[0.], [1.], [0.]]))
to_site = np.kron(D, np.eye(3))


def operators(pulses):
    result, total, V = [], np.zeros((2, 2)), embed.copy()
    clocks = next(pair())[-1]['samples']
    for t in range(1, 12):
        V = U@V
        if t in pulses:
            V = S@V
        pos = to_site@V
        # Counterfactual until the first fourth payment. Stop after it.
        stock = np.array(clocks[t-1][0] if t <= 6 else (.15, .85))
        A = np.diag(np.repeat(stock/(1+stock), 3))
        total = total + pos.conj().T@A@pos
        result.append(total)
    return result


def root(x):
    vals, basis = np.linalg.eigh(x)
    assert vals.min() > -1e-12
    return (basis*np.sqrt(np.maximum(0., vals)))@basis.conj().T


def timing(G, slope):
    # CDF is zero at 7, affine at 8/9/10 and one at 11.
    C = [0*I]+[.5*I+slope*(g-4*I) for g in G[7:10]]+[I]
    outcomes = np.diff(C, axis=0)
    assert np.allclose(sum(outcomes), I)
    # Check a sequential realization, continuing only on "not yet".
    survival = I
    for k, effect in enumerate(outcomes):
        inv = np.linalg.inv(survival)
        test = inv.conj().T@effect@inv
        hit = root(test)@survival
        assert np.allclose(hit.conj().T@hit, effect, atol=1e-12, rtol=0)
        if k < 3:
            survival = root(I-test)@survival
    return outcomes


def statistics(effects, rho):
    return np.array([np.trace(e@rho).real for e in effects])


def check_probe(pulses, deg, y):
    # Linear response of a weak relative phase probe through six samples.
    theta = deg*pi/180
    _, ref = evolve_device(theta, pulses, 6)
    g = sum(v for _, v in y['samples'][:6])
    for lam in (.5, .1, .01, .001):
        def kick(t, pos):
            f = np.array(y['samples'][t-1][0])
            return np.exp(1j*lam*f/(1+f))[:, None]*pos
        _, psi = evolve_device(theta, pulses, 6, probe=kick)
        z = np.vdot(ref[-1], psi[-1])
        print('probe', lam, 'phase / strength, contrast', round(float(np.angle(z)/lam), 10),
              round(float(abs(z)), 10))
    assert abs(np.angle(z)/lam-g) < 1e-8


if __name__ == '__main__':
    for program, (pulses, _, _, _, _, y) in enumerate(pair()):
        G = operators(pulses)
        print('gates', pulses, 'range at beats 6-11 before fourth debit')
        for t, g in enumerate(G, 1):
            u, v = np.linalg.eigvalsh(g)
            if t <= 7:
                assert int(u)==int(v)==min(3, t//2)
            if t >= 6:
                print(t, round(float(u), 9), round(float(v), 9))
        assert np.linalg.eigvalsh(G[-1])[0] > 4
        for d in range(180):
            p, _ = evolve_device(d*pi/180, pulses)
            ts, row = summary(p)
            crossing = next(t for t, g in enumerate(G, 1) if np.trace(rho(d)@g).real >= 4)
            assert ts[3] == crossing
            for t in range(1, crossing+1):
                assert abs(np.trace(rho(d)@G[t-1]).real-sum(v for _, v in row['samples'][:t]))<1e-12
        print('observable vs replay: all 180 integer angles matched through fourth renewal')
        check_probe(pulses, 52.5, y)
        for slope in (0., .25, .5):
            effects = timing(G, slope)
            # Ignoring the outcome of a square-root instrument on the input.
            ops = [root(e) for e in effects]
            r = rho(45)
            after = sum(K@r@K.conj().T for K in ops)
            probs = statistics(effects, np.eye(2)/2)
            for deg in (81, 82):
                s = sum(statistics(effects, rho(d)) for d in (deg, deg+90))/2
                assert np.allclose(s, probs)
            print('slope', slope, 'equal mixtures, P(8..11)', probs.round(7).tolist(),
                  'contrast of 45 degree input', round(float(2*abs(after[0, 1])), 7))
            if slope == .5:
                for d in (81, 82):
                    print(d, 'P(by 9)', round(float(sum(statistics(effects, rho(d))[:2])), 9))

    # Stop A after four payments, but keep the standing advance.
    # Through B5 the pair has 4 initial units plus a 2-unit refill.
    from fractions import Fraction as Q
    b3 = 2*Q(23, 43)-1+Q(3, 23)
    print('halt A after four, keep its next reservation')
    for t in range(8, 12):
        early = t*7 < 4*17
        b4 = b3+(Q(13, 33) if early else Q(3, 23))
        b5 = b4+Q(33, 53)
        paid = int(b5 >= 1)
        assert paid==int(t<=9)
        free = Q(33, 20)-Q(paid, 2)+Q(17, 20)
        assert free+1+Q(5+paid, 2)==6
        print('fourth A, B progress on 5, total B', t, round(float(b5), 9), 1+paid)
