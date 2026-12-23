#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
constexpr double INF=1e8,EPS=1e-10;
struct Config {
    int rule=1; // 0 no effect, 1 drain and wait, 2 smaller drain, 3 extra free unit, 4 rate-only comparison
    double delay=.2,width=.3,jitter=.03,spread=0,stop=16;
    bool passive=false;
    int denom=0; // when positive, retain all release in place and supply whole top-ups
    double cutoffRange=0;
};
struct Clock {
    double x=0, speed=1, in=INF, release=INF;
    int paid=0, launched=0, landed=0, waits=0;
    bool slow() const{return release<INF;}
    double stock(int q)const{return q?2.-(.5+paid%q)/q:1.5;}
    double factor(int r,int q=0)const{
        if(q){
            assert(r==1 || r==0);
            double b=stock(q);
            return (b-(r && slow()?1:0))/((1+b)*.6);
        }
        if(!slow() || !r)return 1;
        if(r==2)return 2./3;
        if(r==3)return (2.5/3.5)/(.6);
        return 1./3;
    }
};
struct End { double x[2],speed[2]; int wait,launched,loops[2]; };
struct Random {
    mt19937_64 gen;
    Random(int seed):gen(seed){}
    double u(){return (gen()>>11)*0x1p-53;}
    double sym(){return 2*u()-1;}
};
inline double wrap(double x){return x-floor(x);}
inline End pairRun(Random& r,const Config &cfg){
    Clock c[2];
    for(auto& a:c){a.x=r.u();a.speed=1+cfg.spread*r.sym();}
    double cut[2]={cfg.stop,cfg.stop};
    if(cfg.cutoffRange)for(double& x:cut)x+=cfg.cutoffRange*r.sym();
    double t=0,finish=cfg.stop+cfg.cutoffRange+cfg.delay+cfg.jitter+cfg.width+.001;
    // All times in isolated nominal periods. One flight and at most one
    // active response in each direction. Parameter limits checked below.
    while(t<finish-EPS){
        double next=finish;
        double rate[2];
        for(int i=0;i<2;i++){
            auto &a=c[i];rate[i]=a.speed*a.factor(cfg.rule,cfg.denom);
            next=min({next,a.in,a.release});
            if(a.x<1-EPS)next=min(next,t+(1-a.x)/rate[i]);
        }
        assert(next>t);
        for(int i=0;i<2;i++){
            auto &a=c[i];
            if(a.x<1-EPS){
                a.x=min(1.,a.x+rate[i]*(next-t));
                if(a.x>=1-EPS && a.slow() && a.release>next+EPS && cfg.rule==1)a.waits++;
            }
        }
        t=next;
        for(auto& a:c){
            if(a.release<=t+EPS)a.release=INF;
            if(a.in<=t+EPS){
                assert(!a.slow());a.in=INF;a.release=t+cfg.width;a.landed++;
            }
        }
        for(int i=0;i<2;i++){
            auto& a=c[i];
            if(a.x<1-EPS || (a.slow() && cfg.rule==1))continue;
            // Default half-unit top-up. With denom=q, top up one whole only when below one.
            if(cfg.denom){
                double f=a.stock(cfg.denom)-1./cfg.denom;
                assert(abs(f+(f<1)-(2.-(.5+(a.paid+1)%cfg.denom)/cfg.denom))<EPS);
            }
            a.x=0;a.paid++;
            if(t<cut[i]){
                auto &b=c[1-i];assert(b.in==INF);
                b.in=t+cfg.delay+cfg.jitter*r.sym();a.launched++;
            }
        }
    }
    for(int i=0;i<2;i++){
        auto &a=c[i];
        assert(!a.slow() && a.in==INF && a.landed==c[1-i].launched);
        assert(a.x>=0 && a.x<1 && a.paid<=128 && a.launched<=128);
        // Units of one half. Working supply 3, engagement 2, top-up store 128,
        // outbound stock 256. Inert receipts and record counted separately.
    }
    int total=0;
    if(!cfg.denom)for(auto &a:c)total+=5+(128-a.paid)+a.paid+2*(128-a.launched)+2*a.landed;
    if(!cfg.denom)assert(total==2*(5+128+256));
    if(cfg.denom)for(auto &a:c){
        double q=cfg.denom;
        double source=64-floor(a.paid/q);
        assert(source>=0 && abs(source+a.stock(cfg.denom)+a.paid/q-(64+2-.5/q))<EPS);
    }
    if(cfg.passive)for(auto& a:c)a.x=r.u();
    return {{c[0].x,c[1].x},{c[0].speed,c[1].speed},c[0].waits+c[1].waits,c[0].launched+c[1].launched,{c[0].paid,c[1].paid}};
}
