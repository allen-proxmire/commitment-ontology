#include "model.hpp"
int main(){
    puts("sources ports B_threshold policy jitter n pay full retained unfilled replaced contested lost_with_offer lost_and_local_unit rejoin_by_8 rejoin_by_32 mean_out_payments among_lost_by8 strong_loss_all bank_min tie_calls_per_payment");
    for(int layout:{0,1,2})for(int threshold:{72,108,144,180,216,270,324,432,540})
    for(int variant:{0,1,2,3}){
        if(variant && threshold!=108 && threshold!=216 && threshold!=324 && threshold!=432)continue;
        Setup k;k.n=layout==0?2:3;k.ports=layout==2?2:1;k.q=threshold;
        k.policy=variant==1?1:variant==2?2:0;k.jit=variant==3?10:0;
        double full=0,same=0,none=0,lost=0,contest=0,strong=0,back8=0,back32=0,span=0,both=0,backStrong=0,ties=0;
        int n=384,low=1000;
        for(int i=0;i<n;i++){
            Run r(Seed(i),k);ties+=r.ties;
            for(int j=16;j<96;j++){
                auto u=r.events[j];low=min(low,u.reserve);full+=__builtin_popcount(unsigned(u.before))==k.ports;
                contest+=u.hasOffer && u.waiters>=2;
                if(u.add<0){none++;continue;}
                if(u.old==u.add){same++;continue;}
                lost++;strong+=u.hasOffer;both+=u.hasOffer && u.stock>=4;
                for(int p=1;p<=32;p++){
                    auto v=r.events[j+p];
                    if((v.before|v.after)>>u.old&1){
                        back32++;span+=p;back8+=p<=8;backStrong+=(p<=8 && u.hasOffer);break;
                    }
                }
            }
        }
        double t=n*80;
        printf("%d %d %d %d %d %d %.0f",k.n,k.ports,k.q,k.policy,k.jit,n,t);
        for(double v:{full/t,same/t,none/t,lost/t,contest/t,strong/t,both/t,lost?back8/lost:0.,lost?back32/lost:0.,back32?span/back32:0.,strong?backStrong/strong:0.,strong?strong/lost:0.})printf(" %.6f",v);
        printf(" %d %.6f\n",low,ties/(128*n));
    }
}
