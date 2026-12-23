#include "travel.hpp"
struct Totals{
    double hits=0,arrive=0,cost=0,limited=0,waited=0,choices=0,dsq=0,d2sq=0,bsq=0;
};
void evaluate(int seed,int n,int style,double d=.8,double jitter=.2){
    const int policies[]={0,255,252,224,96,259,256,258};
    Totals group[8];
    for(int i=0;i<n;i++){
        int hit[8];
        int id=seed+i;
        for(int k=0;k<8;k++){
            Path a(id,.5,policies[k],32,d,jitter);
            layout(a,id,style);
            a.lowcut=7;a.cutoff=5;a.split=160;
            if(k==7){
                // Same external schedule. Use a different site's choices.
                Path b(id+5200000,.5,259,32,d,jitter);
                b.arm=a.arm;layout(b,id,style);b.lowcut=7;b.cutoff=5;b.split=160;
                b.simulate();
                for(int j=1;j<32;j++)a.script[j]=j<=b.choices?b.action[j]:0;
            }
            a.simulate();
            hit[k]=a.hits;
            auto& g=group[k];g.hits+=a.hits;g.arrive+=a.seen;g.cost+=a.a[2].n+a.bills;
            g.limited+=a.limited;g.choices+=a.choices;
            for(int j=1;j<=a.choices;j++)g.waited+=a.action[j];
        }
        for(int k=0;k<8;k++){
            group[k].dsq+=pow(hit[k]-hit[0],2);
            group[k].d2sq+=pow(hit[k]-hit[1],2);
            group[k].bsq+=pow(hit[k]-hit[7],2);
        }
    }
    for(int k=0;k<8;k++){
        auto g=group[k];
        printf("%d %d %d %.2f %.2f %d %.6f %.6f %.6f %.6f %.6f %.6f",seed,n,style,d,jitter,policies[k],g.hits/n,g.hits/g.arrive,g.waited/g.choices,g.limited/n,g.hits/g.cost,g.cost/n);
        for(int base:{0,1,7}){
            double diff=(g.hits-group[base].hits)/n;
            double sq=base==0?g.dsq:(base==1?g.d2sq:g.bsq);
            printf(" %.6f %.6f",diff,sqrt(max(0.,sq/n-diff*diff)/(n-1)));
        }
        puts("");
    }
}
int main(){
    puts("seed N layout d jitter mask hits accepted wait_fraction stopped hits_per_debit C_debits vs_now SE_now vs_wait SE_wait vs_copy SE_copy");
    for(int seed:{28127841,30031015})evaluate(seed,12000,2);
    for(int style:{0,1,3,4,5})evaluate(32331844,5000,style);
    evaluate(32331844,5000,2,.8,.4);
    evaluate(32331844,5000,2,.4);
}
