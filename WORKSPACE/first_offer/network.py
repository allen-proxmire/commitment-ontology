"""Local routing and variable observation delays for the previous ring engine."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'network.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    bool dry=', '''    int redirects=0,bridge=0,atEnd[3]{};
    bool dry=''')
edit('double width=0){','double width=0,int redirect=0){')
edit('    deque<Check> queue;', '''    deque<Check> queue;
    RNG delays(seed+5194418),flips(seed+8343758);''')
edit('bool release=trigger==0?paid:a[i].x<width;', '''double gate=width;
        if(trigger==2)gate=lag*a[i].rate()+width;
        bool release=trigger==0?paid:a[i].x<gate;''')
edit('if(lag&&i<L)queue.push_back({t+lag,i,paid});','''if(lag&&i<L){
            Check c{t+lag*delays.u(),i,paid};
            auto pos=queue.begin();
            while(pos!=queue.end()&&pos->due<=c.due)++pos;
            queue.insert(pos,c);
        }''')
edit('                    send(i,j);\n                    drop(i,before,false);','''                    int dest=j;
                    if(changed&&change==8&&i>=6&&redirect){
                        int other=(j>=6?(i==6?1:5):13-i);
                        // Inspect only these two local waiting slots.
                        bool use=redirect==1?!occupied[i][other]:
                             redirect==2?(flips.u()<.5):redirect==3?(j<6&&!occupied[i][other]):
                             (a[i].x<.25&&!occupied[i][other]);
                        if(use){dest=other;h.redirects++;}
                    }
                    send(i,dest);
                    drop(i,before,false);''')
edit('    assert(h.dips==repeats*L);','''    if(change==8){
        auto count=[&](int i,int j){
            int total=occupied[i][j]+occupied[j][i];
            for(int k=0;k<m;k++)total+=(v[k].u==i&&v[k].w==j)||(v[k].u==j&&v[k].w==i);
            return total;
        };
        h.atEnd[0]=count(1,6);h.atEnd[1]=count(5,7);h.atEnd[2]=count(6,7);
        assert(h.atEnd[0]+h.atEnd[1]+h.atEnd[2]==left+right+across);
        h.bridge=h.atEnd[2]>0;
    }
    assert(h.dips==repeats*L);''')
p.write_text(s)
