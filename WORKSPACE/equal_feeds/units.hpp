#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
using namespace std;
constexpr int U=1024;
constexpr double eps=1.e-10, INF=1.e8;
struct RNG{
    mt19937_64 g;
    RNG(int seed):g(seed){}
    double u(){return (g()>>11)*0x1p-53;}
    double sym(){return 2*u()-1;}
};
struct Site{
    int f=776,n=0;
    double x,s,last=-INF;
    double rate()const{return (7./3)*s*f/(U+f);}
    void move(double t){x=min(1.,x+t*rate());}
};
struct Leg{double eta; int to;};
struct Param{
    int units=2,rule=2,cost=32; // 0 reflect, 1 keep if empty, 2 recent send, 3 oracle, 4 renewal progress
    double d=.30,jit=.20;
};
struct State{
    Site p[2];Leg air[4];
    int m=0;
    // An anonymous unit stays in the site's free stock when f>=U.
    double lastPay[2]={-INF,-INF};
    int stayed[2]{},hits[2]{},served[2]{},firstUse[2]{},payKind[2]{},crossings=0;
    bool broken=false;
    double now=0;
    int balance()const{return p[0].f+p[1].f+m*U;}
    void send(int from,double eta){
        assert(m<4 && p[from].f>=U);p[from].f-=U;
        p[from].last=now;air[m++]={eta,1-from};
    }
    void clear(){
        for(auto& a:p){a.f%=U;a.last=-INF;}
        m=0;
    }
};
inline State init(RNG& r,Param c){
    State z;
    for(auto &a:z.p){a.x=r.u();a.s=1+.03*r.sym();}
    for(int i=0;i<c.units;i++)z.air[z.m++]={c.d*(1+c.jit*r.sym())*r.u(),int(r.u()<.5)};
    return z;
}
// Same flight draw for the k-th departure at either end across paired runs.
struct Noise{
    double v[2][512];
    Noise(RNG& r){for(auto& row:v)for(double& x:row)x=r.sym();}
};
struct Audit{
    double pay[2][100]{};
    int length[2]{},counts[2][100]{},kind[2][100]{};
};
inline void run(State& z,const Param& c,double end,const Noise& tape,Audit* log=nullptr,int limit=0){
    int seq[2]{},startN[2]={z.p[0].n,z.p[1].n};
    int start=z.balance()+c.cost*(z.p[0].n+z.p[1].n);
    auto launch=[&](int u){
        assert(seq[u]<512);
        z.send(u,z.now+c.d*(1+c.jit*tape.v[u][seq[u]++]));
    };
    while(z.now<end-eps && !z.broken){
        double when=end;
        for(int i=0;i<z.m;i++)when=min(when,z.air[i].eta);
        for(auto &a:z.p)if(a.f>=U)when=min(when,z.now+(1-a.x)/a.rate());
        assert(when>=z.now-eps);
        for(auto &a:z.p)a.move(when-z.now);
        z.now=when;
        int arriving[2]{};
        for(int j=0;j<z.m;){
            if(z.air[j].eta>when+eps){j++;continue;}
            arriving[z.air[j].to]++;z.air[j]=z.air[--z.m];z.crossings++;
        }
        for(int u=0;u<2;u++){
            auto& a=z.p[u];
            bool has=a.f>=U;
            int q=arriving[u];
            // Only when empty: progress since the most recent renewal certifies a flight.
            double lower=c.d*(1-c.jit);
            bool recent=!has && a.n>startN[u] && a.x<a.rate()*lower-eps;
            z.hits[u]+=q;
            a.f+=q*U;
            if(a.f>=U && a.x>=1-eps){
                a.f-=c.cost;a.n++;a.x=0;z.lastPay[u]=when;
                int kind=has?2:1;
                if(!z.firstUse[u])z.firstUse[u]=z.hits[u];
                if(!z.payKind[u])z.payKind[u]=kind;
                if(log){
                    int i=log->length[u]++;assert(i<100);
                    log->pay[u][i]=when;log->counts[u][i]=z.hits[u];log->kind[u][i]=kind;
                }
                z.served[u]+=has;
                // All funded runs stay above the fractional cost at every payment.
                assert(a.f>=(q+int(has))*U);
                for(int j=0;j<q+int(has);j++)launch(u);
            }else if(q){
                bool keep=!has && (c.rule==1 || (c.rule==2 && when-a.last<c.d*(1-c.jit)-eps)
                                  || (c.rule==3 && z.m>0)
                                  || (c.rule==4 && recent));
                if(keep && c.rule==4)assert(when-a.last<lower);
                z.stayed[u]+=keep;
                for(int j=0;j<q-int(keep);j++)launch(u);
            }
        }
        assert(z.balance()+c.cost*(z.p[0].n+z.p[1].n)==start);
        assert(z.m+(z.p[0].f>=U)+(z.p[1].f>=U)==c.units);
        if(limit && log && log->length[1]>=limit)return;
        if(!z.m){assert(c.rule==1 && c.units==2);z.broken=true;}
    }
}
