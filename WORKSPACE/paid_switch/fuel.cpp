#include "model.hpp"
int main(){
    puts("work service n mean_B mean_miss out_of_phase_at_33 joint_33_80 side_in_phase scored_if_perfect_side last8 turn");
    for(int w:{4,8,16,32})for(int rule:{0,1,2,3}){
        Setup k{1,w};k.service=rule;
        double n=0,count=0,miss=0,early=0,ok=0,clean=0,fix=0,last=0,pairs=0,turn=0;
        sample(96,2,[&](Start s){
            Trial r(s,k);
            int m=r.logs.size();assert(m>=80);
            n++;count+=m;miss+=r.miss;early+=r.logs[32].side!=0;
            for(int j=32;j<80;j++){
                auto u=r.logs[j];ok+=(u.side==u.ready)==s.h;
                clean+=u.side==(j%2);
                fix+=((j%2)==u.ready)==s.h;
            }
            for(int j=m-8;j<m;j++)last+=(r.logs[j].side==r.logs[j].ready)==s.h;
            for(int j=2;j<int(r.draws.size());j++){pairs++;turn+=r.draws[j].who!=r.draws[j-1].who;}
        },93911);
        printf("%d %d %.0f %.3f %.3f %.6f %.6f %.6f %.6f %.6f %.6f\n",w,rule,n,count/n,miss/n,early/n,ok/n/48,clean/n/48,fix/n/48,last/n/8,turn/pairs);
    }
}
