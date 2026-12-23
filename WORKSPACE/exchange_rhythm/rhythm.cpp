#include "star.hpp"
#include <complex>
constexpr double turn=6.283185307179586;
double phase(const vector<double>& a,double t){
    auto i=upper_bound(a.begin(),a.end(),t);
    if(i==a.end()||i==a.begin())return INF;
    return double(i-a.begin())+(t-i[-1])/(*i-i[-1]);
}
struct Stats{
    int n=0,steady=0,near=0,opposite=0;
    double cosine=0,sine=0,spread=0;
    void add(const vector<double>& b,const vector<double>& c,int t){
        double lo=INF,hi=-INF;
        complex<double> z{};
        for(int j=0;j<=16;j++){
            double u=phase(b,t+j*.25),v=phase(c,t+j*.25);
            if(u==INF||v==INF)return;
            lo=min(lo,u-v);hi=max(hi,u-v);z+=polar(1.,turn*(u-v));
        }
        z/=17.;cosine+=z.real();sine+=z.imag();spread+=abs(z);n++;
        if(hi-lo<=.25){
            steady++;
            near+=abs(arg(z))<turn/4;
            opposite+=abs(arg(z))>=turn/4;
        }
    }
    void print()const{
        printf(" %d %d %d %d %.6f %.6f %.6f",n,steady,near,opposite,cosine/n,sine/n,spread/n);
    }
};
int main(){
    puts("seed leaves units d boost window N real[n tight same_half opposite_half cos sin within] mixed[same_fields]");
    for(int seed:{191100000,192100000})for(int n:{1,2,5})for(int u:{1,2,3})for(double d:{.25,.40,.65}){
        Stats stats[2][2][2];int N=4000;
        for(int i=0;i<N;i++){
            double a[17][2][64],b[17][2][64];
            Star x(n,u,d,seed+i,a),y(n,u,d,seed+i+400000,b);
            for(int j=0;j<=n;j++)y.a[j].s=x.a[j].s;
            for(int boost:{0,1}){
                Star r=x,m=y;vector<double> ignore;
                for(auto p:{&r,&m}){
                    p->record=true;p->boost=boost;
                    p->next(INF,15,ignore);p->check();
                }
                for(int k:{0,1})for(int mix:{0,1})
                    stats[boost][k][mix].add(r.pay[0],(mix?m:r).pay[1],k?9:2);
            }
        }
        for(int b:{0,1})for(int k:{0,1}){
            printf("%d %d %d %.2f %d %d %d",seed,n,u,d,b,k?9:2,N);
            for(auto& a:stats[b][k])a.print();
            puts("");
        }
    }
}
