// Event times are real-valued. Classifier uses local readings only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
using Stream=vector<double>;
struct Stamp {double x,y;}; // receiver midpoint, foreign clock on reply
struct Map{
    double scale,shift;
    double operator()(double y)const{return scale*y+shift;}
};
Map estimate(Stamp* p,int n,bool scale){
    double x=0,y=0,c=0,v=0;
    for(int i=0;i<n;i++){x+=p[i].x;y+=p[i].y;}
    x/=n;y/=n;
    for(int i=0;i<n;i++){c+=(p[i].x-x)*(p[i].y-y);v+=(p[i].x-x)*(p[i].x-x);}
    double b=scale && n>1?c/v:1;
    return {1/b,x-y/b};
}
// A possible shared feed must span the window with alternating arrivals.
// Ignore extra arrivals, which might belong to either private connection.
bool fits(const Stream& a,const Stream& b,Map f,double lo,double hi,double margin){
    double maxgap=2+margin,mingap=1-margin;
    int i=0,j=0,r[2]={},len[2]={};
    double live[2][128];
    while(i<int(a.size()) || j<int(b.size())){
        int u=i==int(a.size()) || (j<int(b.size()) && f(b[j])<a[i]);
        double t=u?f(b[j++]):a[i++];
        if(t<lo)continue;
        if(t>hi)break;
        int k=1-u;
        while(r[k]<len[k] && live[k][r[k]]<t-maxgap)r[k]++;
        if(t<=lo+maxgap || (r[k]<len[k] && live[k][r[k]]<=t-mingap)){
            if(t>=hi-maxgap)return true;
            assert(len[u]<128);live[u][len[u]++]=t;
        }
    }
    return false;
}
struct Stat{long long no[2]{},close=0;double error=0;};
constexpr int N=30000;
void experiment(int seed,double skew,double bias){
    mt19937_64 rng(seed);
    auto rand01=[&](){return (rng()>>11)*0x1p-53;};
    Stat st[6][4]{};
    for(int i=0;i<N;i++){
        Stream obs[4]; // receiver 0, old 1, stranger 2 and its former partner 3
        // At each outer site one additional private leg to a common hub.
        for(int e=0;e<6;e++){
            int a=e<4?e:(e-4)*2,b=e<4?-1:a+1;
            if(rng()%2)swap(a,b);
            double t=-96+rand01();
            while(t<0){
                if(t>=-56 && a>=0)obs[a].push_back(t);
                swap(a,b);t+=1+rand01();
            }
        }
        double origin=200*rand01()-100;
        for(auto &v:obs)sort(v.begin(),v.end());
        for(double &x:obs[0])x+=origin;
        double hi=origin-9-5*rand01(),lo=hi-16;
        for(int u=0;u<2;u++){
            double rate=1+skew*(2*rand01()-1),offset=200*rand01()-100;
            auto &b=obs[u+1];
            for(double& y:b)y=offset+rate*y;
            double start=rand01()*3;
            Stamp p[16];
            for(auto &s:p){
                // One auxiliary travelling probe, two hops each way, immediate echo.
                double out=2+rand01()+rand01()+bias,back=2+rand01()+rand01()-bias;
                s={origin+start+(out+back)/2,offset+rate*(start+out)};
                start+=out+back;
            }
            int k=0;
            for(int n:{0,1,2,4,8,16}){
                Map f=n?estimate(p,n,skew!=0):Map{1/rate,origin-offset/rate};
                auto err=[&](double x){return abs(f(offset+rate*(x-origin))-x);};
                double worst=max(err(lo),err(hi));
                int l=0;
                for(double m:{0.,.125,.25,.5}){
                    auto &v=st[k][l++];
                    bool ok=fits(obs[0],b,f,lo,hi,m);
                    if(!u && !n)assert(ok);
                    v.no[u]+=!ok;v.error+=worst;v.close+=worst<.25;
                }
                k++;
            }
        }
    }
    int k=0;
    for(int n:{0,1,2,4,8,16}){
        int l=0;
        for(double m:{0.,.125,.25,.5}){
            auto v=st[k][l++];
            printf("%.3f %.3f %d %.3f %d %.6f %.6f %lld %lld %.6f\n",skew,bias,n,m,N,v.error/(2*N),v.close/(2.*N),v.no[0],v.no[1],.5+.5*(v.no[1]-v.no[0])/N);
        }
        k++;
    }
}
int main(){
    puts("max_rate_error bias echoes allowance N mean_max_error within_quarter excluded_old excluded_fresh accuracy");
    experiment(91835,0,0);experiment(91835,.03,0);experiment(91835,.03,.5);
}
