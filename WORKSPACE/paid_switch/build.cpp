#include "model.hpp"
int main(){
    puts("build work prep n mean_B min_B max_B mean_paid_work mean_misses mean_install_after turns joint_33_80 ready side first_C joint_last8");
    for(int build:{0,1,2})for(int work:{0,-1,-2,16,8,4}){
        if(!build && work)continue;
        if(build==2 && work<0)continue;
        for(int prep:{2,1}){
            Setup k{build,work};
            double n=0,correct=0,ready=0,side=0,first=0,last=0,turn=0,pairs=0,used=0,count=0,miss=0,at=0;
            int lo=999,hi=0;
            sample(128,prep,[&](Start s){
                Trial r(s,k);
                int m=r.logs.size();
                lo=min(lo,m);hi=max(hi,m);assert(m>=80);
                n++;count+=m;used+=k.work>0?double(r.fuel)/k.work:r.burden/4.;miss+=r.miss;at+=r.install;
                for(int j=32;j<80;j++){
                    auto u=r.logs[j];assert(u.side>=0);
                    int high=u.side==u.ready;
                    correct+=high==s.h;ready+=u.ready==s.h;side+=u.side==s.h;first+=high==r.draws[0].who;
                }
                for(int j=m-8;j<m;j++)last+=(r.logs[j].side==r.logs[j].ready)==s.h;
                for(int j=2;j<int(r.draws.size());j++){pairs++;turn+=r.draws[j].who!=r.draws[j-1].who;}
            });
            printf("%d %d %d %.0f %.3f %d %d %.3f %.3f %.3f %.6f %.6f %.6f %.6f %.6f %.6f\n",
                build,work,prep,n,count/n,lo,hi,used/n,miss/n,at/n,turn/pairs,correct/n/48,ready/n/48,side/n/48,first/n/48,last/n/8);
        }
    }
}
