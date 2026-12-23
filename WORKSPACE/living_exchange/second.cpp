#include "relay.hpp"
// One continuous feed and one extra whole transfer. Match flight times by leg index.
#ifdef LONG_TEST
constexpr int flights=4096, payments=2048;
#else
constexpr int flights=512, payments=128;
#endif
struct Tape{
    Site p[2];int dest[2];double left[2],noise[2][flights];
    Tape(Random& r){
        for(auto& a:p){a.f=776;a.x=r.u();a.s=1+.03*r.sym();}
        for(int j=0;j<2;j++){
            dest[j]=r.u()<.5;left[j]=r.u();
            for(double &v:noise[j])v=r.sym();
        }
    }
};
struct Out{
    int n[2]{},uses[2]{},local=0,sent=0;
    double pay[2][payments]{},phase[2]{},wait=0;
};
Out simulate(const Tape& v,double d,double jitter,int cost,bool dock,bool change,double end){
    Site p[2]={v.p[0],v.p[1]};
    if(change)p[0].x=fmod(p[0].x+.5,1.);
    struct Leg{int to,idx;double due;};
    Leg legs[2];
    for(int j=0;j<2;j++)legs[j]={v.dest[j],1,d*(1+jitter*v.noise[j][0])*v.left[j]};
    Out o;double t=0;int parked=-1;
    auto depart=[&](int j,int from){
        auto &l=legs[j];assert(l.idx<flights);
        l.due=t+d*(1+jitter*v.noise[j][l.idx++]);l.to=1-from;
        if(j==1)o.sent++;
    };
    auto renew=[&](int u){
        auto &a=p[u];assert(a.f>=U && a.x>=1-eps);
        a.f-=cost;a.x=0;o.pay[u][o.n[u]++]=t;
        assert(o.n[u]<payments);
    };
    while(t<end-eps){
        double next=min({end,legs[0].due,legs[1].due});
        if(parked!=-1){
            auto &a=p[parked];assert(a.f>=U && a.x<1);
            next=min(next,t+(1-a.x)/a.rate());
        }
        for(auto &a:p){
            o.wait+=max(0.,next-t-(1-a.x)/a.rate());
            a.x=min(1.,a.x+(next-t)*a.rate());
        }
        t=next;
        for(int j=0;j<2;j++)if(legs[j].due<=t+eps){
            int u=legs[j].to;
            auto &a=p[u];a.f+=U;
            if(j==1 && dock){
                assert(parked==-1);parked=u;legs[j].due=1e9;
            }else{
                if(a.x>=1-eps && parked!=u){renew(u);o.uses[j]++;}
                assert(a.f>=U);a.f-=U;depart(j,u);
            }
        }
        if(parked!=-1 && p[parked].x>=1-eps){
            renew(parked);o.local++;
            auto &a=p[parked];assert(a.f>=U);
            a.f-=U;depart(1,parked);parked=-1;
        }
        for(int u=0;u<2;u++)assert(p[u].f==776-o.n[u]*cost+(parked==u?U:0) && p[u].f>0);
        assert(p[0].f+p[1].f+U+(parked==-1?U:0)+2*U+(o.n[0]+o.n[1])*cost==1552+4*U);
    }
    for(int u=0;u<2;u++)o.phase[u]=p[u].x;
    assert(o.n[0]+o.n[1]==o.local+o.uses[0]+o.uses[1]);
    return o;
}
void trial(int seed,int N,double d,double jitter,int cost,bool dock,double horizon){
    Random r(seed);int when=0,count=0,phase=0,used=0;long long n=0,extra=0,primary=0,sent=0;double wait=0;
    for(int i=0;i<N;i++){
        Tape v(r);
        Out a=simulate(v,d,jitter,cost,dock,false,horizon);
        Out b=simulate(v,d,jitter,cost,dock,true,horizon);
        bool different=a.n[1]!=b.n[1];count+=different;
        for(int j=0;j<min(a.n[1],b.n[1]);j++)different|=abs(a.pay[1][j]-b.pay[1][j])>1e-8;
        when+=different;phase+=abs(a.phase[1]-b.phase[1])>1e-8;
        used+=a.n[0]>0 && a.n[1]>0;
        n+=a.n[0]+a.n[1];extra+=a.local+a.uses[1];primary+=a.uses[0];wait+=a.wait;sent+=a.sent;
        if(!dock)assert(!different && abs(a.phase[1]-b.phase[1])<eps);
    }
    printf("%d %d %.2f %.2f %d %d %.2f %d %d %d %d %.6f %.6f %.6f %.6f %.6f\n",seed,N,d,jitter,cost,dock,horizon,when,count,phase,used,n/double(N),primary/double(N),extra/double(N),wait/n,sent/double(N));
}
#ifndef READ_BIT
int main(){
    puts("seed N trip jitter cost dock time B_history_changes B_count_changes B_progress_changes both_active paid_per_pair feed_uses extra_uses wait_per_pay extra_departures");
    for(bool dock:{false,true})for(double d:{.15,.30,.60,.90})trial(721330,30000,d,.2,32,dock,16);
    trial(938921,30000,.30,.2,32,true,16);
    for(double j:{0.,.50,.90})trial(721330,20000,.30,j,32,true,16);
    for(double t:{1.,2.,4.,8.})trial(721330,20000,.30,.20,32,true,t);
    for(bool dock:{false,true})trial(721330,10000,.30,.2,0,dock,32);
}
#endif
