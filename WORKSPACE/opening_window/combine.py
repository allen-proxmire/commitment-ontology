"""After the change, add variable delays and distractions at both replacement sites too."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'network.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    RNG delays(seed+5194418),flips(seed+8343758);','''    RNG flips(seed+8343758);
    vector<RNG> delays;
    for(int i=0;i<sites;i++)delays.emplace_back(seed+5194418+77717*i);''')
edit('if(lag&&i<L){','if(lag&&t>=7.5&&i>0){')
edit('lag*delays.u()', 'lag*delays[i].u()')
edit('        else respond(i,paid);','''        else if(paid)for(int j=0;j<sites;j++)if(occupied[i][j]){
            occupied[i][j]=false;send(i,j);
        }''')
edit('if(i<L){h.released++;','if(i>0){h.released++;')
edit('        if(i<L){','        if(i>0){')
edit('(repeats==1?9.:2.+3*j)+2*times.u()', '8.+3*j+2*times.u()')
edit('dip[i]=i<L&&repeats?', 'dip[i]=i>0&&repeats?')
edit('for(int i=0;i<L;i++)if(dip', 'for(int i=1;i<sites;i++)if(dip')
edit('h.dips==repeats*L','h.dips==repeats*(sites-1)')
p.write_text(s)
