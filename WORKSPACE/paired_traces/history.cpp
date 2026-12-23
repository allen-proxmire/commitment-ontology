#define REPLAY
#include "riders.cpp"
#include <cmath>
#include <vector>
constexpr int countRuns=100000;
struct Row{
    int own,tip[2],due[2],pre[2],loc,load[2];
};
int mask(const Net& a,int u,int t){
    int w=0;
    for(int b=0;b<a.h;b++)if(a.due[u][(128+t-b)%a.h]==2)w|=1<<b;
    return w;
}
void run(int d,int hold,int delay,int switches,int gain,int warmExtra,int seed){
    vector<Row> rows;
    for(int i=0;i<countRuns;i++){
        Net a(seed+i,d,2,hold,gain);a.prep();
        if(warmExtra){
            // Reprepare at a later sample of the still intact graph.
            a=Net(seed+i,d,2,hold,gain);
            a.key=mix(seed+i+10000000);
            for(int t=1-warm-warmExtra;t<=0;t++)a.advance(t,false);
            while(a.n>a.m)a.edge[--a.n]={};
        }
        for(int t=1;t<=delay;t++)a.advance(t,false);
        Row r{};r.own=mask(a,0,delay);r.loc=a.busy[0];
        for(int u=0;u<2;u++){r.tip[u]=mask(a,4+u,delay);r.load[u]=a.busy[4+u];}
        if(!delay)assert(!(r.own&r.tip[0]));
        Message z[2]={{4},{5}};
        int direct[2]={999,999};
        for(int t=1+delay;t<=endBeat+delay;t++){
            int depart=0;
            for(int j=0;j<a.n;j++)if(a.edge[j].d==1)depart|=1<<j;
            a.advance(t,switches);
            for(int u=0;u<2;u++){
                z[u].ride(a,t-delay,depart);
                if(a.direct()>>(4+u)&1)direct[u]=min(direct[u],t-delay);
                r.due[u]=z[u].time;r.pre[u]=z[u].time>0 && z[u].time<=direct[u];
            }
            if(z[0].time && z[1].time)break;
        }
        a.check();rows.push_back(r);
    }
    // One sample per trial per source. Compare jointly, preserving pairing for uncertainty.
    for(int control=0;control<=5;control++){
        int n[2]{},reject[2]{},cost=0;double s2=0;
        auto read=[&](int i,int u){
            Row &r=rows[i];
            int local=control==1?rows[(i+1)%countRuns].own:r.own;
            int tip=r.tip[u];
            if(control==2)tip<<=1;
            if(control==3)tip&=15;
            if(control==4)tip&=1;
            return (local&tip)!=0;
        };
        for(int i=0;i<countRuns;i++)for(int u=0;u<2;u++){
            if(!(control==5?rows[i].pre[u]:rows[i].due[u]))continue;
            n[u]++;reject[u]+=read(i,u);
            cost+=(control==3?4:control==4?1:hold);
        }
        double p[2]={reject[0]/double(n[0]),reject[1]/double(n[1])};
        for(int i=0;i<countRuns;i++){
            double w=0;
            for(int u=0;u<2;u++)if(control==5?rows[i].pre[u]:rows[i].due[u])
                w+=(2*u-1)*(read(i,u)-p[u])/n[u];
            s2+=w*w;
        }
        printf("%d %d %d %d %d %d %d %d %d %d %d %d %d %.6f %.6f\n",seed,d,hold,delay,switches,gain,warmExtra,control,n[0],n[1],reject[0],reject[1],cost,.5*(1+p[1]-p[0]),.5*sqrt(s2));
    }
}
int main(){
    puts("seed d hold delay switches gain extra control n_old n_fresh excluded_old excluded_fresh compared_bits accuracy paired_se");
    for(int d:{2,4})run(d,16,0,1,80,0,1198301);
    for(int t:{4,8,16})run(2,16,t,1,80,0,1198301);
    run(2,16,0,0,80,0,1198301);
    run(2,16,0,1,0,0,1198301);
    run(2,8,0,1,80,0,1198301);
    run(2,16,0,1,80,48,1398301);
}
