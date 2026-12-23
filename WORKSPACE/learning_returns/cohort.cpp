#define COHORT
#include "neighbours.cpp"
// For the stronger test every ordered pair must meet the same timing criterion.
struct Check {int edge=0,whole=0,chain=0,core=0;};
Check score(Trace& h,double t,double at){
    int edges=0,pairs=0,chain=0,core=0;
    for(int i=0;i<L;i++)for(int j=0;j<L;j++)if(i!=j){
        bool ok=close(h.pay[i],h.pay[j],t,at);
        if(j==(i+1)%L){edges+=ok;if(i&&j)chain+=ok;}
        pairs+=ok;
        if(i&&j)core+=ok;
    }
    return {edges==L,pairs==L*(L-1),chain==L-2,core==(L-1)*(L-2)};
}
void check(int seed,int N,int slots,int cost,double at,double horizon,double early,double late){
    int eligible=0,full=0,chain=0,group=0;
    int edge[3]{},whole[3]{},core[3]{},path[3]{},retained[3]{},intact[3]{},same[3]{},stable[3]{};
    for(int i=0;i<N;i++){
        Check before;
        for(int change=0;change<3;change++){
            auto h=simulate(seed+i,.30,slots,change,cost,at,horizon);
            auto a=score(h,early,at),b=score(h,late,at);
            if(!change){
                before=a;eligible+=a.edge;full+=a.whole;chain+=a.chain;group+=a.core;
            }
            assert(before.edge==a.edge&&before.whole==a.whole&&before.chain==a.chain&&before.core==a.core);
            edge[change]+=b.edge;whole[change]+=b.whole;core[change]+=b.core;path[change]+=b.chain;
            retained[change]+=b.edge&&a.edge;intact[change]+=b.whole&&a.whole;
            same[change]+=b.chain&&a.chain;stable[change]+=b.core&&a.core;
        }
    }
    for(int i=0;i<3;i++)printf("%d %d %d %d %.1f %.1f %.1f %d %d %d %d %d %d %d %d %d %d %d %d %d\n",
        seed,N,slots,cost,early,at,late,i,eligible,i==2?-1:edge[i],i==2?-1:retained[i],
        full,i==2?-1:whole[i],i==2?-1:intact[i],chain,path[i],same[i],group,core[i],stable[i]);
}
int main(){
    puts("seed N slots cost early change_time late change early_ring late_ring both_ring early_all late_all both_all early_chain late_chain both_chain early_five late_five both_five");
    for(int k:{1,2,3,4})check(318455,3000,k,32,7.5,15,1,9);
    for(int k:{1,2})check(438824,1800,k,2,22,45,15,37);
}
