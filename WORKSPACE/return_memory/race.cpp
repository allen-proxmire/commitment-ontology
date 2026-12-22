// A and C beat at distinct offsets between B beats. The earlier offset
// is integrated over both orders. All stock and progress are integral.
#include <array>
#include <cassert>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct Result{int who, first, last, repeat;};
Result run(int a,int c,int b,int early,int sa,int sc,int gate,bool equal){
    int x[2]={a,c},tr[2]={3,3},next[2]={-1,-1},delay[2]={32+sa,32+sc+!equal};
    int due=-1,common=7,z=b,local=3,hold=0,rec=0,first=-1,w=-1;
    // For n=0, sources beat before the receiver's very first update.
    for(int n=0;n<200;n++){
        if(n){
            for(int i=0;i<2;i++)if(next[i]==n){
                local+=4;next[i]=-1;
            }
            if(z<108)z+=local;
            if(z>=108 && local>=4){
                local-=4;z-=108;rec+=2;hold+=2;
                if(first>=0){
                    assert(local+common+tr[0]+tr[1]+hold+rec==16);
                    return {w,first,z,0};
                }
                first=z;if(gate<0)due=n-gate;
            }
            // In the cyclic test the release tests only B's present progress.
            int y=z%7;
            bool open=gate==100 ? (y==0 || y==2 || y==5) : (gate>=0 ? z>=gate : n>=due);
            if(hold && open){
                common+=hold;hold=0;
            }
        }
        // A negative gate is a prescribed lag of -gate beats.
        for(int u=0;u<2;u++){
            int i=early^u;
            if(x[i]<112)x[i]+=common;
            if(x[i]>=112 && common>=4){
                x[i]-=112;common-=4;rec+=2;tr[i]+=2;
                if(tr[i]>=5){
                    tr[i]-=4;next[i]=n+delay[i]+1;
                    if(w==-1)w=i;
                }else {
                    assert(w==i && first>=0 && common==1 && tr[0]==3 && tr[1]==3);
                    assert(next[0]==-1 && next[1]==-1 && local==3);
                    assert(local+common+tr[0]+tr[1]+hold+rec==16);
                    return {w,first,7,1}; // cannot fund another draw
                }
            }
        }
        assert(common+local+tr[0]+tr[1]+hold+rec+4*((next[0]>=0)+(next[1]>=0))==16);
    }
    abort();
}
struct Stats{
    long long cyclic=0,N=0, stop=0, correct=0, labels[2]={},v[5][64]={};
    void add(Result r){
        int d=1-2*r.who;
        N++;labels[r.who]++;v[0][r.first]+=d;v[1][r.last]+=d;
        if(r.repeat){stop++;return;}
        cyclic+=(r.who==(r.last==2 || r.last==4));
        correct+= (r.who==(r.last==1 || r.last==4));
        v[2][r.last]+=d;v[3][r.first*8+r.last]+=d;v[4][0]+=d;
    }
    double score(int idx,long long n){
        long long sum=0;
        for(auto x:v[idx]) sum+=abs(x);
        return .5+.5*sum/n;
    }
    void report(const char* name){
        assert(labels[0]==labels[1]);
        printf("%s neutral_stops final %.8f both %.8f rule %.8f\n",name,
            .5+(score(2,N-stop)-.5)*(N-stop)/N,.5+(score(3,N-stop)-.5)*(N-stop)/N,
            (correct+.5*stop)/N);
        printf("%s N %lld stopped %lld first %.8f final_with_stop %.8f completed_only baseline %.8f final %.8f pair %.8f original_rule %.8f\n",
            name,N,stop,score(0,N),score(1,N),score(4,N-stop),score(2,N-stop),score(3,N-stop),double(correct)/(N-stop));
    }
};
#ifndef RACE_ENGINE
int main(){
    for(int g:{4,-1,0,8,9,100}){
        bool equal=g==9;
        Stats all,primed,near,cal;
        for(int a=0;a<112;a++)for(int c=0;c<112;c++)for(int o=0;o<2;o++)
        for(int u=0;u<2;u++)for(int v=0;v<2;v++)for(int b=0;b<108;b++){
            auto r=run(a,c,b,o,u,v,equal?4:g,equal);
            all.add(r);if(b==2 && a==105 && c==105)cal.add(r);if(b==2)primed.add(r);
            if(a>=105 && c>=105 && b==2)near.add(r);
        }
        printf("gate %d (9 equal ports with gate 4, -1 fixed lag, 100 cyclic)\n",g);
        cal.report("calibrated");near.report("ready");primed.report("B2");all.report("all");
        if(g==100)assert(abs((all.cyclic+.5*all.stop)/all.N-.72624713)<1e-8);
        if(g==100)assert(abs((.5+(all.score(2,all.N-all.stop)-.5)*(all.N-all.stop)/all.N)-.72624713)<1e-8);
        if(equal)assert(all.score(1,all.N)==.5);
    }
}
#endif
