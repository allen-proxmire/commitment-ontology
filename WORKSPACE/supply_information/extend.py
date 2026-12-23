"""Build instrumented headers in a scratch folder without editing earlier studies."""
from pathlib import Path
import sys
out=Path(sys.argv[1])
s=Path('../local_timing/route.hpp').read_text()
def edit(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)
edit('    double stored=0;', '''    double route[12]{},period=0;
    double position()const{
        if(!period)return p;
        return route[min(11,max(0,int((t-arm)/period)+int(t>=arm)))];
    }
    int secondF=-1,secondA=-1,secondX=-1,secondB=-1,secondPos=-1;
    int observeF=-1,observeA=-1,observeX=-1,observeB=-1,observePos=-1;
    int balanceAdjust=0;
    double snapshot=1.25;
    int cutoff=2,lowcut=2,split=0;
    int eighth(int i)const{return min(7,int(8*a[i].x));}
    int posBin()const{return position()<.375?0:position()>.625?2:1;}
    double stored=0;''')
edit('double full=d*','double p=position();\n        double full=d*')
edit('if(rule==256)', '''if(rule==259){
            int residual=a[2].f%U;
            return bin>=(residual<split?lowcut:cutoff);
        }
        if(rule==256)''')
edit('secondTime=t;', '''secondTime=t;
                secondF=s.f;secondA=a[0].f<U;secondB=eighth(1);
                secondX=eighth(2);secondPos=posBin();''')
edit('            if(when>end)break;', '''            if(observeF<0 && t<=arm+snapshot && when>arm+snapshot){
                double dt=arm+snapshot-t;
                auto phase=[&](int i){return min(7,int(8*(a[i].x+dt*a[i].rate())));};
                observeF=a[2].f;observeA=a[0].f<U;observeB=phase(1);
                observeX=phase(2);observePos=a[1].f<U;
            }
            if(when>end)break;''')
edit('total==3*776+6*U','total==3*776+6*U+balanceAdjust')
# Extra scoring labels for the flight that brought the decision, hidden from C.
edit('double time,tail;int number;', 'double time,tail;int number;int incoming;')
edit('v[m++]={to,t+dt,tail,erase?0:n};','v[m++]={to,t+dt,tail,erase?0:n,posBin()};')
edit('    int secondF=', '''    int fromBin=-1,fine=-1,lastRefill=-1,lag=0;
    int secondF=''')
edit('filled++;if(filled==1)', 'filled++;lastRefill=int(8*(s.n+s.x));if(filled==1)')
edit('            action[j]=', '''            lag=int(8*(s.n+s.x))-lastRefill;
            if(j==2){fromBin=e.incoming;fine=min(31,int(32*s.x));}
            action[j]=''')
edit('        if(rule==259){', '''        if(rule==260){
            if(a[2].f%U<2*cost)return false;
            if(choices==1)return (cutoff>>bin)&1;
            int group=min(7,lag/2);
            return (rates[group]>>bin)&1;
        }
        if(rule==259){''')
edit('    int cutoff=', '    int rates[8]{};\n    int cutoff=')
edit('    int rates[8]{};', '    int lagBin[32]{},rates[8]{};')
edit('            lag=int(8*(s.n+s.x))-lastRefill;', '''            lag=int(8*(s.n+s.x))-lastRefill;
            lagBin[j]=j==1?8:min(7,lag/2);''')
edit('    int lagBin[32]', '    int gapCost=0,lagBin[32]')
edit('filled++;lastRefill=', 'if(gapCost&&!charge(2,false))return;\n                filled++;lastRefill=')
edit('    int fromBin=', '    int sentTick=-1,elapsed=-1,arrivalGap=-1;\n    int fromBin=')
edit('        leave(2,++issued);', '        sentTick=int(8*(a[2].n+a[2].x));\n        leave(2,++issued);')
edit('fromBin=e.incoming;', 'fromBin=e.incoming;elapsed=int(8*(s.n+s.x))-sentTick;arrivalGap=lastRefill-sentTick;')
out.joinpath('path.hpp').write_text(s)
