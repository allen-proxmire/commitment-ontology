"""Modify the previous temporary instrumented route only in the scratch build."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'path.hpp'
s=p.read_text()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('    double delay=', '''    // Action masks and counters. Observation tags never enter a local choice.
    int early=0,mode=0,acts=0,phaseCount=0,pays[3]{},takes[3]{},forwards=0;
    int probe[32]{},offered=0,landed=0,won=0;
    double chance=-1;
    bool buffer=false;
    int passing=0,backlog=0,kind=-1,where=-1,after=-1,renewCount=0;
    double tailWait[8]{},sampleTime=-1;
    int paidAt[8]{};
    double delay=''')
edit('double time,tail;int number;int incoming;', 'double time,tail;int number;int incoming;int paid;double launch;')
edit('erase?0:n,posBin()};','erase?0:n,posBin(),renewCount,t};')
edit('if(renewal){s.x=0;', 'if(renewal){if(t>=arm)pays[i]++;if(i==1)renewCount++;s.x=0;')
edit('a[2].f-=U;add(0,tail);','''a[2].f-=U;add(0,tail);forwards++;
        if(issued==0){
            for(int i=0;i<m;i++)backlog+=v[i].to==2;
            if(buffer)for(int i=0;i<passing;i++)add(0,tailWait[i]);
        }''')
edit('if(t<arm||wholes==3){s.f-=U;add(0,e.tail);return;}', '''if(t<arm||wholes==3){
                s.f-=U;
                if(wholes==3&&issued==0){
                    assert(passing<8);
                    tailWait[passing++]=e.tail;
                    if(buffer)return;
                }
                if(t>=arm)forwards++;
                add(0,e.tail);return;
            }''')
edit('source[filled]=e.number==filled;', '''source[filled]=e.number==filled;
                phaseCount++;
                bool act=chance>=0 ? coin.u()<chance : (early>>eighth(2))&1;
                if(act){
                    if(!charge(2,false))return;
                    acts++;
                    if(mode==1){
                        probe[++issued]=1;leave(2,issued);offered++;
                    }else{
                        assert(mode==2);s.f-=U;add(0,e.tail);forwards++;
                    }
                }''')
edit('if(j==2){atSecond=', '''if(j==2){
                kind=e.number==1;
                where=e.launch<depart;
                after=renewCount-e.paid;
                atSecond=''')
edit('seen++;ok[e.number]=1;', '''seen++;ok[e.number]=1;
            if(probe[e.number]){landed++;won+=!wholes;}''')
edit('            origin[i]=e.number;', '''            if(t>=arm)takes[i]++;
            origin[i]=e.number;''')
edit('if(when>end)break;', '''if(when>end||(sampleTime>=0&&when>=sampleTime))break;''')
edit('int total=m*U+cost*bills;', 'int total=m*U+cost*bills+(buffer&&issued==0?passing*U:0);')
edit('            assert(m>0);','            assert(m>0||buffer);')
edit('            broke=m==0;', '            broke=m==0&&!buffer;')
edit('int due=-1;double when=v[k].time;', 'int due=-1;double when=m?v[k].time:INF;')
edit('int paid;double launch;', 'int paid;double launch;int empty;')
edit('posBin(),renewCount,t};','posBin(),renewCount,t,int(a[1].f<U)};')
edit('int paidAt[8]{};', '''int vacant=-1,from=-1,countB=0,pre=0;
    double extra=0,extraA=0;''')
edit('if(i==2)add(1,p*full,0,n);','if(i==2)add(1,p*full+(n==1?extra:0),0,n);')
edit('add(0,tail);forwards++;','add(0,tail+(issued==0?extraA:0));forwards++;')
edit('if(wholes==1){','''if(wholes==1){
                if(!filled)from=e.launch<depart?0:(e.number==1?1:2);''')
edit('kind=e.number==1;', 'kind=e.number==1;vacant=e.empty;')
edit('        if(e.number){', '''        if(i==1&&choices==1&&!issued)countB++;
        if(i==1&&choices==1&&issued)pre++;
        if(e.number){''')
# Guard sensitivity arm. Bound remaining renewals for the full five-unit window.
edit('bool buffer=false;', 'bool guard=false,buffer=false;')
edit('if(t<arm||wholes==3){', '''if(guard&&t>=arm&&wholes<3&&
                s.f%U<cost*(2+int(ceil(1.94*max(0.,arm+5-t))))){
                s.f-=U;add(0,e.tail);forwards++;return;
            }
            if(t<arm||wholes==3){''')
edit('int vacant=', 'int blocked=-1,blockFill=-1;int vacant=')
edit('roomFill=a[1].f<U;', 'roomFill=a[1].f<U;blockFill=origin[1]==1;')
edit('kind=e.number==1;', 'blocked=origin[1]==1;kind=e.number==1;')
edit('double extra=0', 'double factor=1;double extra=0')
edit('add(1,p*full+(n==1?extra:0),0,n);','add(1,p*full*(n==2?factor:1)+(n==1?extra:0),0,n);')
p.write_text(s)
