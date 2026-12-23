#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
constexpr int T=1024,S=2*T+23,M=256, K=2;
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
    long double x=0,start=0,exposure=0,wait=0;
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
        assert(fabsl(v*(exposure-wait)-paid-x+start)<1e-9L);
        int absent=h==2 && reroute?0:INT32_MAX;
        for(int &p:holes){
            int i=vote(p,salt,absent),q=p+shift[i];
            if(q==0 && h==2)continue;
            if(vote(q,salt,absent)==(i^1))p=q;
        }
    }
};
struct Stats{
    double P=0,Q=0,X=0,Y=0,xx=0,yy=0,xy=0,supply=0,blocked=0;
    void add(const World &a,const World &b,double v){
        P+=a.paid;Q+=b.paid;
        double x=a.paid+a.x-a.start,y=b.paid+b.x-b.start;
        X+=x;Y+=y;xx+=x*x;yy+=y*y;xy+=x*y;
        supply+=v*(a.exposure-b.exposure);
        blocked+=v*(b.wait-a.wait);
    }
    void show(int r,double v,int t){
        double q=Y/X;
        assert(abs(X-Y-supply-blocked)<1e-6);
        double se=sqrt(max(0.,yy-2*q*xy+q*q*xx)*M/(M-1))/X;
        printf("%d %.5f %d %.7f %.7f %.7f %.7f %.7f\n",r,v,t,1-Q/P,1-q,se,supply/X,blocked/X);
    }
};
int main(){
    int rs[]={0,1,4};
    puts("distance speed rounds paid_loss earned_loss paired_SE supply_part wait_part");
    for(double v:{.03125,.0625,.125,.25,.5,1.,3.}){
        mt19937_64 rng(51033);
        Stats stats[2][K+1];
        for(int s=0;s<M;s++){
            World w[K+1];
            for(auto& a:w)a.x=a.start=(s+.5L)/M;
            for(int t=1;t<=T;t++){
                auto salt=rng();
                for(int i=0;i<=K;i++)w[i].step(salt,rs[i],v,false);
                if(t==T/2||t==T)for(int i=1;i<=K;i++)stats[t==T][i].add(w[0],w[i],v);
            }
        }
        for(int t=0;t<2;t++)for(int i=1;i<=K;i++)stats[t][i].show(rs[i],v,(t+1)*T/2);
        fflush(stdout);
    }
}
