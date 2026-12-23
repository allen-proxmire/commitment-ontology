#include "feedback.hpp"
// One probe at each timing. Keep all starts in the denominator.
int main(){
    puts("seed N position two_returned both_tests_returned early_use late_use learned_use fair_use fail_to_fund_or_return_scores_zero");
    for(int seed:{64321,246962})for(double p:{.125,.5,.875}){
        const int N=12000;
        int trained=0,completed=0,hit[2]{},adapt=0;
        for(int i=0;i<N;i++){
            World z(seed+i,4,1,p,32);
            RNG r(seed+i+1327843);
            int first=r.u()<.5;
            auto a=z.attempt(first);
            if(z.limited)continue;
            auto b=z.attempt(1-first);
            if(z.limited)continue;
            trained++;
            int choice=a.steps==b.steps?(r.u()<.5):(a.steps>b.steps?first:1-first);
            bool ok=true;
            for(int k=0;k<2;k++){
                World w=z;
                auto result=w.attempt(k);
                if(w.limited){ok=false;continue;}
                hit[k]+=result.used;
                if(choice==k)adapt+=result.used;
            }
            completed+=ok;
        }
        printf("%d %d %.3f %d %d %.6f %.6f %.6f %.6f 1\n",seed,N,p,trained,completed,hit[0]/double(N),hit[1]/double(N),adapt/double(N),(hit[0]+hit[1])/(2.*N));
    }
}
