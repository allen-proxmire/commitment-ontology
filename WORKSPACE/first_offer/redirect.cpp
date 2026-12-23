#include "network.hpp"
int main(){
    puts("sample d budget start rule eligible passed gain loss moves has_bridge bridge_mean ends_ge3");
    for(double d:{.3,.4})for(int pass:{1,2}){
        vector<int> ids;
        for(int j=0;j<6000;j++){
            int id=103100000+pass*2000000+j;
            if(chain(experiment(id,0,d),1))ids.push_back(id);
        }
        for(int q=6;q<=9;q++)for(int start:{0,1,2}){
            if(d>.35&&start!=0)continue;
            int n=ids.size(),ok[5]{},win[5]{},loss[5]{},moves[5]{},bridge[5]{},cross[5]{},ends[5]{};
            for(int id:ids){
                int a=q/2,b=q-a,c=0;
                if(start==1){
                    RNG r(id+7620400);
                    a=b=1;
                    for(int j=0;j<q-2;j++){int u=r.g()%3;if(u==0)a++;else if(u==1)b++;else c++;}
                }
                if(start==2){a=q==6?2:3;b=a;c=q-a-b;}
                int ref=0;
                for(int k=0;k<5;k++){
                    auto h=experiment(id,8,d,0,0,0,a,b,c,0,0,k);
                    assert(!h.dry&&chain(h,1));
                    int y=chain(h,9);
                    if(!k)ref=y;
                    ok[k]+=y;win[k]+=y&&!ref;loss[k]+=!y&&ref;moves[k]+=h.redirects;
                    bridge[k]+=h.bridge;cross[k]+=h.atEnd[2];ends[k]+=min(h.atEnd[0],h.atEnd[1])>=3;
                }
            }
            for(int k=0;k<5;k++)printf("%d %.1f %d %d %d %d %d %d %d %.5f %d %.5f %d\n",
                pass,d,q+12,start,k,n,ok[k],win[k],loss[k],double(moves[k])/n,bridge[k],double(cross[k])/n,ends[k]);
        }
    }
}
