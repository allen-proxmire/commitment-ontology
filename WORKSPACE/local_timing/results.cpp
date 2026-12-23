#include "route.hpp"
struct Stats{
    double hits=0,seen=0,issued=0,stopped=0,bill=0,filled=0,same=0,slow=0,bpay=0,first=0;
    void add(const Path& z){
        hits+=z.hits;seen+=z.seen;issued+=z.issued;stopped+=z.limited;
        bill+=z.bills+z.a[2].n;filled+=z.filled;bpay+=z.a[1].n;first+=z.use[1];
        for(int i=1;i<=z.filled;i++)same+=z.source[i];
        for(int i=1;i<=z.issued;i++)slow+=z.action[i];
    }
};
void run(int seed,int n,double p,double d=.8,double jit=.2){
    for(int policy:{0,255,256,15,240,192,252}){
        Stats s;
        for(int i=0;i<n;i++){
            Path z(seed+i,p,policy,32,d,jit);z.simulate();s.add(z);
        }
        printf("%d %d %.3f %.2f %.2f %d %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",
          seed,n,p,d,jit,policy,s.slow/s.issued,s.first/n,s.hits/n,s.seen/n,s.hits/s.seen,s.hits/s.bill,s.stopped/n,s.same/s.filled,s.bpay/n,s.bill/n,s.issued/n);
    }
}
int main(){
    puts("seed N p d jitter policy fraction_wait first_use hits arrivals acceptance hits_per_C_debit stopped matched_refills B_payments C_debits offers");
    for(int seed:{61540,113201})for(double p:{.125,.25,.375,.5,.625,.75,.875})run(seed,6000,p);
    for(double p:{.25,.5,.625})for(double d:{.4,.8})run(213000,4000,p,d,.4);
}
