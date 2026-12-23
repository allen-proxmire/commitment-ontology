#define LOCAL_TEST
#include "third.cpp"
void measure(int N,int seed,int m,int rule,double dur,double width,int launch,int control){
    int tab[20][2]{},n[2]{};
    int paired[2][2]{};
    Param c{m,rule};
    RNG r(seed);
    for(int i=0;i<N;i++){
        State a=init(r,c),b=init(r,c);
        a.p[0].x*=.5;double time=dur+r.sym()*width;
        Noise first(r),next(r);
        Site pos[2];
        for(int u=0;u<2;u++){
            auto z=a;z.p[0].x+=u*.5;
            run(z,c,time,first);z.clear();
            pos[u]=z.p[1];pos[u].last=-INF;
        }
        if(control==1)for(auto &p:pos){p.f=776;p.n=0;}
        if(control==2)pos[1].x=pos[0].x=r.u();
        if(launch){
            b.p[1].x=0; // C at a renewal boundary
            for(int j=0;j<m;j++)b.air[j]={c.d*(1+c.jit*r.sym()),0};
        }
        int hit[2];
        for(int u=0;u<2;u++){
            auto y=response(pos[u],b,c,next);
            int k=min(y.k[4],19);tab[k][u]++;n[u]+=k;
            hit[u]=k>=5;
        }
        paired[hit[0]][hit[1]]++;
    }
    printf("%d %d %d %d %.2f %.2f %d %d %d %d %d %d",seed,N,m,rule,dur,width,launch,control,paired[0][0],paired[0][1],paired[1][0],paired[1][1]);
    for(int i=0;i<20;i++)if(tab[i][0]+tab[i][1])printf(" %d=%d/%d",i,tab[i][0],tab[i][1]);
    puts("");fflush(stdout);
}
#ifndef CHECK_GATE
int main(){
    puts("seed N units rule contact spread launch control both_below high_only low_only both_above arrivals_by_second_renewal=low/high");
    for(int m:{2,3})for(int l:{0,1})for(int t:{2,4,8,16})measure(6000,437491,m,m==2?4:1,t,0,l,0);
}
#endif
