#include "cycle.hpp"
double due(const End& a,int j,int q){
    double f=2.-(.5+a.loops[j]%q)/q;
    return (1-a.x[j])*.6*(1+f)/(a.speed[j]*f);
}
void evaluate(int seed,int n,int q,double cutoff,double trip,int rule){
    Random r(seed),t(seed+28807);
    Config c;c.delay=.15;c.spread=.03;c.rule=rule;c.denom=q;c.cutoffRange=cutoff;
    long long cycles=0,topups=0;
    int all[2][3]{},possible[2][2]{},matched=0;
    for(int s=0;s<n;s++){
        auto a=pairRun(r,c),b=pairRun(r,c);
        for(auto z:{a,b})for(int j:z.loops){cycles+=j;topups+=j/q;}
        bool same=a.loops[0]%q==a.loops[1]%q && a.loops[0]%q==b.loops[1]%q;
        matched+=same;
        // Send each on its next actual renewal. A separate offer remains for .3 time.
        double first=due(a,0,q),old=due(a,1,q)+trip+.03*(t.sym()+t.sym());
        double fresh=due(b,1,q)+trip+.03*(t.sym()+t.sym());
        int win=0,paid=a.loops[0],ok[2]{};
        for(double time=first;time<max(old,fresh)+.3;){
            bool x=time>=old && time<old+.3,y=time>=fresh && time<fresh+.3;
            ok[0]|=x;ok[1]|=y;
            if(!win && (x||y))win=x && (!y||old<fresh)?1:2;
            double f=2.-(.5+(++paid)%q)/q;
            time+=.6*(1+f)/(a.speed[0]*f);
        }
        for(int k=0;k<=int(same);k++){
            all[k][win]++;for(int j=0;j<2;j++)possible[k][j]+=ok[j];
        }
    }
    for(int k=0;k<2;k++)printf("%d %d %d %.2f %.2f %d %d %d %d %d %d %d %lld %lld\n",seed,q,rule,cutoff,trip,k,k?matched:n,all[k][1],all[k][2],all[k][0],possible[k][0],possible[k][1],cycles,topups);
}
int main(){
    puts("seed q rule cutoff_radius trip matched_only trials old_first fresh_first neither old_possible fresh_possible full_cohort_renewals full_cohort_topups");
    for(int q:{2,4,8})for(int rule:{1,0})evaluate(98989,100000,q,0,.3,rule);
    for(double trip:{.3,.9})evaluate(871998,100000,2,1,trip,1);
    evaluate(817489,100000,2,0,.3,1);
}
