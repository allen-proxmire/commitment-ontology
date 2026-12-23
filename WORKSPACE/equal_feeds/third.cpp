#include "units.hpp"
constexpr int J=10,H=256;
struct Trace{
    int k[J];
    double when;
};
Trace response(Site b,State z,Param c,const Noise& eta){
    z.p[0]=b;
    Audit rec;
    run(z,c,20,eta,&rec,3);
    assert(rec.length[1]==3 && !z.broken);
    auto x=rec.counts[1],h=rec.kind[1];
    return {{h[0],h[1],h[2],x[0],x[1],x[2],x[1]-x[0],x[2]-x[1],
            h[0]+2*h[1]+4*h[2],(min(x[0],14)*16+min(x[1]-x[0],15))},rec.pay[1][2]};
}
void test(int seed,int N,int m,int rule,double duration,double uncertainty,int control,double d=.30){
    Param a{m,rule},b=a;b.d=d;
    RNG r(seed);
    int tr[J][H]{},changed[J]{},stays[2]{},diff=0;
    double score[J]{},square[J]{};
    for(int i=0;i<2*N;i++){
        State pre=init(r,a),post=init(r,b);
        pre.p[0].x*=.5;
        double t=duration+uncertainty*r.sym();
        Noise past(r),future(r);
        Site link[2];
        for(int u:{0,1}){
            auto z=pre;z.p[0].x+=.5*u;
            run(z,a,t,past);
            assert(!z.broken);
            z.clear();link[u]=z.p[1];link[u].last=-INF;
        }
        // control 1: same working stock and counts. control 2: same progress.
        if(control==1)for(auto& v:link){v.f=776;v.n=0;}
        if(control==2)link[1].x=link[0].x=r.u();
        Trace x=response(link[0],post,b,future),y=response(link[1],post,b,future);
        if(i>=N){
            diff+=abs(x.when-y.when)>1e-9;
            stays[0]+=x.k[1]==2;stays[1]+=y.k[1]==2;
        }
        for(int j=0;j<J;j++){
            int l=x.k[j],h=y.k[j];assert(l<H && h<H);
            if(i<N){tr[j][l]++;tr[j][h]--;}
            else{
                auto vote=[&](int code){return (tr[j][code]>0)-(tr[j][code]<0);};
                changed[j]+=l!=h;
                double v=.5+.25*(vote(l)-vote(h));
                score[j]+=v;square[j]+=v*v;
                if(!rule)assert(l==h);
            }
        }
    }
    printf("%d %d %d %d %.2f %.2f %d %.2f %d %d %d %d %d",seed,N,m,rule,duration,uncertainty,control,d,diff,stays[0],stays[1],changed[1],changed[4]);
    for(int j=0;j<J;j++){
        double v=score[j]/N;
        printf(" %.6f %.6f",v,sqrt(max(0.,square[j]/N-v*v)/(N-1)));
    }
    puts("");fflush(stdout);
}
#ifndef LOCAL_TEST
int main(){
    puts("seed N units rule contact uncertainty control new_trip third_time_changed low_held2 high_held2 held2_changed count2_changed mode1 se mode2 se mode3 se count1 se count2 se count3 se gap2 se gap3 se modes se first_gaps se");
    for(int m:{2,3}){
        int rule=m==2?4:1;
        test(520391,50000,m,rule,8,0,0);
        for(double t:{2.,4.,16.})test(81923,15000,m,rule,t,0,0);
        for(double w:{.5,2.})test(81923,15000,m,rule,8,w,0);
        for(int k:{1,2})test(519872,20000,m,rule,8,0,k);
        test(81923,8000,m,0,8,0,0);
    }
}
#endif
