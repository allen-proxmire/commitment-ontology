#include "route.hpp"
struct Stats{
    double n=0,use=0,seen=0,stop=0,matched=0,collect=0,spend=0,issued=0,late=0,diff=0,sq=0;
    void add(const Path& z,int comparison){
        n++;use+=z.hits;seen+=z.seen;collect+=z.filled;spend+=z.a[2].n+z.bills;issued+=z.issued;
        for(int j=1;j<=z.filled;j++)matched+=z.source[j];
        for(int j=1;j<=z.issued;j++)late+=z.action[j];
        stop+=z.limited;
        double delta=comparison-z.hits;diff+=delta;sq+=delta*delta;
    }
    void print(int seed,int policy,int cost,double p,double d,double jit,double duration){
        double e=diff/n;
        printf("%d %.0f %d %d %.3f %.2f %.2f %.1f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",
          seed,n,policy,cost,p,d,jit,duration,late/issued,use/n,seen/n,use/seen,use/spend,stop/n,matched/collect,spend/n,e,sqrt(max(0.,sq/n-e*e)/(n-1)));
    }
};
void check(int seed,int N,double p,double d=.80,double jitter=.2,int cost=32,double duration=5){
    Stats s[6];int policies[]={252,0,255,257,258,256};
    for(int i=0;i<N;i++){
        Path a(seed+i,p,252,cost,d,jitter);a.simulate(duration);
        s[0].add(a,a.hits);
        for(int k=1;k<6;k++){
            Path v(seed+i,p,policies[k],cost,d,jitter);
            if(k==4){
                Path donor(seed+i+1600000,p,252,cost,d,jitter);donor.simulate(duration);
                for(int j=1;j<32;j++)v.script[j]=j<=donor.choices?donor.action[j]:v.coin.u()<.75;
            }
            v.simulate(duration);
            s[k].add(v,a.hits);
        }
    }
    for(int k=0;k<6;k++)s[k].print(seed,policies[k],cost,p,d,jitter,duration);
}
int main(){
    puts("seed N policy cost p d jitter duration waited hits arrivals use hits_per_debit stopped matched_refill C_debits local_minus_policy SE");
    for(int seed:{324980,761320})check(seed,12000,.50);
    for(double p:{.125,.375,.45,.5,.55,.625,.875})check(973820,3000,p);
    check(934001,4000,.5,.8,.4);
    check(934001,4000,.5,.4);
    check(934001,4000,.5,.8,.2,32,2);
    check(934001,4000,.5,.8,.2,16);
}
