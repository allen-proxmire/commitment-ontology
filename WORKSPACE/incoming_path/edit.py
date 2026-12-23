from pathlib import Path
import sys
p=Path(sys.argv[1])/'net.hpp'
s=p.read_text()
def edit(old,new):
    global s
    assert s.count(old)==1
    s=s.replace(old,new)
edit('int perPay[M][25]{},','bool proper[M][25]{};int perPay[M][25]{},')
edit('stamp[i][n]=t;', '''stamp[i][n]=t;
        proper[i][n]=units==degree(i);
        for(int j=0;j<p->N;j++)if(held[i][j]>1)proper[i][n]=false;
        ''')
p.write_text(s)
edit('    int mode;', '''    int mode;
    // A third site can detain an outgoing unit before forwarding it.
    Site witness;
    double limit=-1,offset=0,last=0,first=-1;
    int route=-1,calls=0;
    void observe(double when,double& lag){
        assert(when>=last&&witness.f<U);
        witness.move(when-last);
        witness.f+=U;
        double need=(1-witness.x)/witness.rate();
        double wait=min(need,limit);
        if(calls++==0)first=when;
        if(need<=limit){
            assert(witness.f%U>=32);
            witness.f-=32;witness.x=0;witness.n++;
        }else witness.move(wait);
        witness.f-=U;lag+=wait;last=when+wait;
        assert(witness.f+32*witness.n==776);
    }
    int omission=0;
    bool missed=false;
    double missAt=-1;
    double received[128]{};
    int arrivals=0;''')
edit('        a[i].f-=U;q[m++]', '''        if(limit>=0&&i==0&&(route==-2||r==route)){
            double when=t+offset*p->trip[k][dir][r];
            observe(when,lag);
        }
        a[i].f-=U;q[m++]''')
edit('        a[i].f-=32;a[i].x=0;a[i].n++;','''        if(omission&&i==1&&t>=6&&!missed){
            missed=true;missAt=t;a[i].x=0;
            if(omission==1)for(int j=0;j<p->N;j++)while(held[i][j]){held[i][j]--;send(i,j);}
            return;
        }
        a[i].f-=32;a[i].x=0;a[i].n++;''')
edit('                bool busy=mode?', '''                if(!i&&t>=6&&j==1&&arrivals<128)received[arrivals++]=a[i].n+a[i].x;
                bool busy=mode?''')
p.write_text(s)
edit('Site witness;', 'Site witness; int paid14=0;double finalDebit=-1;')
edit('witness.n++;','witness.n++;if(when+wait<=14){paid14++;finalDebit=when+wait;}')
p.write_text(s)
edit('    int omission=0;', '''    double omitAfter=6;
    int census[3][3][2]{};
    int omission=0;''')
edit('i==1&&t>=6&&!missed','i==1&&t>=omitAfter&&!missed')
edit('                bool busy=mode?', '''                if(mode==2&&!p->trim&&p->u==2&&p->N==5&&!p->loop&&i&&i<4&&t>=6&&a[i].f/U==1){
                    int incoming=0,other=0;
                    for(int z=0;z<m;z++)if(q[z].i==i||q[z].j==i){
                        if(q[z].i+q[z].j==i+j)incoming++;else other++;
                    }
                    assert(incoming<=1&&other<=2);
                    census[incoming][other][held[i][j]]++;
                    if(incoming==1)assert(!held[i][j]);
                    if(other==2)assert(held[i][j]);
                    if(incoming==0&&other==1)assert(held[i][j]+held[i][2*i-j]==1);
                    if(other==0)assert(!held[i][j]);
                }
                bool busy=mode?''')
p.write_text(s)
edit('struct Event{int i,j;double t;};','struct Event{int i,j;double t;double sent=-INF;};')
edit('t+lag+p->trip[k][dir][r]};','t+lag+p->trip[k][dir][r],t};')
edit('            int nleft=units;', '''            if(mode>=15&&degree(i)==2){
                // 15 only before the batch, 16 only earlier members of this batch,
                // 17 all outward traffic, 18 nearby plus the batch, 19 all with noise.
                int load[2]{};
                for(int k=0;k<m;k++)if(q[k].i==i&&mode!=16){
                    if(mode==18&&t-q[k].sent>.08)continue;
                    load[q[k].j>i]++;
                }
                for(int j=0;j<p->N;j++)held[i][j]=0;
                for(int k=0;k<units;k++){
                    int ncoin=index[i]++;
                    RNG draw(int(coin[i]%999999937)+13*ncoin);
                    int random=draw.g()%2;
                    bool direct=load[0]!=load[1]&&(mode!=19||draw.u()<.9);
                    int dir=direct?int(load[1]<load[0]):random;
                    held[i][neighbors(i,dir)]++;
                    if(mode!=15)load[dir]++;
                }
            }
            int nleft=units;''')
edit('degree(i)>1&&mode!=12','degree(i)>1&&mode!=12&&mode<15')
p.write_text(s)
edit('    double limit=-1', '''    double spacing=0,visible=0;
    int guided=0,directed=0;
    double limit=-1''')
edit('            if(mode>=15&&degree(i)==2){','''            if(mode==20&&degree(i)==2){
                // Empty the store at payment. The identical units enter a
                // dispatch queue. No new payment can precede the final launch.
                assert((units-1)*spacing+visible<1./((7./3)*1.03));
                for(int j=0;j<p->N;j++)held[i][j]=0;
                for(int k=0;k<units;k++){
                    double at=t+spacing*k;
                    int load[2]{};
                    for(int z=0;z<m;z++)if(q[z].i==i&&q[z].sent<=at&&
                        at-q[z].sent<visible-1.e-10&&q[z].t>at)
                        load[q[z].j>i]++;
                    int ncoin=index[i]++;
                    RNG draw(int(coin[i]%999999937)+13*ncoin);
                    int random=draw.g()%2;
                    directed++;guided+=load[0]!=load[1];
                    int dir=load[0]==load[1]?random:int(load[1]<load[0]);
                    send(i,neighbors(i,dir),spacing*k);
                }
                return;
            }
            if(mode>=15&&degree(i)==2){''')
p.write_text(s)
# A unit may block its entrance while waiting to be used. After the interval
# it remains available in the common pool. Only the most recent matters.
edit('    double spacing=0', '''    double entry[M][M]{},interval=0;
    double spacing=0''')
edit('                if(mode==10&&busy', '''                if(mode==21||mode==22){
                    bool blocked=held[i][j]&&t-entry[i][j]<interval;
                    busy=blocked;
                    if(!blocked)entry[i][j]=t;
                }
                if(mode==10&&busy''')
edit('if(mode>=15&&degree(i)==2)', 'if(mode>=15&&mode<=19&&degree(i)==2)')
edit('degree(i)>1&&mode!=12&&mode<15','degree(i)>1&&mode!=12&&(mode<15||mode>=21)')
edit('nleft=mode==13?', 'nleft=(mode==13||mode==22)?')
edit('flips=mode==13?', 'flips=(mode==13||mode==22)?')
p.write_text(s)
