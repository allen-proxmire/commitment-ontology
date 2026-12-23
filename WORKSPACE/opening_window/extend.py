"""Add observations and reserve-specific decisions only in the scratch build."""
import sys
from pathlib import Path
tmp=Path(sys.argv[1]);p=tmp/'path.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    int slow=0;', '''    int slow=0;
    double rival[32]{};
    int opponents=0;
    bool menu=false;
    int pass[25]{},direct[25]{},now[25]{};''')
edit('if(i==1&&origin[1]==1&&!e.number', '''if(i==1&&firstArrival<INF&&!ok[2]&&e.number!=2){
            assert(opponents<32);rival[opponents++]=t-firstArrival;
        }
        if(i==1&&origin[1]==1&&!e.number''')
edit('if(t>=arm && wholes<3', '''if(menu){
                int row=(s.f%U)/32;
                skipTwo=pass[row];rule=255^now[row];early=direct[row];
            }
            if(t>=arm && wholes<3''')
p.write_text(s)
