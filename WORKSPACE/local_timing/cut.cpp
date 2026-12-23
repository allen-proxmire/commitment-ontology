#include "ring.hpp"
int main(){
    puts("seed N change factor eligible before_and_after late end_payments middle_payments");
    for(int seed:{732810,882914})for(int mode:{0,1,2,3,4})for(double factor:{1.,1.10,1.15,1.20}){
        if((mode==3)==(factor==1.))continue;
        int before=0,both=0,late=0,end=0,mid=0,N=3000;
        for(int i=0;i<N;i++){
            auto a=runGroup(seed+i,.30,mode,0,factor);
            bool initial=chains(a,1)==4,final=chains(a,9)==4;
            before+=initial;both+=initial&&final;late+=final;
            for(int j=1;j<=5;j++)for(double t:a.pay[j])if(t>=9&&t<14){
                if(j==1||j==5)end++;else mid++;
            }
            if(i<100&&mode<=1){
                auto orig=simulate(seed+i,.30,2,mode==1?2:0);
                for(int j=0;j<L;j++)assert(a.pay[j]==orig.pay[j]);
            }
        }
        printf("%d %d %d %.2f %d %d %d %.6f %.6f\n",seed,N,mode,factor,before,both,late,end/(2.*N),mid/(3.*N));
    }
}
