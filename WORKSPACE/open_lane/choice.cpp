#include "network.hpp"
int main(){
    puts("threshold moving_order gate n next_B next_draw_time any_draw_time next_winner any_winner winner_by_32 no_change_in_deliveries_pre");
    for(int q:{114,130,150,180,210,240,270,300,360,480})for(int moving:{0,1,2,3,4})for(int gate:{0,1}){
        if(!gate && q!=114)continue;
        if(moving>1 && q!=114 && q!=150)continue;
        int n=0,B=0,next=0,any=0,immediate=0,changed=0,late=0;
        sample(64,2,[&](Start s){
            s.a=s.a*q/114;s.c=s.c*q/114;
            Options k;k.threshold=q;k.gate=gate;k.fastOrder=moving;
            Receiver z{s.b,s.p,s.ptr,0};
            Link a(s,z,k);k.swapAfter=64;Link b(s,z,k);
            n++;
            for(int j=0;j<64;j++)assert(a.logs.at(j).paid==b.logs.at(j).paid);
            assert(a.logs[64].arrival==b.logs[64].arrival && a.logs[64].ready==b.logs[64].ready);
            B+=a.logs[64].paid!=b.logs[64].paid;
            int i=0;
            while(a.draws[i].t<a.logs[64].arrival){
                assert(a.draws[i].t==b.draws[i].t && a.draws[i].who==b.draws[i].who);
                i++;
            }
            next+=a.draws[i].t!=b.draws[i].t;
            immediate+=a.draws[i].who!=b.draws[i].who;
            bool time=false,who=false;
            for(int j=i;j<i+32;j++){
                who|=a.draws.at(j).who!=b.draws.at(j).who;time|=a.draws[j].t!=b.draws[j].t;
                if(j==i+7){any+=time;changed+=who;}
            }
            late+=who;
        },999222);
        printf("%d %d %d %d",q,moving,gate,n);
        for(int v:{B,next,any,immediate,changed,late,n})printf(" %.6f",double(v)/n);
        puts("");
    }
}
