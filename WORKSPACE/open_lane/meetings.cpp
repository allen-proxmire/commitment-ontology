#include "network.hpp"
#include <deque>
struct Row{
    double n=0,hi=0,gap=0,quiet=0,old=0,spent=0,empty=0,even=0,raw=0,adjust=0;
    double score[2]{},base[2]{},paid=0,left=0,first=0,inside=0;
    void add(int t,int initial,int balance,int h,const Link& r){
        n++;inside+=r.idlespent/8.;hi+=h;gap+=t;quiet+=t==0;old+=initial==0;spent+=(initial-balance)/8.;
        empty+=balance==0;even+=balance%2==0;paid+=r.logs.size();left+=r.stranded;
        double a=r.score(h);raw+=a;score[h]+=a;base[h]++;adjust+=r.score(h,32,80,balance%2);
        first+=r.score(r.draws[0].who);
    }
    void show(){
        printf(" %.0f",n);
        for(double v:{hi,gap,quiet,old,spent,empty,even,raw,adjust,first,paid,left,inside})printf(" %.6f",v/n);
        printf(" %.6f\n",.5*(score[0]/base[0]+score[1]/base[1]));
    }
};
int main(){
    puts("rivals wear_period queue reserve n high gap no_gap empty_before spent empty_after even_after score adjusted first_C mean_renew stranded within_cost balanced_score");
    for(int supply:{128,0})for(int count:{1,2,4,8})for(int period:{0,1,3,8,36,-1,-2,-3})for(int queued:{0,1}){
        if(queued && (period!=1 || supply!=128))continue;
        Row row;
        for(unsigned world=0;world<64;world++){
            mt19937 g(762431+world);
            auto newpair=[&](){
                Start s{int(g()%114),int(g()%114),0,int(g()%2),0,0,int(g()%2),int(1+2*(g()%2)),int(1+2*(g()%2)),unsigned(104+g()%49)};
                return s;
            };
            Receiver z{int(g()%108),int(g()%3),int(g()%5),0};
            deque<Start> q;
            for(int i=0;i<count;i++)q.push_back(newpair());
            for(int n=0;n<36;n++){
                int gap=999,best=-1;
                for(int i=0;i<count;i++){
                    auto& s=q[i];int speed=5+2*s.h;
                    if(queued && n){s.a=max(s.a,114);s.c=max(s.c,114);}
                    int t=max(0,(113-max(s.a,s.c))/speed);
                    if(t<gap){gap=t;best=i;}
                }
                int was=z.tank;
                for(int step=1;step<=gap;step++){
                    if(z.b<108)z.b+=3;
                    z.pos=(z.pos+1)%3;
                    if((period<0 && z.tank%2) || (period>0 && step%period==0 && z.tank))z.tank--;
                }
                for(auto& s:q){int speed=5+2*s.h;
                    if(s.a<114)s.a+=speed*gap;
                    if(s.c<114)s.c+=speed*gap;
                }
                auto s=q[best];q.erase(q.begin()+best);
                for(auto& rival:q){
                    if(rival.a<114)rival.a+=5+2*rival.h;
                    if(rival.c<114)rival.c+=5+2*rival.h;
                }
                Options k;k.reserve=supply?supply:int(s.seed);
                if(period==-2 || period==-3){k.idle=-1;k.strict=period==-3;}
                Link run(s,z,k);
                assert(run.draws[0].t==0 && run.logs.size()>=80);
                if(n>=4)row.add(gap,was,z.tank,s.h,run);
                z=run.z;
                if(n+1<36)q.push_back(newpair());
            }
        }
        printf("%d %d %d %d",count,period,queued,supply);row.show();
    }
}
