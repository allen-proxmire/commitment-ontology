#include "travel.hpp"
#include <vector>
struct Plan{int mode,mask;double coin=-1;};
Path trial(const Path& initial, Plan p, double end=-1){
    Path z=initial;z.mode=p.mode;z.early=p.mask;z.chance=p.coin;z.sampleTime=end;
    z.simulate();assert(!z.broke);return z;
}
struct Score{
    int total=0,count=0,opportunities=0;
    void add(const Path& z){total+=z.hits;count+=z.acts;opportunities+=z.phaseCount;}
};
struct Diff{
    double v=0,q=0;
    void add(double d){v+=d;q+=d*d;}
    void print(int n)const{printf(" %.6f %.6f",v/n,sqrt(max(0.,q/n-v*v/n/n)/(n-1)));}
};
struct Stats{
    Diff hits,coin,common,paid[4],supply,allB;
    double val[10]{};
    void add(Path& z,Path& ref,Path& random,const Path& init,Plan p){
        double vals[]={double(z.hits),double(z.issued),double(z.acts),double(z.won),
            double(z.landed),double(z.forwards),double(z.bills),double(z.limited),
            double(z.takes[1]),double(z.phaseCount)};
        for(int k=0;k<10;k++)val[k]+=vals[k];
        hits.add(z.hits-ref.hits);coin.add(z.hits-random.hits);
        double stop=min(z.limited?z.t:INF,ref.limited?ref.t:INF);
        auto a=stop==INF?z:trial(init,p,stop);
        auto b=stop==INF?ref:trial(init,{0,0},stop);
        assert(!a.limited&&!b.limited);
        common.add(a.hits-b.hits);supply.add(a.takes[0]-b.takes[0]);
        allB.add(a.takes[1]-b.takes[1]);
        int sum=0;
        for(int k=0;k<3;k++){
            int d=a.pays[k]-b.pays[k];sum+=d;paid[k].add(d);
        }
        paid[3].add(sum);
    }
    void print(int n){
        for(double v:val)printf(" %.6f",v/n);
        for(Diff d:{hits,coin,common,supply,allB,paid[0],paid[1],paid[2],paid[3]})d.print(n);
        puts("");
    }
};
int main(){
    for(int style:{0,2})for(int policy:{255,0}){
        Score results[3][256]{};
        for(int seed=78193000;seed<78195000;seed++){
            Path a(seed,.5,policy);layout(a,seed,style);
            // Reuse the identical state just before activation in the screen.
            a.sampleTime=a.arm;a.simulate();
            for(int k=1;k<=2;k++)for(int mask=0;mask<256;mask++)
                results[k][mask].add(trial(a,{k,mask}));
        }
        int best[3]{};
        for(int k=1;k<=2;k++)for(int mask=1;mask<256;mask++)
            if(results[k][mask].total>results[k][best[k]].total)best[k]=mask;
        auto& top=results[1][best[1]];
        double rate=double(top.count)/top.opportunities;
        printf("layout %d policy %d trainB %d trainA %d random_p %.7f\n",style,policy,best[1],best[2],rate);
        puts("seed test mask hits issued moves early_hits early_landed to_A bills stopped all_B refill delta SE vs_random SE common_hits SE A_takes SE B_takes SE A_renew SE B_renew SE C_renew SE sum_renew SE");
        Plan plans[]={{0,0},{1,best[1]},{1,0,rate},{1,255},{2,best[2]},{2,255}};
        for(int seed:{80401000,82914000}){
            int n=12000;Stats report[6];
            for(int j=0;j<n;j++){
                Path a(seed+j,.5,policy);layout(a,seed+j,style);
                Path ref=trial(a,plans[0]),random=trial(a,plans[2]);
                for(int k=0;k<6;k++){
                    Path z=k==0?ref:k==2?random:trial(a,plans[k]);
                    report[k].add(z,ref,random,a,plans[k]);
                }
            }
            for(int k=0;k<6;k++){
                printf("%d %d %d",seed,k,plans[k].mask);report[k].print(n);
            }
        }
    }
    return 0;
}
