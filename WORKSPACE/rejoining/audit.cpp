#include "model.hpp"
#include <map>
using Hist=array<array<int,2>,2>;
struct Readout{
    map<int,Hist> tab;
    void put(int x,int truth,int test){tab[x][test][truth]++;}
    double success(){
        double train[2]{},test[2]{},correct[2]{};
        for(auto &[key,n]:tab)for(int j:{0,1}){train[j]+=n[0][j];test[j]+=n[1][j];}
        if(min({train[0],train[1],test[0],test[1]})<50)return -1;
        for(auto &[key,n]:tab){
            double q=n[0][1]*train[0]-n[0][0]*train[1];
            for(int j:{0,1})correct[j]+=n[1][j]*(q==0?.5:double(j==(q>0)));
        }
        return .5*(correct[0]/test[0]+correct[1]/test[1]);
    }
};
int main(){
    puts("n ports q lag spread jitter rule extra | exits strict_earlier tied_ready strict_plus_local_stock worlds_strict mean_return_payments back_by2 back_by4 back_by8 still_out_at32 | test_active_changes test_retained read_basic read_rich read_queue read_history");
    for(int n:{2,3})for(int ports:{1,2})for(int q:{108,216,324,378,405,432,459,486,540})for(int v=0;v<7;v++){
        if(n==2 && ports==2)continue;
        if(q!=432 && q!=108 && v>0)continue;
        Setup k;k.n=n;k.ports=ports;k.q=q;
        if(v==1)k.spread=0;
        if(v==2)k.jit=10;
        if(v==3)k.lag=8;
        if(v==4)k.policy=1;
        if(v==5)k.spread=3;
        if(v==6)k.extra=1;
        int exits=0,strict=0,tied=0,both=0,worlds=0,sum=0,back2=0,back4=0,back8=0,miss=0,count[2]{};
        Readout ob[4];
        for(int i=0;i<320;i++){
            Run r(Seed(70000+i),k);
            bool any=false;int history=0;
            for(int j=0;j<96;j++){
                auto u=r.events[j];history=(history*24+u.local)%13824;
                if(j<16 || u.add<0)continue;
                bool loss=u.old!=u.add;
                if(i>=160)count[loss]++;
                int keys[]={u.local,u.local2,4*u.local2+u.waiters,history};
                for(int l=0;l<4;l++)ob[l].put(keys[l],loss,i>=160);
                if(!loss)continue;
                exits++;
                if(!u.hasOffer)continue;
                if(!u.lead){tied++;continue;}
                assert(u.reserve>0 && k.policy!=1);
                strict++;any=true;both+=u.still>0;
                int p=1;
                for(;p<=32;p++)if((r.events[j+p].before|r.events[j+p].after)>>u.old&1)break;
                if(p<=32)sum+=p;else miss++;
                back2+=p<=2;back4+=p<=4;back8+=p<=8;
            }
            worlds+=any;
        }
        printf("%d %d %d %d %d %d %d %d %d %d %d %d %d %.6f %d %d %d %d %d %d",n,ports,q,k.lag,k.spread,k.jit,k.policy,k.extra,exits,strict,tied,both,worlds,strict>miss?double(sum)/(strict-miss):0.,back2,back4,back8,miss,count[1],count[0]);
        for(auto &x:ob)printf(" %.6f",x.success());
        puts("");
    }
}
