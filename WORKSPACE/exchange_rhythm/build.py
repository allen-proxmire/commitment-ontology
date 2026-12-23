"""Instrument scratch copies only. All reference model files stay unchanged."""
from pathlib import Path
import sys
tmp=Path(sys.argv[1])
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=Path('../opening_window/crowd.cpp').read_text().split('#ifndef PROBE')[0]
edit('int held[17],','int held[17]{},')
edit('    Site a[17];','''    Site a[17];
    vector<double> pay[2];
    bool record=false,boost=true;
    int aside=0;
    double extra[17][2][96]{};
    double rate(int i)const{
        Site b=a[i];if(!boost)b.f%=U;
        return b.rate();
    }''')
edit('    void renew(int i){','''    void renew(int i){
        if(record&&i<2)pay[i].push_back(now);''')
edit('int whole=m,total=m*U;', 'int whole=m+aside,total=whole*U;')
edit('/a[i].rate();','/rate(i);')
edit('a[i].move(t-now);','a[i].x=min(1.,a[i].x+(t-now)*rate(i));')
edit('        RNG rng(seed);','''        RNG rng(seed),more(seed+9865041);
        for(int i=1;i<=n;i++)for(auto& dir:extra[i])
            for(double& dt:dir)dt=d*(1+.2*more.sym());''')
edit('ix<64','ix<160')
edit('now+draw[link][dir][ix]', 'now+(ix<64?draw[link][dir][ix]:extra[link][dir][ix-64])')
edit('bool record=false,boost=true;', 'bool record=false,boost=true,fast=false;')
edit('if(!boost)b.f%=U;', 'if(!boost)b.f=b.f%U+int(fast)*U;')
edit('    int aside=0;', '    int aside=0; vector<double> dueTime[2];')
edit('send(i,held[i]);held[i]=-1;', '''send(i,held[i]);held[i]=-1;
        if(record&&n==1)dueTime[i].push_back(q[m-1].t);''')
(tmp/'star.hpp').write_text(s)
p=tmp/'path.hpp'
s=p.read_text()
edit('    int slow=0;', '''    int slow=0,rounds=0;
    int need(int wholes)const{
        if(!rounds)return reserve;
        // One transaction debit. A deferred dispatch also needs one
        // renewal before it leaves. Count from dispatch or paid refill.
        Site z=a[2];
        int wait=wholes==2&&((rule>>eighth(2))&1);
        double start=wait?0:z.x;
        double T=rounds*(2*.875*.96+1./((7./3)*.97*.5));
        z.f=3*U+z.f%U;
        return cost*(1+wait+int(floor(start+T*z.rate())));
    }''')
edit('s.f%U<reserve ||','s.f%U<need(wholes) ||')
p.write_text(s)
p=tmp/'network.hpp'
s=p.read_text()
edit('    int redirects=0,','    int first=0,last=0,redirects=0,')
edit('    Track h;', '''    Track h;
    int arrived[sites][sites],sent[sites][sites];
    for(int i=0;i<sites;i++)for(int j=0;j<sites;j++)arrived[i][j]=sent[i][j]=-100;''')
edit('                if(occupied[i][j]){\n                    int before', '''                if(changed&&i>=6)arrived[i][j]=a[i].n;
                if(occupied[i][j]){
                    int before''')
edit('                        if(use){dest=other;h.redirects++;}', '''                        if(redirect>=5){
                            int age=a[i].n-max(arrived[i][other],sent[i][other]);
                            use=!occupied[i][other]&&age>=redirect-4;
                        }
                        if(use){
                            dest=other;h.redirects++;sent[i][other]=a[i].n;
                            h.first+=t<10;h.last+=t>=12.5;
                        }''')
p.write_text(s)
