// Withdrawal, then local changes of partners. Only the scorer knows the target.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <random>
using namespace std;
constexpr int M=8,T=64,N=20000;
struct Leg {int x,y,remaining;};
struct Net {
    Leg e[M]; int m=0,res[M]{},spent=0,banked=0;
    mt19937 rng;
    int delay;
    int travel(){return 1+int(rng()%100<unsigned(delay));}
    void add(int a,int b){if(rng()%2)swap(a,b);e[m++]={a,b,1};}
    Net(int d,int r,int jitter,int seed,bool cut,int fork=0):rng(seed),delay(jitter){
        fill(res,res+M,r);
        for(int j=0;j<d;j++)if(!cut || j!=d/2)add(j,j+1);
        if(fork){
            add(d-1,d+1);
            e[m++]={fork,0,1};
        }else add(0,d);
        // Withdraw last feed into an idle store at its destination.
        --m;banked++;e[m]={-1,-1,0};
    }
    void advance(){
        int arrivals[M][M],count[M]{};
        for(int i=0;i<m;i++)if(!--e[i].remaining){
            int h=e[i].y;
            arrivals[h][count[h]++]=i;
            swap(e[i].x,e[i].y);
            e[i].remaining=travel();
        }
        for(int h=0;h<M;h++)if(count[h]>=2 && res[h]){
            int i=rng()%count[h],j=(i+1+rng()%(count[h]-1))%count[h];
            Leg& a=e[arrivals[h][i]]; Leg& b=e[arrivals[h][j]];
            assert(a.x==h && b.x==h && a.y!=b.y);
            // h-X and h-Y become h-X and X-Y. Simultaneous three-site rule.
            b.x=a.y;res[h]--;spent++;
        }
    }
    bool check(int d,int r,bool cut){
        int f[M],total=spent+8*(banked+m);
        for(int j=0;j<M;j++){f[j]=j;total+=res[j];assert(res[j]>=0);}
        assert(total==8*(d+1-int(cut))+M*r);
        bool here=false;
        for(int i=0;i<m;i++){
            auto [x,y,t]=e[i];assert(t>0 && max(x,y)<=d && f[x]!=f[y]);
            int a=f[x],b=f[y];
            for(int& z:f)if(z==a)z=b;
            here|=min(x,y)==0 && max(x,y)==d;
        }
        assert((f[0]!=f[d])==cut);
        return here;
    }
};
void trial(int d,int r,int jitter,bool cut=false){
    int first2=0,first16=0,hit=0,final=0,lost=0,again=0,cost=0;
    for(int seed=0;seed<N;seed++){
        Net g(d,r,jitter,123991+seed,cut);
        assert(!g.check(d,r,cut));
        int first=0,died=0,back=0;bool yes=false;
        for(int t=1;t<=T;t++){
            g.advance();yes=g.check(d,r,cut);
            if(yes && !first){first=t;cost+=g.spent;assert(g.spent>=d-1);}
            if(first && !yes)died=1;
            if(died && yes)back=1;
        }
        first2+=first && first<=2;first16+=first && first<=16;
        hit+=first>0;lost+=died;again+=back;final+=yes;
    }
    if(!r || cut)assert(!hit);
    printf("%d %d %d %d %d %d %d %d %d %d %d %d\n",d,r,jitter,cut,N,first2,first16,hit,final,lost,again,cost);
}
#ifndef FORK_TEST
int main(){
    puts("distance portions delay_pct cut runs by2 by16 by64 present64 lost_after_hit back_again total_switches_to_hit");
    for(int d:{2,3,4,6})for(int r:{0,1,64})for(int jitter:{0,10})trial(d,r,jitter);
    trial(4,64,10,true);
    for(int j:{1,5,25,50,100})trial(4,64,j);
}
#endif
