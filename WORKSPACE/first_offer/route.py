"""Add experimental switches to the temporary route, leaving earlier code intact."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'path.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    double factor=1;', '''    bool bypass=false,slow=false;
    int skipped=0,firstPaid=0,previous=0;
    double secondLaunch=-1,landing=-1,firstRelease=-1;
    double speed(int i)const{
        Site b=a[i];
        if(slow&&i==1&&origin[1]==1)b.f-=U;
        return b.rate();
    }
    double factor=1;''')
edit('if(i==1){if(n==1)', 'if(i==1&&n==1)firstRelease=t;\n        if(i==1){if(n==1)')
edit('if(i==2)add(1,p*full', '''if(i==2&&n==2){secondLaunch=t;landing=t+p*full*factor;}
        if(i==2)add(1,p*full''')
edit('if(i!=2){leave(i,origin[i]);','if(i==1&&origin[i]==1)firstPaid++;\n        if(i!=2){leave(i,origin[i]);')
edit('if(guard&&t>=arm', '''if(bypass&&e.number==1){s.f-=U;add(0,e.tail);skipped++;return;}
            if(guard&&t>=arm''')
edit('seen++;ok[e.number]=1;', 'if(e.number==2)previous=origin[1];\n            seen++;ok[e.number]=1;')
edit('(1-a[i].x)/a[i].rate()', '(1-a[i].x)/speed(i)')
edit('a[i].x+dt*a[i].rate()', 'a[i].x+dt*speed(i)')
edit('for(auto& s:a)s.move(when-t);','for(int i=0;i<3;i++)a[i].x=min(1.,a[i].x+(when-t)*speed(i));')
edit('assert(total==3*776+6*U+balanceAdjust);','''assert(total==3*776+6*U+balanceAdjust);
            assert(m+a[0].f/U+a[1].f/U+a[2].f/U==6);''')
edit('bool bypass=false,slow=false;', '''int slow=0;
    bool bypass=false;
    int startB=0,turned=0;
    double xB=-1;''')
edit('b.f-=U;', 'b.f-=slow;')
edit('firstArrival=t;', 'firstArrival=t;startB=s.f;xB=s.x;')
edit('if(i==1&&choices==1&&!issued)', 'if(i==1&&origin[1]==1&&!e.number&&issued<3)turned++;\n        if(i==1&&choices==1&&!issued)')
p.write_text(s)
