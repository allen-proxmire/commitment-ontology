"""One common unit of speed, calibrated using the neutral copy."""
from pathlib import Path
import numpy as np

here = Path(__file__).resolve().parent
def rows(name):
    for line in (here/name).read_text().splitlines()[1:]:
        if '|' in line:
            case,obs = line.split('|')
            yield case.split(),np.fromstring(obs,sep=' ')


photon = {(int(c[0]),c[1]):x for c,x in rows('photons.txt')
          if c[2:]==['0.02','22','0.001','False']}
charged = {(int(c[0]),c[1]):x for c,x in rows('matter.txt')
           if c[2:]==['0.02','24','0.0005','False','True','0.0']}
assert photon.keys()==charged.keys() and len(charged)==18
print('L kind bare_neutral | photon_minus_neutral charged_minus_neutral charged_minus_photon')
print('Entries after the bare neutral speed are slopes of ratios wrt e^2 at zero charge.')
for key,x in photon.items():
    z = charged[key]
    v = np.sqrt(1+z[0])
    gp,cp = x[2]/v,z[3]/v
    cg = z[3]-v*x[2]
    print(*key,'%.9f'%v,'%.9f %.9f %.9f'%(gp,cp,cg))
    assert max(abs(cp),abs(gp))>.05
print('kind measured Dg slope per inner site (L=16 to 24), bulk slope, estimated L for e^2 E_bulk=1')
for k in 'CHQ':
    x,y = photon[16,k],photon[24,k]
    a = (y[2]-x[2])/16
    b = y[6]/48
    print(k,'%.9f %.9f %.3f'%(a,b,24/(y[4]*4*np.pi/137.036)))
    assert abs(a-b)<2e-6
