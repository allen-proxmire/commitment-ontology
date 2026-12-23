#include "units.hpp"
// Reuse one unit per site on separate return paths. Remove any resident
// whole unit at each change of route. Working stock and progress carry on.
void alone(Site& a,double t,const Param& c,RNG& r){
    double next=2*c.d*r.u(),now=0;
    while(next<=t){
        a.move(next-now);now=next;
        if(a.x>=1-eps){a.x=0;a.n++;a.f-=c.cost;assert(a.f>0);}
        next+=c.d*(2+c.jit*(r.sym()+r.sym()));
    }
    a.move(t-now);
}
struct Read{
    int tr[13]{};
    double sum=0,square=0;
    void obs(double a,double b,bool train){
        int x=int(a*12),y=int(b*12);
        if(train){tr[x]++;tr[y]--;}
        else{
            auto vote=[&](int u){return (tr[u]>0)-(tr[u]<0);};
            double s=.5+.25*(vote(x)-vote(y));
            sum+=s;square+=s*s;
        }
    }
};
void trial(int seed,int N,int m,int segments,double gaps,bool reset=false,double jitter=.2){
    Param c{m,m==2?4:1};c.jit=jitter;
    RNG r(seed);
    Read test[4];int mixed=0;
    for(int i=0;i<2*N;i++){
        State z=init(r,c);
        z.p[0].x*=.5;
        Site p[2][2]={{z.p[0],z.p[1]},{z.p[0],z.p[1]}};p[1][0].x+=.5;
        for(int j=0;j<segments;j++){
            if(j && gaps>0){
                double gap=gaps/(segments-1);
                for(int a=0;a<2;a++){
                    RNG s=r;alone(p[0][a],gap,c,s);alone(p[1][a],gap,c,r);
                }
            }
            State next=init(r,c);Noise eta(r);
            for(int u=0;u<2;u++){
                State a=next;
                for(int k=0;k<2;k++)a.p[k]=p[u][k];
                if(reset)a.p[0].x=z.p[0].x+.5*u;
                run(a,c,8./segments,eta);
                assert(!a.broken);a.clear();
                for(int k=0;k<2;k++){
                    p[u][k]=a.p[k];
                    assert(p[u][k].f==776-c.cost*p[u][k].n);
                }
            }
        }
        double after[]={0,1,4,8};
        // Same post-contact arrival sequence at all sampling times.
        RNG sample(r.g());
        for(int j=0;j<4;j++){
            Site b[2]={p[0][1],p[1][1]};
            for(auto& a:b){RNG q=sample;alone(a,after[j],c,q);}
            test[j].obs(b[0].x,b[1].x,i<N);
            if(j==2 && i>=N)mixed+=b[0].n>p[0][1].n && b[1].n>p[1][1].n;
        }
    }
    printf("%d %d %d %d %.2f %d %.2f %d",seed,N,m,segments,gaps,reset,jitter,mixed);
    for(auto x:test){
        double v=x.sum/N;
        printf(" %.6f %.6f",v,sqrt(max(0.,x.square/N-v*v)/(N-1)));
    }
    puts("");fflush(stdout);
}
int main(){
    puts("seed N units contacts gap_total reset_A jitter both_replays_renewed_by4 now se after1 se after4 se after8 se");
    for(int m:{2,3}){
        trial(78707,12000,m,1,0);
        for(int n:{2,4,8})trial(78707,12000,m,n,2);
        trial(78707,12000,m,8,0);
        trial(78707,12000,m,8,2,true);
        for(int n:{2,8})trial(928216,12000,m,n,2);
    }
}
