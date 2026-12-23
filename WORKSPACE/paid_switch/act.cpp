#include "model.hpp"
#include <cmath>
int main(){
    puts("gate lag jitter credit prep n mean_B paid_work accuracy first_C ready side lag_low lag_high changed_B changed_next_source changed_8_source_times changed_8_winners altered_next_B post_flip_score mid_misses");
    for(int setting=0;setting<7;setting++)for(int gate:{0,1,2,3}){
        int lag=setting==3?7:setting==4?9:setting==5?32:8;
        int jitter=setting==2?10:0,prep=setting==1?1:2;
        Setup k{1,8,gate,lag,jitter,0,setting!=6,1};
        double n=0,count=0,work=0,ok=0,first=0,ready=0,side=0,lagSum[]={0.,0.};
        double changed=0,next=0,any=0,who=0,bnext=0,flipped=0,slip=0;
        sample(128,prep,[&](Start s){
            Trial r(s,k);
            auto intervention=k;intervention.flip=64;
            Trial z(s,intervention);
            assert(r.logs.size()>=96 && z.logs.size()>=96);
            n++;count+=r.logs.size();work+=r.fuel/8.;
            for(int j=32;j<80;j++){
                auto u=r.logs[j];assert(u.side>=0);
                int high=u.side==u.ready;
                ok+=high==s.h;first+=high==r.draws[0].who;
                lagSum[s.h]+=u.paid-u.arrival;
                ready+=u.ready==s.h;side+=u.side==s.h;
                slip+=u.side!=(j%2);
            }
            int j=64;
            auto a=r.logs[j],b=z.logs[j];
            assert(a.arrival==b.arrival && a.ready==b.ready && a.side!=b.side);
            changed+=a.paid!=b.paid;
            bnext+=r.logs[j+1].paid!=z.logs[j+1].paid;
            for(int i=65;i<=80;i++)flipped+=(z.logs[i].ready==z.logs[i].side)==s.h;
            int i=0;
            while(r.draws.at(i).t<a.arrival){
                assert(r.draws[i].t==z.draws[i].t && r.draws[i].who==z.draws[i].who);
                i++;
            }
            next+=r.draws[i].t!=z.draws[i].t;
            bool shift=false,other=false;
            for(int m=i;m<i+8;m++){
                shift|=r.draws.at(m).t!=z.draws.at(m).t;
                other|=r.draws[m].who!=z.draws[m].who;
            }
            any+=shift;who+=other;
            if(gate==0 || gate==3)assert(!shift && !other && a.paid==b.paid);
        },449316);
        printf("%d %d %d %d %d %.0f %.3f %.4f",gate,lag,jitter,k.credit,prep,n,count/n,work/n);
        for(double u:{ok,first,ready,side,2*lagSum[0],2*lagSum[1]})printf(" %.6f",u/n/48);
        for(double u:{changed,next,any,who,bnext,flipped/16,slip/48})printf(" %.6f",u/n);
        puts("");
    }
}
