"""Run pulse.cpp, check dose and energy, and compare independent limits."""
from pathlib import Path
from types import SimpleNamespace
import subprocess
import numpy as np
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'reversal_record'))
from schedules import paired,tail
from balance import graph


def run(label,model='local',rate=800,gamma=20,gain=40,dose=.02,tau=1.5,lag=.5,trace=False):
    cmd=[str(here/'pulse'),label,model,*map(str,(rate,gamma,gain,dose,tau,lag))]
    if trace:
        return np.loadtxt(subprocess.check_output(cmd+['trace']).splitlines(),skiprows=1)
    vec=np.fromstring(subprocess.check_output(cmd),sep=' ')
    assert len(vec)==73
    p=SimpleNamespace(**dict(zip('success fail record supply peakU peakP reverse when site gap ratio err'.split(),vec[:12])))
    p.R,p.stock,p.U,p.probe,p.area,p.logarea,p.final=vec[12:61].reshape(7,7)
    p.arrivals=vec[61:]
    times=paired()[label]
    seq=[j for t,j in sorted((u,int(j)) for a,b,j in times for u in [a,b])]
    assert np.isclose(p.success+p.fail,1)
    assert np.allclose(p.R[:6],dose*np.bincount(seq,weights=p.arrivals))
    assert np.all(np.diff(p.arrivals)<=1e-9)
    assert np.allclose(graph()@(p.area-p.logarea)*5,p.R+p.final-100,atol=1e-7)
    return p


if __name__=='__main__':
    print('samples/us A B B-A local controller')
    for rate in (400,800,1600,3200):
        a,b=[run(x,rate=rate) for x in 'AB']
        print(rate,*(f'{y:.10f}' for y in (a.success,b.success,b.success-a.success)))
    print('model route success fail retained supply maxU maxAbsPchange')
    for m in ('instant','plain','local','stock'):
        a,b=[run(x,m,1600) for x in 'AB']
        for x,p in zip('AB',(a,b)):
            print(m,x,*(f'{y:.9f}' for y in (p.success,p.fail,p.record,p.supply,p.peakU,p.peakP)))
            if m in ('plain','instant'):
                assert max(abs(p.arrivals-[tail(i) for i in range(12)]))<3e-7
                assert abs(p.success-tail(12))<3e-7
                assert abs(a.record-b.record)<1e-10
            if m=='instant':
                assert p.peakP<1e-8
        print('max local retention difference',f'{max(abs(a.R-b.R)):.9f}')
        if m=='local':
            print('A: sample against P4 (time, leaf, U_hub-U_leaf, log(P_leaf/P_hub), J/g)',
                  *(f'{y:.10g}' for y in (a.when,a.site,a.gap,a.ratio,a.gap+a.ratio)))
            assert a.gap*(a.gap+a.ratio)<0
            for x,p in zip('AB',(a,b)):
                print(x,'R',np.round(p.R[:6],8))
                print(x,'stock minus 100 at t=178',np.round(p.stock,9))
                print(x,'clock time lost (ps) t=178..182',np.round(p.probe*1e6,6))
                print(x,'log field area',np.round(p.area,8))
                print(x,'max integrated balance error',p.err)
                # Weak, equal, resonant contact rates with a common unit
                # of external time. Compare leaf 6 to a distant reference.
                lapse=np.exp(-p.U[5])
                print(x,'short-window share under common rate scaling',lapse/(1+lapse))
    print('sensitivity: gamma gain dose tau lag A B B-A')
    cases=[(20,40,.02,1.5,.5),(10,40,.02,1.5,.5),(40,40,.02,1.5,.5),
           (20,0,.02,1.5,.5),(20,40,0,1.5,.5),(20,40,.01,1.5,.5),
           (20,80,.02,1.5,.5),(20,40,.02,.5,.5),(20,40,.02,4,.5),
           (20,40,.02,1.5,.25),(20,40,.02,1.5,1)]
    for par in cases:
        a,b=[run(x,'local',1600,*par) for x in 'AB']
        print(*par,*(f'{y:.9f}' for y in (a.success,b.success,b.success-a.success)))
    # Compare a pure-input feedback proposal for two decompositions of I/2.
    for x in 'AB':
        s1=run(x,rate=1600).success
        s2=run(x,rate=1600,dose=.01).success
        print(x,'localized versus superposition ensemble, discrepancy',
              *(f'{z:.9f}' for z in (s1,s2,s2-s1)))
        assert abs(s2-s1)>.001
