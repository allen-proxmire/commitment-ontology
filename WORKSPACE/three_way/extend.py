"""Extend scratch copies of the last engine. No edits to prior studies."""
import sys
from pathlib import Path
tmp=Path(sys.argv[1])
s=Path('../chain_recovery/model.hpp').read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('int M=6','int M=18')
edit('    int N,u;', '''    int N,u;
    bool loop=false;
    int sides()const{return N-1+int(loop);}''')
edit('return max(a,b);','return loop&&abs(a-b)>1?N:max(a,b);')
edit('    int mode;', '''    int mode;
    // Codes 7 and 8 split paired visits over the two exits, even for LL.
    // 7 routes a single back, 8 and 9 toss a fair coin for a single.
    int extra=0,paired=0,bounces=0,singles=0;
    double gap=0;
    bool common=false;
    unsigned coin[M]{};
    double stamp[M][25]{};
    int perPay[M][25]{},reject[M][25]{};
    int neighbors(int i,int dir)const{return (i+(dir?1:-1)+p->N)%p->N;}
    int degree(int i)const{return (p->loop||(i&&i<p->N-1))?2:1;}
    bool separate()const{return mode!=0&&mode!=4&&mode!=5&&mode!=7&&mode!=8;}
    void addLoop(int seed,double d){
        assert(p->chain&&p->N>=3&&p->loop);
        int j=p->N;
        RNG r(seed+5010087);
        for(int k=0;k<p->u;k++){
            int i=r.u()<.5?0:j-1;
            q[m++]={i,j-1-i,d*(1+.2*r.sym())*r.u()};
        }
    }''')
edit('Event q[20]', 'Event q[70]')
edit('int how):', 'int how,bool ring=false):')
edit('assert(N<=M&&u*(N-1)<=20);','assert(N<M&&u*N<=70);plan.loop=ring;')
edit('        check();\n    }\n    double speed', '''        if(ring){
            addLoop(id,d);RNG dr(id+7447371);
            for(auto& dir:plan.trip[N])for(double& x:dir)x=d*(1+.2*dr.sym());
        }
        RNG choices(id+8721021);
        for(int i=0;i<N;i++)coin[i]=unsigned(choices.g());
        check();
    }
    double speed''')
edit('for(int i=1;i<p->N;i++)assert(count[i]==p->u);','if(mode<7)for(int i=1;i<=p->sides();i++)assert(count[i]==p->u);')
edit('p->u*(p->N-1)*U','p->u*p->sides()*U')

edit('            assert(n==a[i].f/U&&(mode||n<=1));','''            assert(n==a[i].f/U&&(mode||n<=1)&&n<=degree(i));
            assert(a[i].f%U+32*a[i].n==776);
            assert(a[i].f>=0&&a[i].n<=24);''')
edit('void send(int i,int j){','void send(int i,int j,double lag=0){')
edit('assert(m<20', 'assert(m<70')
edit('t+p->trip[k]', 't+lag+p->trip[k]')
edit('        if(single()){', '''        int n=a[i].n,units=a[i].f/U;
        stamp[i][n]=t;perPay[i][n]=units;
        assert(units==1||units==2);
        bool side=(coin[i]>>n)&1;
        if(degree(i)==2&&units==2){
            paired++;
            if(mode==7||mode==8){
                for(int dir:{0,1}){
                    int j=neighbors(i,dir);
                    if(held[i][j]==2)extra++;
                    held[i][j]=1;
                }
            }
        }else if(degree(i)==2&&units==1){
            singles++;
            if(mode==8||mode==9){
                for(int dir:{0,1})held[i][neighbors(i,dir)]=int(dir==side);
            }
        }
        if(single()){''')
edit('held[i][j]--;send(i,j);}', '''held[i][j]--;
            // Dispatch at renewal. For a staggered pair, one unit waits
            // outside usable stock before starting its ordinary flight.
            double lag=units<2?0:(common?.5*gap:(j==neighbors(i,side)?gap:0));
            send(i,j,lag);}''')
edit('if(mode==4||mode==5){','if(mode&& !separate()){')
edit('((!i||i==p->N-1)?1:2)', 'degree(i)')
edit('if(busy)send(i,j);','if(busy){bounces++;reject[i][a[i].n]++;send(i,j);}')
(tmp/'net.hpp').write_text(s)
s=Path('../chain_recovery/natural.cpp').read_text().split('int main()')[0]
edit('#include "model.hpp"', '#include "net.hpp"')

edit('start=k?x[i]:6,','start=k?x[i]:w.t,')
(tmp/'snapshot.hpp').write_text(s)
s=(tmp/'net.hpp').read_text()
edit('    double gap=0;', '''    double gap=0;
    // Mode 10 allows duplicate occupancy until the other side arrives.
    // Mode 11 keeps one visitor usable after a two-visitor renewal.
    int pending[M]{};
    double unload[M]{};''')
edit('mode!=7&&mode!=8;', 'mode!=7&&mode!=8&&mode!=10;')
edit('if(mode<7)for','if(mode<7||mode>=10)for')
edit('        if(single()){','''        if(mode==11&&units==2){
            assert(!pending[i]&&gap>0&&gap<=.32);
            int j=neighbors(i,side);pending[i]=j+1;unload[i]=t+gap;
            int out=neighbors(i,!side);assert(held[i][out]&&held[i][j]);
            held[i][out]=0;send(i,out);return;
        }
        if(single()){''')
edit('            for(int i=0;i<p->N;i++)a[i].x=min', '''            int later=-1;
            if(mode==11)for(int i=0;i<p->N;i++)if(pending[i]&&unload[i]<when){
                later=i;when=unload[i];
            }
            for(int i=0;i<p->N;i++)a[i].x=min''')
edit('            if(due>=0)pay(due);','''            if(later>=0){
                int j=pending[later]-1;assert(held[later][j]==1);
                held[later][j]=0;pending[later]=0;send(later,j);
            }else if(due>=0)pay(due);''')
edit('                if(!busy&&a[i].f<U)oldest[i]=j;', '''                if(mode==10&&busy&&!held[i][j]&&degree(i)==2){
                    int other=2*i-j;assert(!p->loop&&held[i][other]==2);
                    held[i][other]--;send(i,other);busy=false;extra++;
                }
                if(!busy&&a[i].f<U)oldest[i]=j;''')
(tmp/'net.hpp').write_text(s)
p=tmp/'net.hpp';p.write_text('#pragma once\n'+p.read_text())
s=p.read_text()
edit('    bool loop=false;', '''    bool loop=false;
    bool trim=false;
    int load(int edge)const{return u-int(trim&&(edge==1||edge==N-1));}''')
edit('assert(count[i]==p->u);','assert(count[i]==p->load(i));')
edit('p->u*p->sides()*U','(p->u*p->sides()-2*int(p->trim))*U')
p.write_text(s)
