// Separate transport of individual copies, with explicit best-neighbour votes.
#define CLOCK_CHECK
#include "longer.cpp"
#include "model.hpp"
#define TRIAL_ONLY
namespace old {
#include "../start_trace/lane.cpp"
}
int main(){
    int n=0;
    sample(16,2,[&](Start s){
        Setup k{0,0,0};Trial r(s,k);
        old::Trial z;
        z.run(s.a,s.c,s.b,s.o,s.p,s.ptr,s.h,s.da,s.dc,8,true);
        assert(z.draws==int(r.draws.size()) && z.logs.size()==r.logs.size());
        for(int i=0;i<z.draws;i++)assert(r.draws[i].who==z.wins[i]);
        for(int j=0;j<z.pay;j++){
            auto u=z.logs[j];auto a=r.logs[j];
            assert(a.arrival==u.time && a.ready==(u.local/36==108) && a.side==u.side && a.who==u.route);
        }
        n++;
    },8091);
    printf("earlier lane reproduced for %d starts\n",n);
    for(int dist:{1,4})for(int s:{4,105}){
        auto target=run(s,dist);
        double isolated[K][3]={};
        for(int w=0;w<W;w++){
            mt19937_64 rng(927913+s);
            vector<L> holes;
            double x=(s+.5)/M,initial=x,lost=0,exposure=0;
            int h=3,pay=0,idx=0;
            for(int t=1;t<=T;t++){
                auto salt=rng();
                auto has=[&](L p){return find(holes.begin(),holes.end(),p)!=holes.end();};
                if(w>=K && !has(dist))holes.push_back(dist);
                if(h!=2)h=has(0)?1:3;
                if(w==W-1)exposure+=h/3.;
                else{
                    double rate=v[w%K],time=(1-x)*3/h;
                    if(time>rate+1e-12 || h==1){
                        x+=rate*h/3;
                        lost+=max(0.,x-1);x=min(1.,x);
                    }else{
                        pay++;h--;x=max(0.,rate-time)*h/3.;
                    }
                    if(h==1 && !has(0))holes.push_back(0);
                }
                auto vote=[&](L a){
                    int best=0;
                    for(int i=1;i<6;i++)if(rank_edge(a,i,salt)<rank_edge(a,best,salt))best=i;
                    return a+dir[best];
                };
                for(auto &p:holes){
                    L q=vote(p);
                    if(!(q==0 && h==2) && vote(q)==p)p=q;
                }
                if(t==1024||t==2048||t==4096){
                    auto u=target[idx++][w==W-1?K:w%K];
                    double measured=w==W-1?exposure:pay+x-initial;
                    assert(abs(measured-(w<K?u.a:u.b))<1e-8);
                    if(w<K)isolated[w][idx-1]=lost;
                    if(w>=K && w<W-1)assert(abs(lost-isolated[w-K][idx-1]-u.blocked)<1e-8);
                }
            }
        }
    }
    puts("individual transport and clock checks passed");
}
