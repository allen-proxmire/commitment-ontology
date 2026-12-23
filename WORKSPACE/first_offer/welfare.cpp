#include "travel.hpp"
#include <vector>
struct Plan{int one,two,send;};
struct Row{
    double y[8]{};
    double sum()const{return y[0]+y[1]+y[2];}
    void include(const Row& v){for(int j=0;j<8;++j)y[j]+=v.y[j];}
};
Row run(Path a,Plan p){
    a.skipOne=p.one;a.skipTwo=p.two;a.mode=1;a.early=p.send;
    a.sampleTime=-1;a.simulate();
    return {{double(a.pays[0]),double(a.pays[1]),double(a.pays[2]),double(a.hits),
            double(a.bills),double(a.limited),double(a.issued),double(a.takes[0])}};
}
Path start(int id,int style,int setting){
    Path z(id,.5,255,setting==2?16:32);
    z.arm=4+(z.arm-4)/3;layout(z,id,style);
    z.guard=setting==0;
    z.reserve=setting==1?320:0;
    z.sampleTime=z.arm;z.simulate();return z;
}
struct Metric{double gain=0,sq=0;
    void add(double d){gain+=d;sq+=d*d;}
    void print(int n)const{printf(" %.6f %.6f",gain/n,sqrt(max(0.,sq/n-gain*gain/n/n)/(n-1)));}
};
int main(){
    vector<Plan> plans{{0,0,0}};
    for(int mask=1;mask<256;mask++){
        plans.push_back({mask,0,0});plans.push_back({0,mask,0});plans.push_back({0,0,mask});
    }
    // Mixed strategies, with two cutoffs on the eight bins.
    for(int i=1;i<8;i++)for(int j=i;j<8;j++){
        int low=(1<<i)-1,high=256-(1<<j);
        plans.push_back({low,0,high});plans.push_back({high,0,low});
        plans.push_back({0,low,high});plans.push_back({0,high,low});
    }
    for(int style:{0,2}){
        vector<Row> train(plans.size());
        for(int id=121380000;id<121382000;id++){
            Path a=start(id,style,0);
            for(size_t k=0;k<plans.size();k++)train[k].include(run(a,plans[k]));
        }
        int highest=0,safe=0,near=0,any=0;
        for(size_t k=1;k<plans.size();k++){
            auto& t=train[k];auto& base=train[0];
            if(t.sum()>train[highest].sum())highest=k;
            bool ok=true;
            for(int j=0;j<3;j++)ok&=t.y[j]>=base.y[j];
            if(ok&&t.sum()>train[safe].sum())safe=k;
            if(t.y[3]>=base.y[3]*.95&&t.sum()>train[near].sum())near=k;
            if(ok&&t.y[3]>=base.y[3]&&t.sum()>base.sum())any++;
        }
        printf("layout %d plans %zu all_four %d\n",style,plans.size(),any);
        puts("setting seed rule pass1 pass2 early A B C hits bills stop issued Aintake delta_total SE dA SE dB SE dC SE dhits SE");
        for(int setting:{0,1,2})for(int seed:{123070000,125670000}){
            int n=10000;
            Plan selected[]={{0,0,0},plans[highest],plans[safe],plans[near],{0,0,192},{0,255,0}};
            Row totals[6];Metric metric[6][5];
            for(int id=seed;id<seed+n;id++){
                Path a=start(id,style,setting);
                Row base=run(a,selected[0]);
                for(int k=0;k<6;k++){
                    Row r=k?run(a,selected[k]):base;
                    totals[k].include(r);metric[k][0].add(r.sum()-base.sum());
                    for(int j=0;j<4;j++)metric[k][1+j].add(r.y[j]-base.y[j]);
                }
            }
            for(int k=0;k<6;k++){
                Plan p=selected[k];
                printf("%d %d %d %d %d %d",setting,seed,k,p.one,p.two,p.send);
                for(double d:totals[k].y)printf(" %.6f",d/n);
                for(auto v:metric[k])v.print(n);
                puts("");
            }
        }
    }
    return 0;
}
