#include "model.hpp"
#include <map>
using Bin=array<array<int,2>,2>;
struct Reader{
    map<array<int,5>,Bin> tab;
    double result(){
        double train[2]={},test[2]={},good[2]={};
        for(auto &[k,h]:tab)for(int j:{0,1}){train[j]+=h[0][j];test[j]+=h[1][j];}
        if(min({train[0],train[1],test[0],test[1]})<50)return -1;
        for(auto &[k,h]:tab){
            double d=h[0][1]*train[0]-h[0][0]*train[1];
            for(int j:{0,1})good[j]+=h[1][j]*(d==0?.5:double(j==(d>0)));
        }
        return .5*(good[0]/test[0]+good[1]/test[1]);
    }
};
int main(){
    puts("q jitter extra contested test_same test_other progress_tank_phase with_queue last_arrival_progress all_rough previous_three_pulses no_time_pulse_only");
    for(int q:{216,324,378,405,432,459,540})for(int mode:{0,1,2}){
        if(q!=432 && mode)continue;
        Setup k;k.q=q;k.jit=mode==1?10:0;k.extra=mode==2;
        Reader m[2][6];int counts[2][2]={};
        for(int i=0;i<1024;i++){
            Run r(Seed(111000+i),k);
            int test=i>=512,history=0;
            for(int j=0;j<112;j++){
                auto u=r.events[j];auto [b,f,p,arr,last]=r.local[j];
                int timebin=last<0?0:1+min(7,8*last/q);
                int word=4*min(3,arr)+min(3,timebin/3);
                history=(16*history+word)%4096;
                if(j<16 || u.add<0)continue;
                int changed=u.old!=u.add;
                for(int h=0;h<2;h++){
                    if(h && !(u.waiters>=2 && u.hasOffer))continue;
                    counts[h][changed]+=test;
                    auto &o=m[h];
                    o[0].tab[{b,f,p}][test][changed]++;
                    o[1].tab[{b,f,p,u.waiters}][test][changed]++;
                    o[2].tab[{timebin}][test][changed]++;
                    o[3].tab[{min(7,8*b/q),f&1,u.waiters,arr,timebin}][test][changed]++;
                    o[4].tab[{history,u.waiters}][test][changed]++;
                    o[5].tab[{arr}][test][changed]++;
                }
            }
        }
        for(int h:{0,1}){
            printf("%d %d %d %d %d %d",q,k.jit,k.extra,h,counts[h][0],counts[h][1]);
            for(auto &o:m[h])printf(" %.6f",o.result());
            puts("");
        }
    }
}
