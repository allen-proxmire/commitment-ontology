#include "cycle.hpp"
struct Readout{
    int direct,phase,wait,early,paid;
};
Readout read(const End& a,const End& b,double lag,double flight,double hold,int bins){
    // Identical free stocks after the last response clears. No new coupling until a pulse lands.
    // Prior renewals in the silent interval still pay from finite stores.
    double x=wrap(a.x[0]+lag*a.speed[0]),y=wrap(b.x[1]+lag*b.speed[1]);
    double launch=(1-y)/b.speed[1],time=launch+flight;
    double z=wrap(x+time*a.speed[0]);
    double next=(1-z)/a.speed[0];
    bool waits=(next<hold/3-EPS);
    // Arrival temporarily locks one unit. Payment occurs no earlier than release.
    double pay=hold+max(0.,next-hold/3);
    assert(!waits || abs(pay-hold)<EPS);
    assert(lag+time+pay<70 && flight>=0);
    return {int(bins*wrap(x-y)),int(bins*z),waits,int(z>=.5),int(floor(x+time*a.speed[0]))};
}
struct Tally{
    int tr[4][64][2]{};
    long long n=0;
    double score[4]{},sq[4]{},events[2]{},delayed[2]{};
    void add(Readout a,Readout b,bool learn){
        int left[]={a.direct,a.phase,a.wait,a.early},right[]={b.direct,b.phase,b.wait,b.early};
        if(!learn){n++;events[0]+=a.wait;events[1]+=b.wait;delayed[0]+=a.early;delayed[1]+=b.early;}
        for(int i=0;i<4;i++){
            if(learn){tr[i][left[i]][0]++;tr[i][right[i]][1]++;}
            else{
                auto vote=[&](int k){int x=tr[i][k][0]-tr[i][k][1];return (x>0)-(x<0);};
                double v=.5+.25*(vote(left[i])-vote(right[i]));
                score[i]+=v;sq[i]+=v*v;
            }
        }
    }
    void print(){
        for(int i=0;i<4;i++){
            double p=score[i]/n;
            printf(" %.6f %.6f",p,sqrt(max(0.,sq[i]/n-p*p)/(n-1)));
        }
        printf(" %.6f %.6f %.6f %.6f\n",events[0]/n,events[1]/n,delayed[0]/n,delayed[1]/n);
    }
};
struct Setting{double lag,route,noise;int bins=24;};
void run(Config c,int seed,int N,vector<Setting> settings,bool randomStop=false){
    Random r(seed),f(seed+113);
    vector<Tally> t(settings.size());
    int any=0;
    double base=c.stop;
    for(int i=0;i<2*N;i++){
        if(randomStop)c.stop=base+f.sym()*2;
        auto a=pairRun(r,c),b=pairRun(r,c);
        double shift=f.sym()+f.sym(); // two independent legs, identical travel in counterfactuals
        if(i>=N)any+=a.wait>0;
        for(size_t j=0;j<t.size();j++){
            auto q=settings[j];double flight=q.route+shift*q.noise;
            auto test=[&](const End& z){return read(a,z,q.lag,flight,c.width,q.bins);};
            t[j].add(test(a),test(b),i<N);
        }
    }
    for(size_t j=0;j<t.size();j++){
        auto q=settings[j];
        printf("%d %d %d %.2f %.2f %.2f %.2f %.2f %d %d %.2f %.2f %.2f %d %.5f",seed,N,c.rule,c.delay,c.width,c.jitter,c.spread,base,randomStop,c.passive,q.lag,q.route,q.noise,q.bins,any/double(N));
        t[j].print();
    }
    fflush(stdout);
}
int main(){
    puts("seed N rule leg width jitter spread cutoff vary reset silence trip noise bins any_wait ideal se arrival se wait se half se old_wait other_wait old_second_half other_second_half");
    Config a;a.delay=.15;a.spread=.03;
    vector<Setting> base={{0,.30,.03}};
    vector<Setting> all=base;
    for(double lag:{1.,4.,8.,16.,32.,60.})all.push_back({lag,.3,.03});
    for(double d:{.15,.45,.60,.75,.90})all.push_back({0,d,.03});
    for(double j:{0.,.06,.12,.15})all.push_back({0,.30,j});
    for(int bins:{2,4,8,48})all.push_back({0,.30,.03,bins});
    run(a,200124,100000,all);
    run(a,1000021,100000,base);
    run(a,40361,50000,base,true);
    for(int rule:{0,2,3,4}){auto c=a;c.rule=rule;run(c,40361,50000,base);}
    auto reset=a;reset.passive=true;run(reset,40361,50000,base);
    for(double spread:{0.,.01,.06,.12}){auto c=a;c.spread=spread;run(c,40361,40000,{base[0],{16,.30,.03}});}
    for(double w:{.1,.2,.4,.5}){auto c=a;c.width=w;run(c,40361,40000,base);}
    for(double d:{.25,.35,.45,.55,.65}){auto c=a;c.delay=d;run(c,40361,40000,{{0,2*d,.03}});}
    for(double pre:{1.,4.,8.,32.}){auto c=a;c.stop=pre;run(c,40361,40000,base);}
}
