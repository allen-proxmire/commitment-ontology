"""Instrument the previous competition model in a temporary build directory."""
from pathlib import Path
import subprocess,tempfile
here=Path(__file__).resolve().parent
src=(here.parent/'rejoining'/'model.hpp').read_text()
def change(old,new):
    global src
    assert src.count(old)==1
    src=src.replace(old,new)

change('int jit=0','int modes=3,noise=0,read=0,charge=0; int jit=0')
change('int ties=0','int attempts=0,scans=0,unique=0,correct=0,errors=0,fees=0,overrides=0; int ties=0')
change('Source a[3];','''Source a[3];
        int flight[3]{},held[3]{};
        mt19937 launch(s.seed^0x89cd1234u);''')
change('z.eta=t+route[j]', '''flight[j]=0;
                    if(launch()%100<unsigned(k.noise))flight[j]=launch()%k.modes;
                    z.eta=t+route[j]''')
change('int pre=occ;', '''// One permutation on each travel step, including arrival.
            for(int j=0;j<k.n;j++)if(a[j].eta<NEVER && t<=a[j].eta && t>a[j].eta-route[j])
                flight[j]=(flight[j]+1)%k.modes;
            int pre=occ;''')
change('if(best>=0){','''if(old>=0 && k.read){
                int num=0,matches=0,choice=-1;
                for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t)num++;
                if(num==2){
                    attempts++;
                    if(tank>=k.charge){
                        scans++;tank-=k.charge;work+=k.charge;fees+=k.charge;
                        // Compare only shapes at B. No source index is compared with old.
                        const int reference=held[old];
                        for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t && flight[j]==reference){
                            matches++;choice=j;
                        }
                        if(matches==1){
                            unique++;
                            if(k.read==2){overrides+=best!=choice;best=choice;}
                            // Truth used only for scoring.
                            if(choice==old)correct++;else errors++;
                        }
                    }
                }
            }
            if(best>=0){
                held[best]=flight[best];''')
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)
    (out/'reader.hpp').write_text(src)
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-I',tmp,str(here/'contest.cpp'),'-o',str(out/'test')],check=True)
    subprocess.run([str(out/'test')],check=True)
