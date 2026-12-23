"""Add observation points to the previous engine in its temporary build directory."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'path.hpp'
s=p.read_text()
def edit(old,new):
    global s
    assert s.count(old)==1
    s=s.replace(old,new)
edit('    double stored=0;', '''    double depart=-1,startX=-1,fillX=-1,laterX=-1;
    int startF=-1,roomFill=-1,fillF=-1;
    double stored=0;''')
edit('leave(2,++issued);','''leave(2,++issued);
        if(issued==1){depart=t;startX=a[2].x;startF=a[2].f;}''')
edit('firstRefill=t;', 'firstRefill=t;roomFill=a[1].f<U;fillX=s.x;fillF=s.f;')
edit('secondTime=t;', 'secondTime=t;laterX=s.x;')
edit('if(gapCost&&!charge', 'if(gapCost&&filled==0&&!charge')
# Optional first dispatch on a supplied delay. Renewal itself still occurs and costs 32.
edit('    double depart=', '    double delay=-1,alarm=INF;\n    double depart=')
edit('else if(a[2].f>=3*U)offer(stored);',
     'else if(a[2].f>=3*U && alarm==INF)offer(stored);')
edit('if(action[j])stored=e.tail;',
     'if(action[j]){stored=e.tail;if(j==1&&delay>=0)alarm=t+delay;}')
edit('            if(observeF<0', '''            if(alarm<when){when=alarm;due=3;}
            if(observeF<0''')
edit('            if(due>=0)renew(due);','''            if(due==3){alarm=INF;offer(stored);}
            else if(due>=0)renew(due);''')
p.write_text(s)
