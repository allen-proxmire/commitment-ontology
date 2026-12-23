#include "model.hpp"
// Can we enter the prediction from an arbitrary instant? For every route
// require one unit at or approaching each end. Forecast from that state.
struct Snapshot{
    World w;
    double landing[5][5]{};
    int seq[5][2]{},initial[5]{};
    Snapshot(const World& a):w(a){
        for(int i=0;i<5;i++)initial[i]=a.a[i].f%U;
        for(int i=1;i<5;i++)for(int j:{0,1})seq[i][j]=a.seq[i][j];
    }
    bool ready(){
        int count[5][5]{};
        for(int k=0;k<w.m;k++){
            auto e=w.q[k];landing[e.j][e.i]=e.t;count[e.j][e.i]++;
        }
        for(int i=0;i<5;i++)for(int j:{i-1,i+1})if(j>=0&&j<5){
            if(w.held[i][j]){count[i][j]++;landing[i][j]=w.t;}
            if(count[i][j]!=1)return false;
        }
        return true;
    }
    bool step(array<double,5>& x,int k,double minimum=0){
        double fresh[5][5]{};
        for(int i=0;i<5;i++){
            Site z=w.a[i];z.f=initial[i]-32*k;
            double u=z.rate();z.f+=U;double v=z.rate();z.f+=U;
            bool interior=i&&i<4;
            double h=(w.mode==1||!interior)?v:z.rate();
            double first=landing[i][i?i-1:1],second=interior?landing[i][i+1]:first;
            if(first>second)swap(first,second);
            double start=k?x[i]:6,remain=k?1:1-z.x;
            if(first<start)return false;
            x[i]=(remain+u*start+(v-u)*first+(h-v)*second)/h;
            if(x[i]<=second)return false;
        }
        for(int i=1;i<5;i++)for(int dir:{0,1}){
            int from=i-dir,to=i-1+dir;
            int n=seq[i][dir]++;assert(n<160);
            fresh[to][from]=x[from]+(minimum?minimum:w.p->trip[i][dir][n]);
            if(fresh[to][from]<=x[to])return false;
        }
        for(int i=1;i<5;i++){
            landing[i][i-1]=fresh[i][i-1];landing[i-1][i]=fresh[i-1][i];
        }
        return true;
    }
    double verify(array<double,5> x){
        vector<pair<double,int>> order;
        for(int i=0;i<5;i++)order.emplace_back(x[i],i);
        sort(order.begin(),order.end());double error=0;
        for(auto [t,i]:order){
            int n=w.a[i].n;w.run(t+1.e-10);
            assert(!w.dry&&w.a[i].n==n+1&&w.a[i].f<U);
            error=max(error,abs(w.t-w.a[i].x/w.a[i].rate()-t));
        }
        assert(error<1e-8);return error;
    }
};
int main(){
    puts("seed d mode N balanced layers valid mean_spread max_residual recovered_valid recovered_others first_safe safe_recovered first_miss");
    for(int seed:{214100000,215100000,216100000,217100000})for(double d:{.25,.35,.4,.45,.65})for(int mode:{1,2}){
        if(seed<216100000?(d==.35||d==.45):(mode==1||d==.25||d==.65))continue;
        int miss=-1;
        int safe=0,safeOK=0,N=4000,balanced=0,ok[6]{},recovered[6]{},total=0;
        double spread[6]{},err[6]{};
        for(int id=seed;id<seed+N;id++){
            Plan p;World a(p,5,2,d,true,id,mode);a.run(6);
            World b=a;b.a[2].x+=a.a[2].x>=.5?-.5:.5;
            Snapshot s(a),r(b);
            Snapshot f=s,g=r;array<double,5> h{},j{};
            bool first=f.ready()&&g.ready()&&f.step(h,0,.8*d)&&g.step(j,0,.8*d);
            safe+=first;
            a.run(14);b.run(14);assert(!a.dry&&!b.dry);
            auto e=[&](int i){return a.a[i].n-b.a[i].n+a.a[i].x-b.a[i].x;};
            bool all=true;
            for(int i=1;i<5;i++)all&=abs(e(i)-e(i-1))<=.125;
            total+=all;safeOK+=first&&all;if(first&&!all&&miss<0)miss=id;
            if(!s.ready()||!r.ready())continue;
            balanced++;
            array<double,5> x{},y{};double last=INF;
            for(int k=0;k<6;k++){
                if(!s.step(x,k)||!r.step(y,k)){assert(k||!first);break;}
                ok[k]++;recovered[k]+=all;
                err[k]=max({err[k],s.verify(x),r.verify(y)});
                double lo=INF,hi=-INF;
                for(int i=0;i<5;i++){lo=min(lo,x[i]-y[i]);hi=max(hi,x[i]-y[i]);}
                assert(hi-lo<=last+1.e-9);last=hi-lo;spread[k]+=last;
            }
        }
        for(int k=0;k<6;k++)printf("%d %.2f %d %d %d %d %d %.7f %.3g %d %d %d %d %d\n",seed,d,mode,N,balanced,k+1,ok[k],spread[k]/max(1,ok[k]),err[k],recovered[k],total-recovered[k],safe,safeOK,miss);
    }
}
