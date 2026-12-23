#include "network.hpp"
int main(){
    puts("budget random_start max_lag n fixed reroute adaptive both robust robust_reroute dry interaction SE");
    vector<int> ids;
    for(int seed:{169110000,171310000})for(int i=seed;i<seed+6000;i++){
        auto base=experiment(i,0,.3);if(chain(base,1))ids.push_back(i);
    }
    for(int q:{7,9})for(int uneven:{0,1})for(double lag:{.04,.08,.12}){
        int ok[6]{},dry=0,n=ids.size();double total=0,sq=0;
        for(int id:ids){
            int a=3,b=3,c=q-6;
            if(uneven){
                RNG r(id+7620400);a=b=1;c=0;
                for(int j=0;j<q-2;j++){int k=r.g()%3;if(!k)a++;else if(k==1)b++;else c++;}
            }
            int y[6];
            for(int k=0;k<6;k++){
                int gate=k/2;
                auto h=experiment(id,8,.3,32,gate==1?2:1,2,a,b,c,lag,gate==0?.125:gate==1?0.:1.77*lag,k%2);
                assert(chain(h,1));dry+=h.dry;
                y[k]=!h.dry&&chain(h,9);ok[k]+=y[k];
            }
            double contrast=y[3]-y[2]-y[1]+y[0];
            total+=contrast;sq+=contrast*contrast;
        }
        printf("%d %d %.2f %d",12+q,uneven,lag,n);
        for(int k:ok)printf(" %d",k);
        printf(" %d %.6f %.6f\n",dry,total/n,sqrt((sq/n-pow(total/n,2))/(n-1)));
    }
}
