"""Additional phase masks in the temporary route for local replenishment decisions."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'path.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    double factor=1;', '''    int skipOne=0,skipTwo=0,reserve=0,declined=0;
    double factor=1;''')
edit('            if(guard&&t>=arm', '''            if(t>=arm && wholes<3 && (s.f%U<reserve ||
                  (((wholes==1?skipOne:skipTwo)>>eighth(2))&1))){
                // Stay on the original route to A. No refill or new offer was made.
                s.f-=U;add(0,e.tail);forwards++;declined++;return;
            }
            if(guard&&t>=arm''')
edit('int skipOne=', 'int low=0,high=32768;int skipOne=')
edit('wholes==1?skipOne:skipTwo','wholes==1?skipOne:(s.f%U>=low&&s.f%U<high?skipTwo:0)')
p.write_text(s)
