#include "feedback.hpp"
// Each history has one training path, then two matched continuations.
// Decisions below access only training records, except the explicitly privileged benchmark.
struct Score{
    double hits=0,rate=0,held=0,seconds=0,budget=0;
};
struct Case{
    int choice[6]{};
    Score arm[2];
    double train[2]{},cost=0,start=0;
};
Case experiment(int seed,int units,int touch,double p,int trials,int tests,int debit,double d,double jitter,bool& broken){
    World w(seed,units,touch,p,debit,d,jitter);
    RNG coin(seed+1300107);
    int phase=coin.u()<.5;
    int mark[6][2]{};
    Case sample;
    for(int n=0;n<2*trials;n++){
        int arm=(n+phase)%2;
        Outcome y=w.attempt(arm);
        assert(!w.limited);if(w.broken){broken=true;return sample;}
        sample.train[arm]+=double(y.used)/trials;
        mark[0][arm]+=y.steps;              // return on side path
        mark[1][arm]+=y.first;              // first incoming on either path
        mark[2][arm]+=int(y.steps>=8);      // just one cycle or longer
        mark[3][arm]+=y.used;               // privileged success signal
        mark[4][arm]+=int(y.steps/8);       // whole turns only
    }
    int tie=coin.u()<.5;
    for(int j=0;j<6;j++)
        sample.choice[j]=mark[j][1]==mark[j][0]?tie:mark[j][1]>mark[j][0];
    sample.cost=w.a[2].n+w.charges;sample.start=w.t;
    for(int arm=0;arm<2;arm++){
        World z=w;
        auto& s=sample.arm[arm];
        for(int n=0;n<tests;n++){
            auto y=z.attempt(arm);
            assert(!z.limited);if(z.broken){broken=true;return sample;}
            s.hits+=y.used;s.held+=y.residence;s.seconds+=y.elapsed;
        }
        s.rate=s.hits/(z.t-w.t);
        s.hits/=tests;s.held/=tests;s.seconds/=tests;
        s.budget=(z.a[2].n+z.charges-sample.cost)/tests;
    }
    return sample;
}
struct Totals{
    int n=0;
    double late=0,use=0,rate=0,hold=0,round=0,debits=0,train[2]{},pre=0,delta=0,squares=0;
    void add(const Case& c,int action){
        auto s=c.arm[action];
        n++;late+=action;use+=s.hits;rate+=s.rate;hold+=s.held;round+=s.seconds;debits+=s.budget;
        for(int j=0;j<2;j++)train[j]+=c.train[j];
        pre+=c.cost;
        double diff=s.hits-(c.arm[0].hits+c.arm[1].hits)*.5;
        delta+=diff;squares+=diff*diff;
    }
    void print(int seed,int units,int touch,double p,double d,double jitter,int debit,int trainN,int testN,const char* name){
        double diff=delta/n;
        printf("%d %d %d %d %.3f %.2f %.2f %d %d %d %s %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",
          seed,n,units,touch,p,d,jitter,debit,trainN,testN,name,late/n,use/n,diff,sqrt(max(0.,squares/n-diff*diff)/(n-1)),
          rate/n,hold/n,round/n,debits/n,train[0]/n,train[1]/n,pre/n);
    }
};
void batch(int seed,int N,int units,int touch,vector<double> positions,double d=.8,int trainN=8,int testN=12,int cost=2,double jitter=.2){
    const char* names[]={"return","first","threshold","privileged","turns","random","early","late","shuffle"};
    Totals pooled[9];
    vector<Case> results;
    RNG shuffle(seed+832042);
    vector<int> index;
    for(int j=0;j<int(positions.size());j++){
        Totals single[8];
        for(int i=0;i<N;i++){
            bool broken=false;
            auto y=experiment(seed+j*N+i,units,touch,positions[j],trainN,testN,cost,d,jitter,broken);
            assert(!broken);
            index.push_back(int(results.size()));
            results.push_back(y);
            for(int k=0;k<8;k++){
                int action=k<6?y.choice[k]:k-6;
                single[k].add(y,action);pooled[k].add(y,action);
            }
        }
        for(int k=0;k<8;k++)single[k].print(seed,units,touch,positions[j],d,jitter,cost,trainN,testN,names[k]);
    }
    // Random cyclic permutation following a shuffle, with no self-pair.
    for(int i=int(index.size())-1;i>0;i--)swap(index[i],index[shuffle.g()%(i+1)]);
    for(size_t j=0;j<index.size();j++)
        pooled[8].add(results[index[j]],results[index[(j+1)%index.size()]].choice[0]);
    for(int k=0;k<9;k++)pooled[k].print(seed,units,touch,-1,d,jitter,cost,trainN,testN,names[k]);
}
int main(){
    puts("seed N units physical position d jitter cost train_each test rule choose_late use diff_vs_fair paired_SE per_time hold roundtrip test_C_debits train_early train_late training_C_debits");
    for(int s:{219063,349013}){
        batch(s,1600,3,0,{.125,.5});
        batch(s,1600,4,0,{.125,.5});
        batch(s,1600,4,2,{.125,.5,.875});
        batch(s,1600,4,1,{.125,.5,.875});
        batch(s+10000,1600,4,1,{.375,.625},.6);
    }
    for(int n:{1,4,8,16})batch(532002,600,4,1,{.125,.25,.375,.5,.625,.75,.875},.8,n);
    batch(640150,600,4,1,{.125,.25,.375,.5,.625,.75,.875},.8,8,12,2,.4);
}
