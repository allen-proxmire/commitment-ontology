#include "score.hpp"
// Matched event histories. A record stores only debit count at a site.
void launch(World& w,double lead){
    w.m=0;
    for(int i=0;i<5;i++){
        auto& a=w.a[i];a.n=1;a.f=744;w.t=i==2?-lead:0;
        a.x=-w.t*a.rate();w.stamp[i][1]=w.t;
        for(int j:{i-1,i+1})if(j>=0&&j<5){a.f+=U;w.send(i,j);}
    }
    w.t=0;w.check();
}
int main(){
    puts("seed N round identical_debit_common_time shifted_prior_count changed_then_equal mean_lead mean_range min_lead max_lead");
    for(int seed:{209100000,210100000}){
        int N=4000,same[20]{},seen[20]{},back[20]{};
        double mean[20]{},spread[20]{},lo[20],hi[20];
        fill_n(lo,20,INF);fill_n(hi,20,-INF);
        for(int j=0;j<N;j++){
            Plan p;World a(p,5,2,.4,true,seed+j,2),b=a;
            launch(a,0);launch(b,.1);
            a.run(14);b.run(14);assert(!a.dry&&!b.dry);
            bool prior=false;
            for(int k=1;k<=12;k++){
                int n=k+1;double a0=INF,a1=-INF,last=-INF,next=INF;
                for(int i=0;i<5;i++){
                    assert(min(a.a[i].n,b.a[i].n)>n);
                    double t=a.stamp[i][n],u=b.stamp[i][n],x=t-u;
                    assert(x>=-1.e-9&&x<=.1+1.e-9);
                    prior|=x>1.e-7;
                    a0=min(a0,x);a1=max(a1,x);
                    last=max({last,t,u});next=min({next,a.stamp[i][n+1],b.stamp[i][n+1]});
                    mean[k]+=x*.2;
                }
                // A common observation interval where both have paid n at every site.
                same[k]+=last<next;seen[k]+=prior;back[k]+=prior&&last<next;
                spread[k]+=a1-a0;lo[k]=min(lo[k],a0);hi[k]=max(hi[k],a1);
            }
        }
        for(int k=1;k<=12;k++)printf("%d %d %d %d %d %d %.9f %.9f %.9f %.9f\n",seed,N,k,same[k],seen[k],back[k],mean[k]/N,spread[k]/N,lo[k],hi[k]);
    }
    puts("seed N time identical_record all_links_ok both mean_extra_debits");
    for(int seed:{224100000,225100000}){
        const int N=4000;int same[5]{},ok[5]{},joint[5]{},debit[5]{};
        for(int j=0;j<N;j++){
            Plan p;World a(p,5,2,.4,true,seed+j,2);a.run(6);
            World b=a;kick(b);
            for(int k=0;k<=4;k++){
                a.run(6+2*k);b.run(6+2*k);assert(!a.dry&&!b.dry);
                bool identical=true;
                for(int i=0;i<5;i++)identical&=a.a[i].n==b.a[i].n;
                bool yes=error(a,b)<=.125;
                same[k]+=identical;ok[k]+=yes;joint[k]+=yes&&identical;
                debit[k]+=pays(b)-pays(a);
            }
        }
        for(int k=0;k<=4;k++)printf("%d %d %d %d %d %d %.6f\n",seed,N,6+2*k,same[k],ok[k],joint[k],double(debit[k])/N);
    }
}
