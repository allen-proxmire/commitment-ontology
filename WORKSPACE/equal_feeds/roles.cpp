#include "units.hpp"
void trial(int seed,int N,Param c,double time){
    RNG r(seed);
    int breaks=0,both=0,causal=0,counts=0,held=0;
    long long n=0,stays=0,used=0,hops=0;
    double live=0;
    for(int i=0;i<N;i++){
        State z=init(r,c),w=z;
        Noise eta(r);
        w.p[0].x=fmod(w.p[0].x+.5,1.);
        Audit x,y;
        run(z,c,time,eta,&x);run(w,c,time,eta,&y);
        breaks+=z.broken;live+=z.now;both+=z.p[0].n>0 && z.p[1].n>0;
        stays+=z.stayed[0]+z.stayed[1];held+=z.stayed[0]>0 && z.stayed[1]>0;
        used+=z.served[0]+z.served[1];hops+=z.crossings;n+=z.p[0].n+z.p[1].n;
        bool different=x.length[1]!=y.length[1];
        counts+=different;
        for(int j=0;j<min(x.length[1],y.length[1]);j++)different|=abs(x.pay[1][j]-y.pay[1][j])>1.e-8;
        causal+=different;
        if(c.rule==0)assert(!different);
        if(i<1000){
            State copy=init(r,c);
            State rev=copy;reverse(rev.air,rev.air+rev.m);
            run(copy,c,time,eta);run(rev,c,time,eta);
            for(int k:{0,1})assert(copy.p[k].x==rev.p[k].x && copy.p[k].f==rev.p[k].f && copy.p[k].n==rev.p[k].n);
        }
    }
    printf("%d %d %d %d %d %.2f %.2f %.2f %d %d %d %d %d %.5f %.5f %.5f %.5f %.5f\n",seed,N,c.units,c.rule,c.cost,c.d,c.jit,time,breaks,both,held,causal,counts,live/N,n/double(N),stays/double(N),used/double(N),hops/double(N));
    fflush(stdout);
}
int main(){
    puts("seed N units rule cost d jitter end broken both_paid both_held B_changed B_count_changed time mean_paid mean_stays used_after_stay crossings");
    for(int m:{2,3})for(int rule:{0,1,2,3,4})trial(715101,30000,{m,rule},16);
    trial(949112,30000,{2,4},16);
    trial(949112,30000,{2,2},16);
    for(int rule:{2,4})for(double j:{0.,.5,.9,1.})trial(715101,10000,{2,rule,32,.30,j},16);
    for(double d:{.15,.60,.90})trial(715101,10000,{2,2,32,d,.2},16);
    for(int r:{1,2,4})trial(72311,5000,{2,r,0},32);
}
