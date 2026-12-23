#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
struct Reading{int h,first,old,correct,local,pos,route,odd,direct,back,time,side;};
struct Table{
    int n=0,old=0,correct=0,first=0,multi=0;
    // Counts by training or test group, observed symbol and truth.
    int tr[2][4096][2]={},who[2][4096][2]={};
    void add(Reading a,int group){
        if(group){n++;old+=a.old==a.h;correct+=a.correct==a.h;
            first+=(a.odd==a.direct)==a.first;multi+=a.back>1;}
        tr[group][a.local][a.h]++;who[group][a.local][a.first]++;
    }
    double score(int t[][4096][2]){
        double good=0;
        for(int k=0;k<4096;k++){
            int d=t[0][k][1]-t[0][k][0];
            good+=d?t[1][k][d>0]:(t[1][k][0]+t[1][k][1])*.5;
        }
        return good/n;
    }
    void show(){
        printf(" %d %.5f %.5f %.5f %.5f %.5f %.5f",n,double(multi)/n,
            double(old)/n,double(correct)/n,double(first)/n,score(tr),score(who));
    }
};
constexpr int N=128;
struct Trial{
    #ifdef SAMPLE_B
    virtual void see(int,int,int,int,int,int,int){}
    #endif
    int draws=0,pay=0,decisions=0,races=0,turns=0,lastTurns=0,left=0;
    vector<Reading> logs;
    vector<int> wins;
    void run(int a,int c,int b,int order,int pos,int pointer,int high,int da,int dc,int delay,bool prudent,int jitter=0,unsigned seed=0){
        mt19937 noise(seed);
        int x[]={a,c},d[]={da,dc},due[]={0,0},pool=5+2*high,y=3,bank=N;
        // One additional conserved unit on an optional two-position circuit.
        int wheel[]={4,0};
        int start=pool+y+da+dc+4*bank+4,held=0,record=0,flight=-1,eta=-1,prior=-1;
        for(int t=0;;t++){
            assert(t<50000);
            #ifdef SAMPLE_B
            if(t>0)see(t,b,pos,y,held,prior,wins.empty()?-1:wins[0]);
            #endif
            if(flight>=0 && t==eta){
                int j=flight;flight=-1;
                if(j<2){
                    y+=4;
                    int back=due[0]+due[1]+(y-3)/4;
                    assert(back==draws-pay);
                    int odd=d[0]%4!=d[1]%4,rich=pool%4==3;
                    int corr=rich^odd^(back%2)^(held/2%2);
                    assert(corr==(high^(da!=dc)));
                    int direct=pos==0 && b+y>=108;
                    // Only B's own pre-payment state, circuit position and gap class.
                    int local=((min(b,108)*3+pos)*2+(y>7))*6+(prior<0?0:min(5,t-prior-32));
                    assert(local>=0 && local<4096);
                    logs.push_back({high,wins[0],odd==rich,corr,local,pos,j,odd,direct,back,t,wheel[1]/4});
                    prior=t;
                }else if(j==2)pool+=4;
                else d[j-3]+=4;
            }
            if(t>0){
                if(y<4)pos=(pos+1)%3;
                if(b<108)b+=y;
                if(b>=108 && y>=4){b-=108;y-=4;record+=2;held+=2;pay++;swap(wheel[0],wheel[1]);}
                if(pos==0){pool+=held;held=0;}
            }
            for(int i:{order,1-order}){
                if(x[i]<114)x[i]+=pool;
                if(x[i]>=114 && pool>=4){
                    x[i]-=114;pool-=4;d[i]+=2;record+=2;draws++;due[i]++;
                    if(wins.size()>=2)turns+=wins.back()!=i;
                    wins.push_back(i);
                }
            }
            if(flight<0){
                int expect=pool+held+2*(due[0]+due[1]+(y-3)/4);
                bool ok[]={due[0] && d[0]>=4,due[1] && d[1]>=4,
                    bank && (prudent?expect:pool)<4,bank && due[0] && d[0]<4,bank && due[1] && d[1]<4};
                int cnt=count(ok,ok+5,true);
                if(cnt){
                    decisions++;races+=cnt>1;
                    int j=pointer;
                    while(!ok[j])j=(j+1)%5;
                    pointer=(j+1)%5;flight=j;eta=t+(j<2?33+j:delay+(jitter && int(noise()%100)<jitter));
                    if(j<2){due[j]--;d[j]-=4;}else bank--;
                }
            }
            assert(wheel[1]==4*(pay%2));
            assert(wheel[0]+wheel[1]+pool+d[0]+d[1]+y+held+4*(bank+(flight>=0))+record==start);
            assert(record==2*(draws+pay) && bank>=0 && y>=3 && min(d[0],d[1])>=0);
            if(!bank && flight<0 && pool<4 && y<4 && !held)break;
        }
        assert(logs.size()==size_t(pay) && pay>=96);
        left=draws-pay;
        for(int i=draws-8;i<draws;i++)lastTurns+=wins[i]!=wins[i-1];
    }
};
#ifndef TRIAL_ONLY
int main(){
    puts("policy mixed delay test_runs min_B max_B mean_unfilled contested turn_after_second turn_last8 | arrivals_33_96: n multiple old_start corrected_start old_first local_start local_first | last8: same");
    for(bool prudent:{false,true})for(bool mixed:{false,true})for(int delay:{1,8,32,64}){
        Table mid{},tail{};
        int n=0,lo=999,hi=0,left=0,r=0,dec=0,last=0,turn=0,pairs=0;
        mt19937 rng(7413);
        for(int group:{0,1})for(int sample=0;sample<128;sample++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,order=rng()%2,ptr=rng()%5;
            for(int flip=0;flip<(mixed?4:1);flip++)for(int high:{0,1})for(int rev:{0,1}){
                Trial t;
                t.run(rev?c:a,rev?a:c,b,order^rev,p,ptr,high,flip&1?1:3,flip&2?1:3,delay,prudent);
                for(int i=32;i<96;i++)mid.add(t.logs[i],group);
                for(int i=t.pay-8;i<t.pay;i++)tail.add(t.logs[i],group);
                if(!group)continue;
                n++;lo=min(lo,t.pay);hi=max(hi,t.pay);left+=t.left;r+=t.races;dec+=t.decisions;
                turn+=t.turns;pairs+=t.draws-2;last+=t.lastTurns;
            }
        }
        printf("%s %d %d %d %d %d %.4f %.5f %.5f %.5f",prudent?"credit":"early",mixed,delay,n,lo,hi,
            double(left)/n,double(r)/dec,double(turn)/pairs,double(last)/(8*n));mid.show();tail.show();puts("");
    }
}
#endif
