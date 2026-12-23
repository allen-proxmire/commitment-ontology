#include "feedback.hpp"
// Compare the full 28 offers starting with the same fresh histories.
struct Measure{
    double used=0,rate=0,efficiency=0,cost=0,last=0;
    void add(const World& w,int hits,int late){
        int bill=w.a[2].n+w.charges;
        used+=hits/28.;rate+=hits/w.t;efficiency+=double(hits)/bill;cost+=bill;last+=late/12.;
    }
    void print(int seed,int n,int touch,double p,int mode)const{
        printf("%d %d %d %.3f %d %.6f %.6f %.6f %.6f %.6f\n",seed,n,touch,p,mode,used/n,rate/n,efficiency/n,cost/n,last/n);
    }
};
int main(){
    puts("seed N physical p mode all_use successes_per_time successes_per_C_debit mean_C_debits last12_use");
    for(int seed:{219063,349013})for(int touch:{0,1}){
        int N=1600,k=0;
        Measure pool[4];
        for(double p:{.125,.5,.875}){
            if(!touch && p==.875)continue;
            Measure part[4];
            for(int j=0;j<N;j++)for(int mode=0;mode<4;mode++){
                int id=seed+N*k+j;
                World w(id,touch?4:3,touch,p);RNG coin(id+1300107);
                int phase=coin.u()<.5,tie=coin.u()<.5,totals[2]{},hit=0,last=0;
                for(int n=0;n<28;n++){
                    int arm=mode;
                    if(mode>=2){
                        arm=mode==3||totals[0]==totals[1]?tie:totals[1]>totals[0];
                        if(n<16)arm=(n+phase)%2;
                    }
                    auto y=w.attempt(arm);
                    assert(!w.broken&&!w.limited);
                    if(n<16)totals[arm]+=y.steps;else last+=y.used;
                    hit+=y.used;
                }
                part[mode].add(w,hit,last);pool[mode].add(w,hit,last);
            }
            for(int m=0;m<4;m++)part[m].print(seed,N,touch,p,m);
            k++;
        }
        for(int m=0;m<4;m++)pool[m].print(seed,N*k,touch,-1,m);
    }
}
