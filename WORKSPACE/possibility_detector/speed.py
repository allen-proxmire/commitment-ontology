"""Offset sweep using the previous matched photon and charged self-energy integrals."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import numpy as np
from tempfile import TemporaryDirectory
from twist import momenta


def exchange_symmetric(k,nt,n=3):
    # Exactly the same time and space lift at unit spacing. beta=Nt.
    s,w=momenta(n,k)
    def logZ(theta):
        p=(np.arange(nt)*2*np.pi+np.pi+theta)/nt
        t=1-np.cos(p)
        W=w[:,None]+(t/2 if k=='C' else 2*t*t/9)
        R=np.sqrt(s[:,None]**2+np.sin(p)**2+W*W)
        return 2*np.log1p(W/R).sum()
    return logZ(np.pi)-logZ(0.)


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        base=Path(__file__).resolve().parent.parent/'record_memory'/'matching.cpp'
        source=base.read_text()
        assert source.count('M=.5;')==1
        # Change only the offset. Keep tree slope one, no speed counterterm.
        text=source.replace(', M=.5;', ';\ndouble M=.5;').replace(
            'if(argc!=7) return 1;', 'if(argc!=8) return 1; M=atof(argv[7]);')
        assert 'double M=.5;' in text and 'M=atof(argv[7])' in text
        cpp=Path(tmp)/'match.cpp'
        cpp.write_text(text)
        exe=str(Path(tmp)/'match')
        subprocess.run(['g++','-std=c++17','-O3',str(cpp),'-o',exe],check=True)
        def run(case):
            k,m,n,nr,reg=case
            row=subprocess.check_output([exe,k,str(n),str(nr),str(reg),'0','1',str(m)],text=True)
            a,b=map(float,row.split()[-2:])
            return [a,b,b-a]
        cases=[(k,m,n,nr,r) for k in 'CQ' for m in (.15,.25,.35,.5,.65,.75,.83)
               for n,nr,r in ((10,34,.003),(14,52,.0015))]
        print('kernel M n radial mreg light/neutral charged/neutral charged/light (slopes)')
        with ThreadPoolExecutor(4) as pool:
            for i,(case,row) in enumerate(zip(cases,pool.map(run,cases))):
                assert row[1]<-.07 and row[2]<-.07
                print(*case,*['%.9g'%x for x in row],flush=True)
                if i%2:
                    print('change on refinement %.4g'%max(abs(np.subtract(row,prev))))
                prev=row
        for k in 'CQ':
            for nt in (8,12,16,24):
                print(k,'isotropic time beta',nt,'log twist ratio %.10g'%exchange_symmetric(k,nt))
