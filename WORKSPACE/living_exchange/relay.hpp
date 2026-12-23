#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
using namespace std;
constexpr int U=1024;
constexpr double eps=1e-11;
struct Random{
    mt19937_64 engine;
    Random(int seed):engine(seed){}
    double u(){return (engine()>>11)*0x1p-53;}
    double sym(){return 2*u()-1;}
};
struct Site{
    int f=768,n=0;
    double x=0,s=1;
    double rate()const{return (7./3)*s*f/(U+f);}
};
struct Config{
    int cost=32,initial=776;
    double trip=.30,jitter=.2,spread=.03;
    bool stretch=false;
};
struct Pair{
    Site a[2];
    int target,initial,arrivals=0,returns=0,paid=0;
    double time=0,due=0,wait=0;
    bool live=true;
    Pair(Random& r,const Config &c){
        for(auto& p:a){p.f=c.initial;p.x=r.u();p.s=1+c.spread*r.sym();}
        target=r.u()<.5;initial=2*c.initial+3*U;
        due=c.trip*(1+c.jitter*r.sym())*r.u();
    }
    void check(const Config& c)const{
        assert(a[0].f>=0 && a[1].f>=0 && paid==a[0].n+a[1].n);
        assert(initial==a[0].f+a[1].f+2*U+(live?U:0)+paid*c.cost);
        for(auto p:a)assert(p.f<U && p.x>=0 && p.x<=1);
        assert(returns==arrivals-int(!live));
    }
    void advance(double t){
        assert(t>=time && t<=due+eps);
        for(auto& p:a){
            double v=p.rate(),dt=t-time;
            if(v>0)wait+=max(0.,dt-(1-p.x)/v);
            p.x=min(1.,p.x+dt*v);
        }
        time=t;
    }
    bool land(const Config& c,double noise){
        assert(live);advance(due);arrivals++;
        Site &p=a[target];
        bool renew=p.x>=1-eps;
        if(renew){
            // Use arriving whole. Release previous holding less record.
            p.x=0;paid++;p.n++;p.f+=U-c.cost;
            if(p.f>=U)p.f-=U; // assemble the next flight immediately
            else live=false;
        }
        // An unclaimed unit is simply reflected.
        if(live){
            returns++;
            double factor=c.stretch?double(U+c.initial)/(U+p.f):1.;
            due=time+c.trip*(1+c.jitter*noise)*factor;
            target^=1;
        }
        check(c);return renew;
    }
    void until(const Config& c,Random& r,double limit){
        while(live && due<=limit)land(c,r.sym());
        if(live)advance(limit);
        check(c);
    }
};
