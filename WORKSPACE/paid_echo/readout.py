"""Separate deterministic payment predictions from quantum measurements."""
from device import pair, base, replace, pi, cos, sin, np, progress
from common import summary

feed = replace(base, feed=((7.7, 0, 1.), (7.7, 0, 1.)))


def ket(deg):
    t = deg*pi/180
    return np.array([cos(t), 1j*sin(t)])


def rho(deg):
    u = ket(deg)
    return np.outer(u, u.conj())


def observe(deg, program=0):
    z = list(pair(deg, 13, feed))[program]
    y = z[-1]
    B = [r[12] for r in y['log'] if r[1]=='beat-B']
    assert y['count'][0] == 5 and len(B) == 5 and y['received'] == 2
    return z[4][3], progress(y)[8], B[3], B[4], y['count'][1]


if __name__ == '__main__':
    print('degrees, program, A fourth beat, A before debit at nine, B on 4 and 5, B count')
    for deg in (52.5, 81.5, 81., 82., 171., 172.):
        for program in (0, 1):
            t, score, b4, b5, n = observe(deg, program)
            print(deg, program, t, *(round(z, 9) for z in (score, b4, b5)), n)
    assert [observe(81.5, i)[4] for i in (0, 1)] == [2, 1]
    for i in (0, 1):
        for deg, expected in [(81, .5), (82, 1.)]:
            mix = (rho(deg)+rho(deg+90))/2
            assert np.allclose(mix, np.eye(2)/2)
            counts = [observe(d, i)[4] for d in (deg, deg+90)]
            assert counts.count(2)/2 == expected
            print('program', i, 'I/2 via', deg, deg+90, 'frequency of second B', expected)
        y = summary([.5]*13, feed)[1]
        print('using only I/2, actual model counts', y['count'])
    for delta in (1., .1, .01, .001):
        left, right = 81., 81.+1.
        for _ in range(32):
            mid = (left+right)/2
            if observe(mid)[0] == 9:
                right = mid
            else:
                left = mid
        angle = (left+right)/2
        a, b = angle-delta/2, angle+delta/2
        assert [observe(z)[4] for z in (a, b)] == [1, 2]
        best = .5+.25*sum(abs(np.linalg.eigvalsh(rho(a)-rho(b))))
        assert abs(best - (1+sin(delta*pi/180))/2) < 1e-13
        print('center, separation and best quantum success', round(angle, 9), delta, round(best, 9))
