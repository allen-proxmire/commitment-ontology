#include "network.hpp"
int main(){
    puts("threshold strict wear n mean_B mean_gaps any_gap mean_beats longest_ge7_run empty_given_gap cleared_from_positive_per_run used mean_score_17_48 turn reaching_48");
    for(int q:{114,150,180,210,240,270,360,480})for(int strict:{0,1})for(int period:{0,1,3,8}){
        if(strict && period!=1 && period!=0)continue;
        double reach=0,n=0,pay=0,gaps=0,any=0,len=0,week=0,zero=0,clear=0,spent=0,sc=0,turn=0,pairs=0;
        sample(48,2,[&](Start s){
            Options k;k.threshold=q;k.idle=period;k.strict=strict;
            s.a=s.a*q/114;s.c=s.c*q/114;
            Link r(s,{s.b,s.p,s.ptr,0},k);
            n++;pay+=r.logs.size();if(r.logs.size()>=48){reach++;sc+=r.score(s.h,16,48);}spent+=r.idlespent/8.;
            int mx=0;bool some=false;
            for(auto a:r.gaps)if(a[0]>=3){
                some=true;gaps++;len+=a[1];mx=max(mx,a[1]);zero+=a[3]==0;
                clear+=a[2]>0 && a[3]==0;
            }
            any+=some;week+=mx>=7;
            for(int i=2;i<int(r.draws.size());i++){pairs++;turn+=r.draws[i].who!=r.draws[i-1].who;}
        },390721);
        printf("%d %d %d %.0f",q,strict,period,n);
        for(double x:{pay/n,gaps/n,any/n,gaps?len/gaps:0.,week/n,gaps?zero/gaps:0.,clear/n,spent/n,reach?sc/reach:-1.,turn/pairs,reach/n})printf(" %.6f",x);
        puts("");
    }
}
