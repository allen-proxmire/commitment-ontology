#include "model.hpp"
int main(){
    puts("prior moves prefetch gate prep jitter lag n B min_B mean_fee score_33_80 ready odd first_C last8 turn B_lag_low B_lag_high");
    for(int w:{2,4,7,8,9,16})for(int prior:{0,1})for(int service=0;service<=1;service++)for(int gate:{0,1,2})for(int test=0;test<(w==8||w==2?5:1);test++){
        if(prior && w!=8)continue;
        if(!service && w!=2)continue;
        int prep=test==1?1:2,jitter=test==2?10:0,lag=test==3?7:test==4?9:8;
        Setup k{3,w,gate,lag,jitter,0,true,service,0,bool(prior)};
        double n=0,count=0,score=0,rd=0,odd=0,first=0,last=0,turn=0,pairs=0,lo=999,wait[]={0.,0.};
        sample(128,prep,[&](Start s){
            Trial r(s,k);int m=r.logs.size();
            assert(m>=80 && r.fuel==m && !r.moved);
            n++;count+=m;lo=min(lo,double(m));
            for(int j=32;j<80;j++){
                auto u=r.logs[j];int h=u.side==u.ready;
                if(w==2 && !service)assert(u.side==(j%2));
                score+=h==s.h;rd+=u.ready==s.h;odd+=u.side==s.h;
                first+=h==r.draws[0].who;wait[s.h]+=u.paid-u.arrival;
            }
            for(int j=m-8;j<m;j++)last+=(r.logs[j].side==r.logs[j].ready)==s.h;
            for(int j=2;j<int(r.draws.size());j++){pairs++;turn+=r.draws[j].who!=r.draws[j-1].who;}
        },5177);
        printf("%d %d %d %d %d %d %d %.0f %.3f %.0f %.3f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",
            prior,w,service,gate,prep,jitter,lag,n,count/n,lo,count/n/w,score/n/48,rd/n/48,odd/n/48,first/n/48,last/n/8,turn/pairs,wait[0]*2/n/48,wait[1]*2/n/48);
    }
}
