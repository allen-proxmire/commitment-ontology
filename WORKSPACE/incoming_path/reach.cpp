#include "score.hpp"
int main(){
    puts("seed size geometry amplitude radius N peak_mean peak_over_initial over_fixed over_relative final_mean all_ok");
    for(int seed:{240100000,241100000})for(int n:{5,9,17})for(int ring:{0,1})for(double h:{.0625,.125,.25,.5}){
        int N=500,ok=0;double peak[9]{},last[9]{};int big[9]{},relative[9]{};
        for(int j=0;j<N;j++){
            Plan p;World a(p,n,2,.4,true,seed+j,2,ring);
            if(ring){
                for(int i:{n-1,1}){
                    int k=2*i-1;assert(p.edge(a.q[k].i,a.q[k].j)==i);
                    a.q[k]=a.q[--a.m];
                }
                p.trim=true;a.check();
            }
            a.run(6);World b=a;int c=n/2;b.a[c].x+=b.a[c].x>=.5?-h:h;
            double high[9]{};
            for(int k=1;k<=32;k++){
                a.run(6+k*.25);b.run(6+k*.25);assert(!a.dry&&!b.dry);
                for(int r=1;r<=c;r++){
                    double e=max(abs(shift(a,b,c-r)),abs(shift(a,b,c+r)));
                    if(.25*k<.32*r-1.e-9)assert(e<1.e-8);
                    high[r]=max(high[r],e);
                    if(k==32)last[r]+=e;
                }
            }
            for(int r=1;r<=c;r++){
                peak[r]+=high[r];big[r]+=high[r]>=.0625;relative[r]+=high[r]>=.125*h;
            }
            ok+=error(a,b)<=.125;
        }
        for(int r=1;r<=n/2;r++)printf("%d %d %d %.4f %d %d %.7f %.7f %d %d %.7f %d\n",seed,n,ring,h,r,N,peak[r]/N,peak[r]/N/h,big[r],relative[r],last[r]/N,ok);
    }
}
