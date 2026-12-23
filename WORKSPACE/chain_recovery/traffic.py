"""Compare time since traffic on the empty side with locally observed gaps."""
from pathlib import Path
import sys
tmp=Path(sys.argv[1])
p=tmp/'network.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    Track h;', '''    Track h;
    struct Memory{
        double last=-1,first=-1,gap=-1,out=-1;
        int intervals=0;
        void receipt(double x){
            if(first<0)first=x;
            if(last>=0){gap=x-last;intervals++;}
            last=x;
        }
        double mean()const{return intervals?(last-first)/intervals:-1;}
    } mem[sites][sites];''')
edit('if(changed&&i>=6)arrived[i][j]=a[i].n;', '''if(changed&&i>=6){
                    arrived[i][j]=a[i].n;
                    mem[i][j].receipt(a[i].n+a[i].x);
                }''')
edit('                        if(use){', '''                        if(redirect>=8){
                            auto& destMem=mem[i][other];
                            auto& srcMem=mem[i][j];
                            double last=max(destMem.last,destMem.out);
                            double silence=a[i].n+a[i].x-last;
                            double ref=redirect==8?srcMem.gap:redirect==9?srcMem.mean():destMem.mean();
                            if(ref<0)ref=srcMem.mean();
                            use=!occupied[i][other]&&((last<0&&redirect!=11)||(ref>=0&&last>=0&&silence>ref));
                        }
                        if(use){
                            mem[i][other].out=a[i].n+a[i].x;''')
p.write_text(s)
