#include "score.hpp"
int main(){
    puts("seed size loop u d mode N ok sustained sites center_adjacent reached_distance reached_ok same_record d_pay spread mean_edge");
    for(int seed:{222100000,223100000})for(int n:{3,5,7,9,13,17})for(int loop:{0,1})for(int mode:{0,2}){
        int N=1000,ok=0,stable=0,absolute=0,inner=0,outer=0,both=0,same=0,delta=0;
        double total=0,diff=0;
        for(int j=0;j<N;j++){
            Plan p;World a(p,n,2,.4,true,seed+j,mode,loop);
            a.run(6);World b=a;kick(b);
            bool late=true,touched=false;
            int c=n/2;
            for(int k=1;k<=32;k++){
                a.run(6+k*.25);b.run(6+k*.25);assert(!a.dry&&!b.dry);
                auto e=[&](int i){return shift(a,b,i);};
                if(k*.25<.32*c-1.e-8)assert(abs(e(0))+abs(e(n-1))<1e-8);
                if(k<=24)touched|=max(abs(e(0)),abs(e(n-1)))>=.0625;
                if(k>=24)late&=error(a,b)<=.125;
            }
            bool full=error(a,b)<=.125,sites=true,record=true;
            double lo=INF,hi=-INF;
            for(int i=0;i<n;i++){
                double y=shift(a,b,i);
                lo=min(lo,y);hi=max(hi,y);
                sites&=abs(y)<=.125;
                record&=a.a[i].n==b.a[i].n;
                if(i||loop){
                    double x=abs(y-shift(a,b,(i+n-1)%n));
                    diff+=x/p.sides();
                    if(i==c||i==c+1)inner+=x<=.125;
                }
            }
            ok+=full;stable+=late;outer+=touched;both+=touched&&late;
            same+=record;absolute+=sites;total+=hi-lo;delta+=pays(b)-pays(a);
        }
        printf("%d %d %d 2 0.40 %d %d %d %d %d %d %d %d %d %.6f %.6f %.6f\n",seed,n,loop,mode,N,ok,stable,absolute,inner,outer,both,same,double(delta)/N,total/N,diff/N);
    }
}
