#include "score.hpp"
// No limits on receipt from the first event. Place all eight visits
// randomly among links, or start all eight on one link.
int main(){
    puts("seed init d mode N full_pattern6 full_pattern14 phased_both endpoints_ok links_live balanced peak dry");
    for(int seed:{246100000,247100000})for(int init:{0,1,2})for(double d:{.4})for(int mode:{13,14,15,16,17,18,19}){
        const int N=2000;
        int pre=0,end=0,twin=0,ok=0,live=0,balanced=0,peak=0,dry=0;
        for(int id=seed;id<seed+N;id++){
            Plan p;World a(p,5,2,d,true,id,mode);
            if(init){
                RNG r(id+2671902);
                int link=1+r.g()%4;
                for(int k=0;k<a.m;k++){
                    int x=init==1?1+r.g()%4:link;
                    bool out=a.q[k].i<a.q[k].j;
                    a.q[k].i=x-out;a.q[k].j=x-!out;
                }
                a.check();
            }
            auto settled=[](const World& w){
                for(int i=0;i<5;i++)for(int k=w.a[i].n-2;k<=w.a[i].n;k++)
                    if(k<1||!w.proper[i][k])return false;
                return true;
            };
            a.run(6);pre+=settled(a);
            World b=a;kick(b);
            a.run(14);b.run(14);
            peak=max(peak,a.loadpeak);
            if(a.dry||b.dry){dry++;continue;}
            end+=settled(a);twin+=settled(a)&&settled(b);
            ok+=error(a,b)<=.125;
            int lo=20,hi=0;
            for(int i=1;i<5;i++){
                int k=a.held[i][i-1]+a.held[i-1][i];
                for(int h=0;h<a.m;h++)k+=p.edge(a.q[h].i,a.q[h].j)==i;
                lo=min(lo,k);hi=max(hi,k);
            }
            live+=lo>0;balanced+=lo==hi;
        }
        printf("%d %d %.2f %d %d %d %d %d %d %d %d %d %d\n",seed,init,d,mode,N,pre,end,twin,ok,live,balanced,peak,dry);
    }
}
