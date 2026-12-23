#include "network.hpp"
int main(){
    puts("seed eligible budget random lag rule ok dry first last redirects quiet quiet_and_ok bridge all_links rescued lost");
    for(int seed:{198100000,199100000}){
        vector<int> ids;
        for(int i=seed;i<seed+10000;i++)if(chain(experiment(i,0,.3),1))ids.push_back(i);
        for(int q:{7,9})for(int random:{0,1})for(double lag:{.04,.08,.12}){
            int counts[8][11]{};
            for(int id:ids){
                int a=3,b=3,c=q-6;
                if(random){
                    RNG r(id+7620400);a=b=1;c=0;
                    for(int j=0;j<q-2;j++){int k=r.g()%3;if(!k)a++;else if(k==1)b++;else c++;}
                }
                int ref=0;
                for(int k:{1,0,5,6,7}){
                    auto h=experiment(id,8,.3,32,2,2,a,b,c,lag,0,k);
                    assert(chain(h,1));int ok=!h.dry&&chain(h,9);
                    if(k==1)ref=ok;
                    int quiet=!h.last&&!h.dry;
                    int v[]={ok,h.dry,h.first,h.last,h.redirects,quiet,quiet&&ok,h.bridge,h.bridge&&h.atEnd[0]&&h.atEnd[1],ok&&!ref,!ok&&ref};
                    for(int j=0;j<11;j++)counts[k][j]+=v[j];
                }
            }
            for(int k:{0,1,5,6,7}){
                printf("%d %zu %d %d %.2f %d",seed,ids.size(),12+q,random,lag,k);
                for(int v:counts[k])printf(" %d",v);
                puts("");
            }
        }
    }
}
