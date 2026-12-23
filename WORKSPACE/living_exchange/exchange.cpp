#include "relay.hpp"
#include <vector>
#include <numeric>
struct Sample{Site from,to;double remain;};
struct Outcome{
    int n=0,old=0,fresh=0,changed=0,oldBetter=0;
    double scores[3]{},sq[3]{};
};
constexpr int B=12;
int bin(double x){return min(B,int(B*x));}
void trial(int seed,Config c,double t,int N){
    int train[3][(B+1)*(B+1)]{};
    Outcome z;int singleton=0;
    Random r(seed);
    for(int pass=0;pass<2;pass++){
        vector<Sample> byCount[128];
        for(int i=0;i<N;i++){
            Pair p(r,c);p.until(c,r,t);
            assert(p.live);
            auto to=p.a[p.target],from=p.a[1-p.target];
            byCount[to.n].push_back({from,to,p.due-p.time});
        }
        // Within each receiving count, use a random cycle with no fixed points.
        for(auto &v:byCount){
            if(v.empty())continue;
            if(v.size()==1){if(pass)singleton++;continue;}
            shuffle(v.begin(),v.end(),r.engine);
            for(size_t j=0;j<v.size();j++){
                const auto &a=v[j],&other=v[(j+1)%v.size()];
                assert(a.to.f==other.to.f && a.to.n==other.to.n);
                auto encode=[&](const Site &to){
                    int i=bin(a.from.x),k=bin(to.x);
                    return array<int,3>{i*(B+1)+k,bin(a.remain)* (B+1)+k,
                        int(to.x+to.rate()*a.remain>=1-eps)};
                };
                auto x=encode(a.to),y=encode(other.to);
                for(int i=0;i<3;i++){
                    if(!pass){train[i][x[i]]++;train[i][y[i]]--;}
                    else{
                        auto vote=[&](int k){return (train[i][k]>0)-(train[i][k]<0);};
                        double s=.5+.25*(vote(x[i])-vote(y[i]));
                        z.scores[i]+=s;z.sq[i]+=s*s;
                    }
                }
                if(pass){
                    z.n++;z.old+=x[2];z.fresh+=y[2];z.changed+=x[2]!=y[2];
                    z.oldBetter+=x[2] && !y[2];
                }
            }
        }
    }
    printf("%d %.2f %.2f %.2f %d %d %.1f %d %d %d %d %d %d",seed,c.trip,c.jitter,c.spread,c.cost,c.stretch,t,z.n,singleton,z.old,z.fresh,z.changed,z.oldBetter);
    for(double s:z.scores)printf(" %.6f",s/z.n);
    puts("");
}
void feedback(int seed,Config c,int N){
    Random r(seed);int altered=0,move=0;double diff=0;
    for(int i=0;i<N;i++){
        Pair p(r,c),q=p;
        q.a[0].x=fmod(p.a[0].x+.5,1.);
        bool changed=false,retimed=false;
        for(int j=0;j<60;j++){
            assert(p.target==q.target && p.live && q.live);
            bool b=p.target==1;
            if(b)retimed|=abs(p.due-q.due)>eps;
            double noise=r.sym();
            bool x=p.land(c,noise),y=q.land(c,noise);
            if(b)changed|=x!=y;
        }
        altered+=changed;move+=retimed;diff+=abs(p.a[1].n-q.a[1].n);
    }
    if(!c.stretch)assert(!move && !altered);
    fprintf(stderr,"%d %.2f %.2f %d %d %d %d %.6f\n",seed,c.trip,c.jitter,c.stretch,N,move,altered,diff/N);
}
int main(){
    puts("seed trip jitter spread cost stretch time N singles old_used fresh_used different old_only pair_phase eta_and_phase use_score");
    Config c;
    for(double t:{2.,4.,8.,16.,32.})trial(84538,c,t,80000);
    trial(989351,c,16,80000);
    for(double d:{.15,.45,.60,.90}){auto a=c;a.trip=d;trial(84538,a,16,40000);}
    for(double j:{0.,.05,.5,.9}){auto a=c;a.jitter=j;trial(84538,a,16,40000);}
    for(int k:{0,1}){auto a=c;a.stretch=k;a.cost=0;trial(84538,a,16,40000);}
    c.stretch=true;trial(84538,c,16,80000);
    fprintf(stderr,"seed trip jitter stretch N different_times different_use mean_abs_B_count_change\n");
    for(bool s:{false,true})for(double d:{.15,.3,.6}){
        c.trip=d;c.stretch=s;feedback(32984,c,30000);
    }
}
