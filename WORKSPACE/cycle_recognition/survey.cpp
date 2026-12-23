#include "cycle.hpp"
constexpr int bins=24;
void scan(Config c,int n){
    Random r(139892);
    int hist[2][bins]{},wait=0,sent=0;
    double co=0;
    for(int j=0;j<n;j++){
        auto a=pairRun(r,c),b=pairRun(r,c);
        wait+=a.wait;sent+=a.launched;
        for(int u=0;u<2;u++){
            double q=wrap(a.x[0]-(u?b:a).x[1]);
            hist[u][int(bins*q)]++;
            if(!u)co+=cos(2*acos(-1)*q);
        }
    }
    double tv=0;
    for(int j=0;j<bins;j++)tv+=abs(hist[0][j]-hist[1][j])/(2.*n);
    printf("%d %.3f %.3f %.3f %.3f %.3f %d %.6f %.6f %.6f\n",c.rule,c.delay,c.width,c.jitter,c.spread,c.stop,n,wait/double(sent),co/n,tv);
}
int main(){
    puts("rule delay duration jitter rate_spread break N waits_per_shipment mean_cos distance_24");
    for(int rule:{0,1,2,3,4})for(double delay:{.1,.2,.3,.4,.5,.6,.7}){
        Config c;c.rule=rule;c.delay=delay;scan(c,12000);
    }
    for(double w:{.1,.2,.3,.4,.5})for(double delay:{.15,.35,.55}){
        Config c;c.width=w;c.delay=delay;c.spread=.03;scan(c,12000);
    }
}
