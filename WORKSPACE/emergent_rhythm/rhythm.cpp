// Continuous event engine and stock checks from the preceding experiment.
#ifdef AVG_RATE
#include "average.hpp"
#elif defined(BASE_RATE)
#include "control.hpp"
#else
#include "../equal_feeds/units.hpp"
#endif
#include <complex>
constexpr double tau=6.283185307179586;
struct Measures{
    int n=0,shortage=0,same=0,alt=0,tight=0,near=0,opposite=0;
    double range=0,ma=0,mb=0;
    complex<double> mean=0;
    void add(const Audit& a,const Audit& b,double l,double h){
        double lo=INF,hi=-INF;
        int j=0,k=0;bool early=true,middle=true;
        complex<double> sum=0;
        for(int i=0;i<a.length[0];i++){
            double t=a.pay[0][i];if(t<l || t>=h)continue;
            while(j<b.length[1] && b.pay[1][j]<t)j++;
            if(!j||j==b.length[1])continue;
            double f=(t-b.pay[1][j-1])/(b.pay[1][j]-b.pay[1][j-1]);
            early&=f<.25||f>.75;middle&=f>=.25&&f<=.75;
            double gap=j+f-i;
            lo=min(lo,gap);hi=max(hi,gap);sum+=polar(1.,tau*f);k++;
        }
        
        ma+=k;
        for(int i=0;i<b.length[1];i++)mb+=b.pay[1][i]>=l&&b.pay[1][i]<h;
        n++;if(k<3){shortage++;return;}same+=early && hi-lo<=.5;alt+=middle && hi-lo<=.5;
        tight+=hi-lo<=.5;range+=hi-lo;
        mean+=sum/double(k);near+=real(sum)>k*.5;opposite+=real(sum)<-k*.5;
    }
    void print()const{
        printf(" %.5f %.5f %.5f %.5f %.5f %.5f %.5f %d %.5f %.5f\n",double(tight)/n,range/(n-shortage),real(mean)/n,
                double(near)/n,double(opposite)/n,ma/n,mb/n,shortage,double(same)/n,double(alt)/n);
    }
};
void trial(int seed,Param c,double mismatch,int kick,int N){
    RNG r(seed);
    Measures m[2][3];
    bool shortRun=c.cost==32;
    double end=shortRun?16:56;
    double start[]={1,shortRun?5.:24.,shortRun?9.:40.};
    double stop[]={shortRun?6.:13.,shortRun?10.:36.,shortRun?14.:52.};
    for(int n=0;n<N;n+=2){
        Audit logs[2];
        for(int j=0;j<2;j++){
            State z=init(r,c);Noise tape(r);
            z.p[0].s=1-mismatch;z.p[1].s=1+mismatch;
            if(kick){
                // Restart independent trip draws at the intervention, keeping flights and stock.
                run(z,c,24,tape,&logs[j]);
                if(kick==1)z.p[0].x=0;
                Noise after(r); run(z,c,end,after,&logs[j]);
            }else run(z,c,end,tape,&logs[j]);
            assert(!z.broken);
        }
        for(int j=0;j<2;j++)for(int s=0;s<2;s++)for(int w=0;w<3;w++)
            m[s][w].add(logs[j],logs[j^s],start[w],stop[w]);
    }
    for(int s=0;s<2;s++)for(int w=0;w<3;w++){
        printf("%d %d %d %d %d %.2f %.2f %.2f %d %d %.0f %.0f",seed,N,c.units,c.rule,c.cost,c.d,c.jit,mismatch,int(kick),s,start[w],stop[w]);
        m[s][w].print();
    }
}
#ifndef PRIOR_CONTACT
int main(){
    puts("seed N units rule cost d jitter half_gap reset swapped from to span_le_half mean_span mean_cos close_fraction alternating_fraction mean_A mean_B short_samples tight_near tight_alternating");
    #if defined(BASE_RATE) || defined(AVG_RATE)
    for(int seed:{152361,706514})for(double d:{.30,.40,.80})for(int cost:{32,4})
        trial(seed,{3,1,cost,d,.2},.03,false,5000);
    #else
    for(int seed:{152361,706514}){
        for(double d:{.30,.40,.80})for(int cost:{32,4}){
            for(int rule:{1,0,4})trial(seed,{rule==4?2:3,rule,cost,d,.2},.03,false,5000);
            if(cost==4)for(int k:{1,2})trial(seed,{3,1,cost,d,.2},.03,k,5000);
        }
    }
    for(double d:{.18,.30,.40,.50,.60,.80,1.}){
        trial(452988,{3,1,4,d,.2},.03,false,3000);
        trial(452988,{3,1,4,d,.4},.03,false,3000);
        trial(452988,{3,1,4,d,.2},.10,false,3000);
    }
    #endif
}
#endif
