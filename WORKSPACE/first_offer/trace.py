"""Record one matched example after selection. No changes to the event rules."""
from pathlib import Path
import sys
p=Path(sys.argv[1])
s=(p/'path.hpp').read_text()
def edit(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)
edit('    Site a[3];','''    bool show=false;
    void note(const char* event){
        if(show&&depart>=0&&!ok[2])
            printf("%.7f %.7f %.6f %.6f %d %s\\n",t,t-depart,a[1].x,a[2].x,a[1].f/U,event);
    }
    Site a[3];''')
edit('if(i==1&&origin[i]==1)firstPaid++;','''if(i==1)note("B renews");
        if(i==1&&origin[i]==1)firstPaid++;''')
edit('int wholes=s.f/U;', '''int wholes=s.f/U;
        if(i==1)note(e.number==1?"first reaches B":e.number==2?"second reaches B":"A arrives at B");
        if(i==2&&wholes==1)note("refill at C");''')
edit('depart=t;startX=', 'depart=t;note("first leaves C");startX=')
(p/'example.hpp').write_text(s)
