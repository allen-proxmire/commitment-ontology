"""Can phase scrambling masquerade as an irreversible selection?"""
import numpy as np
from chain import tail,average


def center(j,n):
    return np.exp(2j*np.pi*j*np.arange(n)/n)/np.sqrt(n)


def bright(a):
    return abs(a.sum())**2/len(a)


def delay(n,d):
    # Linear differential delays between neighboring V alternatives.
    # Common delay is omitted. Numerical illustration uses kappa=1.
    p=tail(2)
    def test(w):
        z=np.exp(1j*w*d*np.arange(n))
        return abs(z.mean())**2/(1+4*w*w)**2
    return average(test)/p


if __name__=='__main__':
    for n in (2,4,8,16):
        # Each sector is one excitation shared among localized sites.
        modes=np.stack([center(j,n) for j in range(n)])
        assert np.allclose(abs(modes)**2,1/n)
        assert np.allclose(modes.conj().T@modes,np.eye(n))
        dephased=np.eye(n)/n
        assert np.allclose(sum(np.outer(z,z.conj()) for z in modes)/n,dephased)
        assert np.isclose(np.mean([bright(a) for a in modes]),1/n)
        # Undo known phases on a coherent input. A diagonal mixture is unchanged.
        for j,a in enumerate(modes):
            inverse=np.diag(np.sqrt(n)*a.conj())
            assert np.isclose(bright(inverse@a),1)
            assert np.allclose(inverse@dephased@inverse.conj().T,dephased)
        print(f'n={n} joint return probabilities: coherent, orthogonal, mixture or unknown phase, corrected known phase')
        print(*(f'{tail(2)*x:.8f}' for x in [bright(modes[0]),bright(modes[1]),1/n,1]))
    for d in (0,1,2,5,10,25):
        print('4-site relative delay',d,'normalized return',f'{delay(4,d):.7f}')
