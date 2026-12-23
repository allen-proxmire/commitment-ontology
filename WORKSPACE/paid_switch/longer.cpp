// Simultaneous copies of the same cubic matching, one bit per world.
#include <array>
#include <cmath>
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <random>
#include <cstdio>
#include <vector>
using namespace std;
using L=int64_t;
constexpr int T=4096,M=128;
constexpr L S=2*T+23,dir[]={1,-1,S,-S,S*S,-S*S};
constexpr int K=4,W=2*K+1;
constexpr double v[]={1./128,1./64,1./32,1./16};
uint64_t rank_edge(L p,int i,uint64_t salt){
    L low=p+(i%2?dir[i]:0);
    auto x=uint64_t(3*low+i/2)+salt;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
inline L move_site(L p,uint64_t salt){
    uint64_t best=UINT64_MAX;int d=-1;
    for(int i=0;i<6;i++){
        auto x=rank_edge(p,i,salt);
        if(x<best){best=x;d=i;}
    }
    L q=p+dir[d];
    for(int j=0;j<6;j++)if(rank_edge(q,j,salt)<best)return p;
    return q;
}
struct Site{L p; int mask;};
struct Clock{
    int h=3,paid=0,src=0;
    double x=0,wait=0,total=0;
    void step(bool empty,double rate){
        assert(!empty || h!=2);
        if(h!=2)h=empty?1:3;
        double f=h/3.;
        double dx=f*rate;
        if(h==1 || x+dx<1.-1e-13){
            wait+=max(0.,x+dx-1);total+=dx;x=min(1.,x+dx);
        }else{
            double dt=max(0.,1.-x)/f;
            total+=1.-x;
            paid++;h--;
            x=max(0.,rate-dt)*h/3.;total+=x;
        }
    }
};
struct Result{double a,b,blocked;};
using Times=array<array<Result,K+1>,3>;
Times run(int s,int dist){
    mt19937_64 rng(927913+s);
    vector<Site> holes;
    Clock c[W];
    double start=(s+.5)/M,passive=0;
    for(auto &z:c)z.x=start;
    Times out{};
    int idx=0;
    for(int t=1;t<=T;t++){
        auto salt=rng();
        int n=holes.size(),orig=n,src=n;
        for(int i=0;i<n;i++){
            if(!holes[i].p)orig=i;
            if(holes[i].p==dist)src=i;
        }
        int before=orig==n?0:holes[orig].mask;
        int after=before,closed=0,old=src==n?0:holes[src].mask;
        int exposed=(1<<W)-(1<<K);
        for(int i=0;i<W;i++){
            int bit=1<<i;
            if((exposed&bit) && !(old&bit))c[i].src++;
            if(i==W-1){passive+=before&bit?1./3:1.;continue;}
            c[i].step(before&bit,v[i%K]);
            if(c[i].h==1)after|=bit;
            if(c[i].h==2)closed|=bit;
        }
        if(orig<n)holes[orig].mask=after;
        else if(after)holes.push_back({0,after});
        if(src<n)holes[src].mask|=exposed;
        else holes.push_back({dist,exposed});
        int keep=0,extra=0;
        for(auto u:holes){
            L q=move_site(u.p,salt);
            if(!q && (u.mask&closed)){
                // At a closed port the incoming hole stays at its old site.
                extra=u.mask&closed;u.mask^=extra;
            }
            if(u.mask)holes[keep++]={q,u.mask};
        }
        holes.resize(keep);
        if(extra && !after)holes.push_back({move_site(0,salt),extra});
        if(extra && after){
            L q=move_site(0,salt);
            auto it=find_if(holes.begin(),holes.end(),[q](Site u){return u.p==q;});
            assert(it!=holes.end() && !(it->mask&extra));it->mask|=extra;
        }
        if(t%256==0)for(int i=0;i<W;i++){
            int missing=0;for(auto u:holes)missing+=(u.mask>>i)&1;
            auto z=c[i];
            assert(2*missing+(z.h==2)==2*z.src+z.paid);
            assert(abs(z.total-z.wait-z.paid-z.x+start)<1e-8);
        }
        if(t==1024 || t==2048 || t==4096){
            for(int j=0;j<K;j++){
                auto a=c[j],b=c[j+K];
                out[idx][j]={a.total-a.wait,b.total-b.wait,b.wait-a.wait};
            }
            out[idx++][K]={double(t),passive,0};
        }
    }
    return out;
}
#ifndef CLOCK_CHECK
int main(){
    puts("steps rounds denominator loss SE wait_loss supply_loss difference_vs_128 paired_SE_difference");
    for(int r:{1,4}){
        array<Times,M> z;
        #pragma omp parallel for schedule(dynamic)
        for(int s=0;s<M;s++)z[s]=run(s,r);
        for(int t=0;t<3;t++){
            double ref[M]={},refLoss=0;
            for(int j=0;j<=K;j++){
                double A=0,B=0,H=0;
                for(auto &x:z){auto p=x[t][j];A+=p.a;B+=p.b;H+=p.blocked;}
                double var=0,diff=0;
                if(!j)refLoss=1-B/A;
                for(int i=0;i<M;i++){
                    auto p=z[i][t][j];double e=(B/A*p.a-p.b)/A;
                    if(!j)ref[i]=e;
                    var+=e*e;diff+=(e-ref[i])*(e-ref[i]);
                }
                printf("%d %d %d %.8f %.8f %.8f %.8f %.8f %.8f\n",r,1024<<t,j==K?0:int(1/v[j]),
                    1-B/A,sqrt(var*M/(M-1)),H/A,1-B/A-H/A,1-B/A-refLoss,sqrt(diff*M/(M-1)));
            }
        }
        fflush(stdout);
    }
}
#endif
