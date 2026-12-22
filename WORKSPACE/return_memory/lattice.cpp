// Priority and matching routines from ../whole_supply/simulate.cpp
// Independent forward check. Track only places missing a spendable unit.
// Exact lattice geometry through T rounds. No outer boundary or source.
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int T=128, S=2*T+9, runs=1024;
constexpr int shift[6]={1,-1,S,-S,S*S,-S*S};
uint64_t priority_at(int site,int dir,uint64_t salt){
    int lower=site+(dir%2?shift[dir]:0);
    uint64_t id=uint64_t(int64_t(lower)*3+dir/2);
    // SplitMix64 finalizer as a deterministic simulation mixer.
    uint64_t x=id+salt;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
int vote(int site,int d,uint64_t salt){
    int best=0;
    auto lo=priority_at(site,0,salt);
    for(int i=1;i<2*d;i++){
        auto q=priority_at(site,i,salt);
        if(q<lo){lo=q;best=i;}
    }
    return best;
}
static_assert(S>2*T+4);
constexpr int samples=2048;
struct Clock{
    long double x=0;
    bool half=false;
    int count=0,mid=0;
    int spend(int h,long double v){
        long double u=v;
        while(true){
            if(h==1){x=min(1.L,x+u/3);break;}
            long double need=(1-x)*3/h;
            if(u+1e-15L<need){x+=u*h/3;break;}
            u=max(0.L,u-need);x=0;h--;count++;
        }
        half=h==2;mid+=half;
        return h;
    }
};
struct World{
    vector<int> low;
    Clock b;
    int consumed=0;
    bool empty(int x){return find(low.begin(),low.end(),x)!=low.end();}
    void step(uint64_t salt,int a,long double speed){
        if(a && !empty(a)){low.push_back(a);consumed++;}
        bool old=empty(0);
        assert(!(old && b.half));
        int end=b.spend(old?1:(b.half?2:3),speed);
        if(end==1 && !old)low.push_back(0);
        assert(2*int(low.size())+b.half==2*consumed+b.count);
        for(int &x:low){
            int i=vote(x,3,salt);
            int y=x+shift[i];
            if(y==0 && b.half)continue; // no fraction of a shipment
            if(vote(y,3,salt)==(i^1))x=y;
        }
    }
};
int main(){
    constexpr int D=5;
    long double v[D]={.25L,.5L,1.L,2.L,3.L};
    double sum[2][D]={},sq[2][D]={},single[2][D]={},s2[2][D]={},co[2][D]={},med[2][D]={};
    mt19937_64 rng(123457);
    for(int s=0;s<samples;s++){
        World w[2][D];
        for(int t=1;t<=T;t++){
            auto salt=rng();
            for(int d=0;d<D;d++){
                w[0][d].step(salt,0,v[d]);
                w[1][d].step(salt,1,v[d]);
            }
            if(t!=T/2 && t!=T)continue;
            int i=t==T;
            for(int d=0;d<D;d++){
                auto x=w[0][d].b, y=w[1][d].b;
                sum[i][d]+=y.count;sq[i][d]+=y.count*y.count;
                single[i][d]+=x.count;s2[i][d]+=x.count*x.count;
                co[i][d]+=x.count*y.count;med[i][d]+=y.mid;
            }
        }
    }
    cout<<fixed<<setprecision(7);
    for(int i=0;i<2;i++)for(int d=0;d<D;d++){
        int t=i?T:T/2;
        double A=single[i][d],B=sum[i][d],q=B/A;
        double se=sqrt((sq[i][d]-2*q*co[i][d]+q*q*s2[i][d])*samples/(samples-1))/A;
        cout<<"rounds "<<t<<" speed "<<v[d]<<" isolated "<<A/samples/t<<" paired "<<B/samples/t
            <<" slowdown "<<1-q<<" paired SE "<<se<<" fraction at intermediate stock "<<med[i][d]/samples/t<<'\n';
        if(d==4)assert(med[i][d]==0);
    }
    return 0;
}
