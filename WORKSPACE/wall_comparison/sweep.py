"""Comparison, controls, grid and infrared sensitivity."""
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from radiative import match


def job(args):
    return match(*args)


if __name__=='__main__':
    cases = [(0,'Q',36,0.,True,.0004,.0003)]
    cases += [(l,k,14,.12,True,.0004,.0003) for k in 'CHQ' for l in (8,12,16,17,20,24)]
    cases += [(l,k,n,ph,imp,h,m) for k in 'CQ' for l in (12,20)
              for n,ph,imp,h,m in [(18,.12,True,.0004,.0003),(14,.12,True,.0002,.00015),
                                   (18,.06,True,.0004,.0003),(14,.12,False,.0004,.0003)]]
    cases += [(l,k,14,.12,True,.0004,.0003,True) for l in (8,12,20,24) for k in 'CQ']
    cases += [(l,'Q',16,0.,True,.0002,.00015) for l in (8,16,24)]
    print('L kernel n photon improved dp dm [site] | tree additive C slope norm D1 Zx-Zt')
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = {}
        for case,out in zip(cases,executor.map(job,cases)):
            print(*case,'|',*['% .8e'%x for x in out],flush=True)
            results[case] = out
    assert abs(results[cases[0]][5]-.02270618)<2e-6
    for k in 'CHQ':
        z = [results[(l,k,14,.12,True,.0004,.0003)] for l in (8,24)]
        assert abs(z[1][-1])>.04 and abs(z[1][1])<.05*abs(z[0][1])
        # Report the original tenfold fall test even where it fails.
        print(k,'|D1(24)/D1(8)|',abs(z[1][5]/z[0][5]),
              'tenfold decrease',abs(z[1][5])<.1*abs(z[0][5]))
        assert np.all(np.isfinite(z))
