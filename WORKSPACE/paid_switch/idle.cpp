#include "model.hpp"
// While disconnected the same service unit spends one portion per idle cycle.
// An unused portion is preserved. There is no read of the new supply level.
int main(){
    puts("idle_steps n average_spent fraction_empty full_sample_score initially_even initially_odd");
    for(int gap=0;gap<=8;gap++){
        double used=0,n=0,empty=0,score=0,y[2]={};
        sample(32,2,[&](Start s){
            for(int old=0;old<8;old++){
                int tank=old,record=0;
                for(int i=0;i<gap && tank;i++){tank--;record++;}
                assert(tank+record==old);
                used+=record/8.;empty+=tank==0;n++;
                Setup k{3,8,0,8,0,0,true,1,tank};
                Trial r(s,k);
                for(int j=32;j<80;j++){
                    auto u=r.logs[j];
                    bool ok=(u.side==u.ready)==s.h;score+=ok;y[old%2]+=ok;
                }
            }
        },355192);
        printf("%d %.0f %.6f %.6f %.6f %.6f %.6f\n",gap,n,used/n,empty/n,score/n/48,y[0]*2/n/48,y[1]*2/n/48);
    }
}
