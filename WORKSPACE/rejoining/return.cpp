#include "model.hpp"
int main(){
    puts("sources ports q rejected_rule extra n contests strict with_spare worlds_strict mean_payments_absent max_absent back_by1 by4 by8 by32 strict_mean_beats mean_per_world_rejected");
    for(int n:{2,3})for(int q:{108,324,378,432,486,540})for(int extra:{0,1})for(int rule:{0,1,2}){
        if(extra && q!=432)continue;
        Setup k;k.n=n;k.ports=n-1;k.q=q;k.trace=1;k.bounce=rule;k.extra=extra;
        int N=384,strict=0,spare=0,worlds=0,mx=0,contest=0,by[4]={},elapsed=0,refused=0;
        double steps=0;
        for(int i=0;i<N;i++){
            Run r(Seed(87000+i),k);
            refused+=r.rejected;
            bool any=false;
            for(int j=16;j<96;j++){
                auto u=r.events[j];
                contest+=u.hasOffer && u.waiters>=2;
                if(u.add<0 || u.add==u.old || !u.hasOffer || !u.lead)continue;
                strict++;spare+=u.still>0;any=true;
                int p=1;
                for(;p<=32;p++)if((r.events[j+p].before|r.events[j+p].after)>>u.old&1)break;
                if(p<=32){
                    steps+=p;mx=max(mx,p);
                    int tick=u.t+1;while(!(r.state.at(tick)>>u.old&1))tick++;assert(tick<=r.events[j+p].t);elapsed+=tick-u.t;
                    by[0]+=p==1;by[1]+=p<=4;by[2]+=p<=8;by[3]++;
                }
            }
            worlds+=any;
        }
        printf("%d %d %d %d %d %d %d %d %d %d %.6f %d %d %d %d %d %.6f %.6f\n",n,n-1,q,rule,extra,N,contest,strict,spare,worlds,by[3]?steps/by[3]:-1.,mx,by[0],by[1],by[2],by[3],by[3]?double(elapsed)/by[3]:-1.,double(refused)/N);
    }
}
