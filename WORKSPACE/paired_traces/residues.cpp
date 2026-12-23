#include "network.hpp"
#include <cmath>
void run(int q,int phased,int uneven){
    constexpr int N=4096,L=6;
    long long common=0,all=0,returns=0,gaps=0,denied=0,hops=0,repeat=0,below=0;
    for(int s=0;s<N;s++){
        int a[L],c[L]{},initial=0,paid=0;double progress[L];
        for(int i=0;i<L;i++){
            a[i]=q*(uneven?1+i:3)+q/2;initial+=a[i];
            progress[i]=phased?(mix(80000+L*s+i)%1000)/1000.:0.;
        }
        bool prev=true;
        for(int t=0;t<16*q;t++){
            for(int i=0;i<L;i++){
                if(progress[i]<1)progress[i]+=.4*a[i]/(a[i]+q);
                if(progress[i]>=1 && a[i]>=q){
                    a[i]--;c[i]++;paid++;progress[i]--;
                }
            }
            bool same=true;int sum=paid;
            for(int i=0;i<L;i++){
                assert(a[i]>=q/2 && (a[i]+c[i])%q==q/2);
                same&=a[i]%q==a[0]%q;sum+=a[i];
            }
            assert(sum==initial);
            common+=same;all++;returns+=same&&!prev;prev=same;
            for(int j=0;j<L;j+=2){
                int u=j+(t%2),v=(u+1)%L;
                if(a[u]==a[v])continue;
                if(a[u]<a[v])swap(u,v);
                gaps++;
                if(a[u]<q+q/2){denied++;continue;}
                double p=.2*log(double(a[u])/a[v]);assert(p<1);
                if((mix(s*1000000ULL+100*t+j)>>11)*0x1p-53<p){
                    a[u]-=q;a[v]+=q;hops++;
                }
            }
        }
        repeat+=paid;int rest=paid;
        for(int i=0;i<L;i++){rest+=a[i];below+=a[i]<q;}
        assert(rest==initial);
        if(!phased&&!uneven)assert(prev && !denied);
    }
    printf("%d %d %d %lld %lld %lld %lld %lld %lld %lld %lld\n",q,phased,uneven,common,all,returns,gaps,denied,hops,repeat,below);
}
int main(){
    puts("denom different_phases uneven_stock uniform_steps steps regained unequal_pairs blocked hops renewals end_below_one");
    for(int q:{2,4,8})for(int p:{0,1})for(int u:{0,1})run(q,p,u);
}
