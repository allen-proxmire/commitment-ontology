#include "star.hpp"
double distance(double x){return abs(remainder(x,1.));}
double gap(const Star& s){return s.a[1].x-s.a[0].x;}
void runTo(Star& s,double t){
    vector<double> ignore;
    s.next(INF,t,ignore);
    for(int i=0;i<=s.n;i++)s.a[i].x=min(1.,s.a[i].x+(t-s.now)*s.rate(i));
    s.now=t;s.check();
}
int main(){
    puts("seed leaves units d law N selected time mean_error SE within_eighth control_together perturbed_together");
    for(int seed:{195100000,196100000})for(int n:{1,2,5})for(int u:{1,2,3})for(double d:{.25,.40,.65})for(int law:{0,1,2}){
        int N=4000,m=0;
        double sums[9]{},sq[9]{};
        int near[9]{},same[9]{},alt[9]{};
        for(int i=0;i<N;i++){
            double tape[17][2][64];
            Star a(n,u,d,seed+i,tape);

            runTo(a,6);
            if(a.a[1].x<.5)continue;
            a.boost=law==1;a.fast=law==2;
            Star b=a;b.a[1].x-=.5;m++;
            for(int j=0;j<=8;j++){
                runTo(a,6+j);runTo(b,6+j);
                double e=distance(gap(a)-gap(b));
                sums[j]+=e;sq[j]+=e*e;near[j]+=e<=.125;
                same[j]+=distance(gap(a))<=.125;alt[j]+=distance(gap(b))<=.125;
            }
        }
        for(int j=0;j<=8;j++)if((n==1&&u==2&&d==.4)||j==0||j==2||j==8)printf("%d %d %d %.2f %d %d %d %d %.6f %.6f %d %d %d\n",seed,n,u,d,law,N,m,j+6,sums[j]/m,sqrt((sq[j]/m-pow(sums[j]/m,2))/(m-1)),near[j],same[j],alt[j]);
    }
}
