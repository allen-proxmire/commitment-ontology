#include "relay.hpp"
int main(){
    puts("start_parts cost_parts trip runs broke dormant mean_paid mean_a mean_b mean_time mean_arrivals mean_wait_per_pay mean_other_free_if_break");
    for(int start:{768,776})for(int cost:{512,256,128,64,32,16})for(double d:{.15,.3,.6}){
        Random r(67510);
        Config c;c.initial=start;c.cost=cost;c.trip=d;
        const int N=4096;
        int broken=0,dormant=0;
        double sum=0,n0=0,n1=0,t=0,h=0,w=0,other=0;
        for(int i=0;i<N;i++){
            Pair g(r,c);
            while(g.live && (g.a[0].f || g.a[1].f)){
                g.land(c,r.sym());assert(g.arrivals<250000);
            }
            int k=start/cost;
            if(g.live){
                dormant++;assert(g.paid==2*k && start%cost==0);
                for(int j=0;j<8;j++){bool claim=g.land(c,r.sym());assert(!claim);}
                // reported values include the eight verification crossings
            }else{
                broken++;assert(start%cost>0 && g.a[g.target].n==k+1);
                other+=g.a[g.target^1].f/double(U);
            }
            assert(g.paid<=2*k+int(start%cost!=0));
            sum+=g.paid;n0+=g.a[0].n;n1+=g.a[1].n;
            t+=g.time;h+=g.arrivals;w+=g.wait;
        }
        printf("%d %d %.2f %d %d %d %.5f %.5f %.5f %.5f %.5f %.5f %.5f\n",start,cost,d,N,broken,dormant,sum/N,n0/N,n1/N,t/N,h/N,w/sum,broken?other/broken:0);
    }
}
