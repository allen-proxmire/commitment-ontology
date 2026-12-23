// No per-portion release times, no timestamp logs, no shared tick.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
using Stream=vector<double>;
using Results=array<array<int,2>,4>;
struct Experiment{
    mt19937_64 r;
    int h;
    double u(){return (r()>>11)*0x1p-53;}
    int thin(int n,double dt){
        assert(dt>=0);
        double p=exp(-dt/h);
        int b=0;
        for(int i=0;i<n;i++)b+=u()<p;
        return b;
    }
    Results trial(){
        // Arrival events are generated externally. The pool keeps only its count.
        Stream v[4];
        for(int e=0;e<6;e++){
            int a=e<4?e:(e-4)*2,b=e<4?-1:a+1;
            if(r()%2)swap(a,b);
            double t=-96+u();
            while(t<16){
                if(t>=0 && e>=4)break;
                if(a>=0)v[a].push_back(t);
                swap(a,b);t+=1+u();
            }
        }
        int count[3]{},idx[3]{};
        double prev[3]={-96,-96,-96};
        for(int j=0;j<3;j++)sort(v[j].begin(),v[j].end());
        auto read=[&](int j,double t){
            auto &b=count[j];auto &x=prev[j];auto &i=idx[j];
            while(i<int(v[j].size()) && v[j][i]<=t){
                b=min(h,thin(b,v[j][i]-x)+1);x=v[j][i++];
            }
            b=thin(b,t-x);x=t;return b;
        };
        int base[3];
        for(int j=0;j<3;j++)base[j]=read(j,0);
        // In separate replays the receiver issues an identical two-hop query.
        double launch=3*u(),reply=launch+2+u()+u(),arrive=reply+2+u()+u();
        int home=read(0,launch),now=read(0,arrive);
        Results out;
        for(int j=1;j<=2;j++){
            int remote=read(j,reply);
            out[0][j-1]=base[0]*17+base[j];
            out[1][j-1]=home*17+remote;
            out[2][j-1]=now*17+remote;
            out[3][j-1]=now*17+base[j];
        }
        return out;
    }
};
void run(int h,int seed){
    Experiment ex{mt19937_64(seed),h};
    constexpr int N=100000;
    int train[4][289]{};
    for(int i=0;i<N;i++){
        auto a=ex.trial();
        for(int j=0;j<4;j++){train[j][a[j][0]]++;train[j][a[j][1]]--;}
    }
    double sum[4]{},sq[4]{};
    for(int i=0;i<N;i++){
        auto a=ex.trial();
        for(int j=0;j<4;j++){
            auto vote=[&](int k){int x=train[j][k];return (x>0)-(x<0);};
            double score=.5+.25*(vote(a[j][0])-vote(a[j][1]));
            sum[j]+=score;sq[j]+=score*score;
        }
    }
    printf("%d %d %d",h,seed,N);
    for(int j=0;j<4;j++){
        double m=sum[j]/N;printf(" %.6f %.6f",m,sqrt((sq[j]/N-m*m)/(N-1)));
    }
    puts("");
}
int main(){
    puts("H seed N break_pair se launch_reply se arrival_reply se arrival_break se");
    for(int h:{1,2,4,8,16})run(h,61283);
    run(16,9039261);
}
