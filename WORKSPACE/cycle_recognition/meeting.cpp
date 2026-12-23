#include "cycle.hpp"
// Whole offers wait in a dock for a fixed lifespan. At each renewal use
// the earliest live offer. No party can inspect another's phase or identity.
struct S{
    double silence,delay,life;
};
struct Stats{
    int swappedOld=0,swappedNew=0,old=0,fresh=0,none=0,hitA=0,hitB=0,both=0,changed=0;
    long long sent=0,used=0,banked=0;
};
int decision(double first,double period,double a,double b,double life){
    for(double next=first;next<=max(a,b)+life;next+=period){
        bool x=a<=next && next<a+life;
        bool y=b<=next && next<b+life;
        if(x||y)return x && (!y || a<b)?1:2;
    }
    return 0;
}
void run(int seed,Config c,int n,vector<S> tests){
    vector<Stats> m(tests.size());
    Random r(seed),travel(seed+384157);
    for(int i=0;i<n;i++){
        auto a=pairRun(r,c),b=pairRun(r,c);
        double e0=.03*(travel.sym()+travel.sym()),e1=.03*(travel.sym()+travel.sym());
        for(size_t j=0;j<m.size();j++){
            auto &z=m[j];auto p=tests[j];
            auto next=[&](const End& v,int k){return (1-wrap(v.x[k]+p.silence*v.speed[k]))/v.speed[k];};
            // Relative to opening of the indirect paths, no global phase test.
            double home=next(a,0),period=1/a.speed[0];
            double old=next(a,1)+p.delay+e0,fresh=next(b,1)+p.delay+e1;
            bool x=decision(home,period,old,old,p.life)!=0;
            bool y=decision(home,period,fresh,fresh,p.life)!=0;
            z.hitA+=x;z.hitB+=y;z.both+=x&&y;
            int win=decision(home,period,old,fresh,p.life);
            assert((win>0)==(x||y));
            z.old+=win==1;z.fresh+=win==2;z.none+=!win;
            // Two stock units leave the sources. Each unused offer is banked on expiry.
            // A used offer substitutes for the unit otherwise drawn from working stock.
            z.sent+=2;z.used+=win>0;z.banked+=2-(win>0);
            // Exchange the cycle positions only. Keep each speed and path fixed.
            double u=(1-wrap(b.x[1]+p.silence*a.speed[1]))/a.speed[1]+p.delay+e0;
            double v=(1-wrap(a.x[1]+p.silence*b.speed[1]))/b.speed[1]+p.delay+e1;
            int alt=decision(home,period,u,v,p.life);
            z.changed+=alt!=win;z.swappedOld+=alt==1;z.swappedNew+=alt==2;
        }
    }
    for(size_t j=0;j<m.size();j++){
        auto z=m[j];auto p=tests[j];assert(z.old+z.fresh+z.none==n && z.sent==z.used+z.banked);
        printf("%d %d %d %d %.2f %.2f %.2f %.2f %d %d %d %d %d %d %d %d %d\n",seed,n,c.rule,c.passive,c.width,p.silence,p.delay,p.life,z.old,z.fresh,z.none,z.hitA,z.hitB,z.both,z.changed,z.swappedOld,z.swappedNew);
    }
}
int main(){
    Config a;a.delay=.15;a.spread=.03;
    vector<S> settings={{0,.30,.30},{0,.30,2},{4,.30,.30},{16,.30,.30},{32,.30,.30}};
    for(double lag:{.15,.45,.60,.75,.90})settings.push_back({0,lag,.30});
    for(double life:{.1,.2,.4,.5,.7})settings.push_back({0,.3,life});
    puts("seed N rule reset duration silence route lifetime old_first fresh_first neither old_possible fresh_possible both changed_by_swapping_phase swapped_old_first swapped_fresh_first");
    run(521314,a,150000,settings);
    run(1724314,a,150000,{{0,.3,.3},{0,.6,.3},{0,.9,.3}});
    a.passive=true;run(521314,a,100000,{{0,.3,.3}});
    a.passive=false;a.rule=0;run(521314,a,100000,{{0,.3,.3}});
}
