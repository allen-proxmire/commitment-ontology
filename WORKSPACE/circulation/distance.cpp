#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
constexpr int T=512,S=2*T+23,M=512, K=4;
constexpr int shift[6]={1,-1,S,-S,S*S,-S*S};
uint64_t priority_at(int a,int dir,uint64_t salt){
    int low=a+(dir%2?shift[dir]:0);
    uint64_t x=uint64_t(int64_t(low)*3+dir/2)+salt;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
int vote(int a,uint64_t salt,int absent){
    int b=-1;uint64_t lo=UINT64_MAX;
    for(int i=0;i<6;i++){
        if(a+shift[i]==absent)continue;
        auto p=priority_at(a,i,salt);
        if(p<lo){b=i;lo=p;}
    }
    assert(b>=0);return b;
}
struct World{
    vector<int> holes;
    int h=3,paid=0,src=0;
    long double x=0,exposure=0,wait=0;
    bool hole(int a){return find(holes.begin(),holes.end(),a)!=holes.end();}
    void step(uint64_t salt,int a,long double v,bool reroute){
        if(a && !hole(a)){holes.push_back(a);src++;}
        bool empty=hole(0);assert(!empty || h!=2);
        if(h!=2)h=empty?1:3;
        long double u=v;
        while(true){
            long double avail=u*h/3;
            if(h==1 || avail<1-x-1e-15L){
                exposure+=avail/v;
                wait+=max(0.L,x+avail-1)/v;
                x=min(1.L,x+avail);break;
            }
            exposure+=(1-x)/v;
            u=max(0.L,u-3*(1-x)/h);x=0;paid++;h--;
        }
        if(h==1 && !empty)holes.push_back(0);
        assert(2*int(holes.size())+(h==2)==2*src+paid);
        assert(fabsl(v*(exposure-wait)-paid-x)<1e-9L);
        int absent=h==2 && reroute?0:INT32_MAX;
        for(int &p:holes){
            int i=vote(p,salt,absent),q=p+shift[i];
            if(q==0 && h==2)continue;
            if(vote(q,salt,absent)==(i^1))p=q;
        }
    }
};
struct Stats{
    double X=0,Y=0,xx=0,xy=0,yy=0,ex=0,w=0,rem=0;
    void add(World &a,World &b,double v){
        double x=a.paid,y=b.paid;
        X+=x;Y+=y;xx+=x*x;xy+=x*y;yy+=y*y;
        ex+=v*(a.exposure-b.exposure);
        w+=v*(b.wait-a.wait);rem+=b.x-a.x;
    }
    void print(int mode,double v,int t,int r){
        assert(abs(X-Y-ex-w-rem)<1e-6);
        double q=Y/X;
        double se=sqrt(max(0.,yy-2*q*xy+q*q*xx)*M/(M-1))/X;
        printf("%d %.2f %d %d %.7f %.7f %.7f %.7f %.7f\n",mode,v,t,r,1-q,se,ex/X,w/X,rem/X);
    }
};
int main(){
    puts("reroute speed rounds distance slowdown paired_SE supply_part blocked_part remainder_part");
    int rs[K+1]={0,1,2,4,8};
    for(int mode:{0,1})for(double v:{.25,1.,3.}){
        if(mode && v!=.25)continue;
        mt19937_64 rng(51033);
        Stats stats[2][K+1];
        for(int n=0;n<M;n++){
            World world[K+1];
            for(int t=1;t<=T;t++){
                auto salt=rng();
                for(int d=0;d<=K;d++)world[d].step(salt,rs[d],v,mode);
                if(t==128 || t==T)for(int d=1;d<=K;d++)stats[t==T][d].add(world[0],world[d],v);
            }
        }
        for(int i=0;i<2;i++)for(int d=1;d<=K;d++)stats[i][d].print(mode,v,i?T:128,rs[d]);
        fflush(stdout);
    }
}
