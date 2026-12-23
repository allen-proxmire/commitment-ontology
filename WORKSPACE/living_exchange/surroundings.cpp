// A finite neighbour of each endpoint with optional whole-unit flow.
// Between discontinuities the exponential clocks have constant rates.
#include "relay.hpp"
struct Result{int nA,nB,imports,exports,help;bool fed,both;double elapsed;};
Result study(Random& rng,double k,int units,bool linked){
    Config c;c.initial=832;c.cost=128;
    Pair g(rng,c);
    if(!linked)g.due=1e50; // Same total, one unit inaccessible.
    int store[2]={units*U+c.initial,units*U+c.initial};
    int total=g.initial+store[0]+store[1],in=0,out=0,last[2]={},help=0;
    double end=32;
    while(g.live && g.time<end-eps){
        double t=min(g.due,end);
        int side=-1;
        for(int i=0;i<2;i++){
            auto &a=g.a[i];
            if(a.f>=U && a.x<1-eps)t=min(t,g.time+(1-a.x)/a.rate());
        }
        for(int i=0;i<2;i++){
            int x=g.a[i].f,y=store[i];assert(min(x,y)>0);
            if(k==0 || x==y || max(x,y)<U)continue;
            double rate=k*abs(log(double(x)/y));
            double arrival=g.time-log(1-rng.u())/rate;
            if(arrival<t){side=i;t=arrival;}
        }
        g.advance(t);
        if(side!=-1){
            auto &a=g.a[side];
            int sign=(a.f<store[side])?1:-1;
            store[side]-=sign*U;a.f+=sign*U;
            in+=(sign==1);out+=(sign==-1);
        }
        int dest=-1;
        if(t==g.due){dest=g.target;g.a[dest].f+=U;}
        for(int i=0;i<2;i++){
            auto &a=g.a[i];
            if(a.f>=U && a.x>=1-eps){
                a.f-=c.cost;a.x=0;a.n++;g.paid++;
                if(t>=end-4)last[i]++;
                if(i==dest && a.f+c.cost<2*U)help++;
            }
        }
        if(dest!=-1){
            if(g.a[dest].f<U)g.live=false;
            else{
                g.a[dest].f-=U;g.target^=1;
                g.due=t+c.trip*(1+c.jitter*rng.sym());
            }
        }
        assert(total==store[0]+store[1]+g.a[0].f+g.a[1].f+g.paid*c.cost+(g.live?3:2)*U);
    }
    if(!linked)assert(help==0 && g.live);
    return {g.a[0].n,g.a[1].n,in,out,help,g.live,g.live && last[0] && last[1],g.time};
}
int main(){
    const int N=10000;
    puts("linked initial_extra k runs survived both_recent mean_n mean_imports mean_exports mean_renewals_requiring_feed mean_observation_time");
    for(bool linked:{true,false})for(int capacity:{1,4,8})for(double k:{0.,.02,.10,.50,2.}){
        Random rng(571021);
        double n=0,in=0,out=0,h=0,t=0;int fed=0,both=0;
        for(int i=0;i<N;i++){
            auto z=study(rng,k,capacity,linked);n+=z.nA+z.nB;in+=z.imports;out+=z.exports;h+=z.help;
            t+=z.elapsed;fed+=z.fed;both+=z.both;
        }
        printf("%d %d %.2f %d %d %d %.5f %.5f %.5f %.5f %.5f\n",linked,capacity,k,N,fed,both,n/N,in/N,out/N,h/N,t/N);
    }
}
