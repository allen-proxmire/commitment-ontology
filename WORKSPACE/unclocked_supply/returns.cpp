// Test a local collector for fractional releases with the previous six clocks.
#include "../paired_traces/network.hpp"
#include <cmath>
void run(int q,int mode){
    // 0 freely pooled, 1 fractions held aside
    long long paid=0,rem=0,blocked=0,unequal=0,hops=0,miss=0,matched=0;
    constexpr int N=4096,L=6;
    for(int s=0;s<N;s++){
        int a[L],buffer[L]{},rep[L]{},initial=0;
        double progress[L];
        for(int i=0;i<L;i++){
            a[i]=q*(1+i)+q/2;initial+=a[i];
            progress[i]=(mix(80000+L*s+i)%1000)/1000.;
        }
        for(int t=0;t<16*q;t++){
            int total=0;
            for(int i=0;i<L;i++){
                if(progress[i]<1)progress[i]+=.4*a[i]/(a[i]+q);
                miss+=progress[i]>=1 && a[i]<q && a[i]+buffer[i]>=q;
                if(progress[i]>=1 && a[i]>=q){
                    a[i]-=q;buffer[i]+=q-1;rep[i]++;paid++;progress[i]--;
                    if(mode==0){a[i]+=buffer[i];buffer[i]=0;}
                    else if(buffer[i]>=q){a[i]+=q;buffer[i]-=q;}
                }
                assert(a[i]>=q/2 && buffer[i]>=0 && buffer[i]<q);
                if(mode)assert(a[i]%q==q/2 && buffer[i]==(rep[i]*(q-1))%q);
                total+=a[i]+buffer[i]+rep[i];
            }
            assert(initial==total);
            for(int j=0;j<L;j+=2){
                int u=j+t%2,v=(u+1)%L;
                if(a[u]==a[v]){
                    matched+=buffer[u]!=buffer[v];continue;
                }
                if(a[u]<a[v])swap(u,v);
                unequal++;
                if(a[u]<q+q/2){blocked++;continue;}
                double p=.2*log(double(a[u])/a[v]);assert(p<1);
                if((mix(s*1000000ULL+100*t+j)>>11)*0x1p-53<p){
                    a[u]-=q;a[v]+=q;hops++;
                }
            }
        }
        int total=0;
        for(int i=0;i<L;i++){rem+=buffer[i];total+=a[i]+buffer[i]+rep[i];}
        assert(total==initial);
    }
    if(mode)assert(blocked==0);
    printf("%d %d %lld %lld %lld %lld %lld %lld %lld\n",q,mode,paid,rem,unequal,blocked,hops,miss,matched);
}
int main(){
    puts("q collector renewals remainder_parts unequal blocked hops ready_but_fractions_reserved tied_free_different_total");
    for(int q:{2,4,8})for(int mode:{0,1})run(q,mode);
}
