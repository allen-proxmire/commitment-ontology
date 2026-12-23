#include "model.hpp"
// Controlled starts. Each site has just paid once, with two flights
// per edge going in opposite directions. The middle site can lead.
using Times=array<double,5>;
struct Test{
    World w;
    Times release{};
    int round=0;
    double error=0;
    Test(Plan& p,int seed,double d,double lead,int mode):w(p,5,2,d,true,seed,mode){
        w.m=0;
        for(int j=0;j<5;j++){
            auto& a=w.a[j];a.f=744;a.n=1;
            release[j]=j==2?-lead:0;
            a.x=-release[j]*a.rate();
            for(int h:{j-1,j+1})if(h>=0&&h<5){
                w.t=release[j];a.f+=U;w.send(j,h);
            }
        }
        w.t=0;w.check();
    }
    double weight=1;
    // Use only current layer, local reserve, site multipliers and flight draws.
    bool step(Times& next){
        weight=1;
        for(int i=0;i<5;i++){
            Site z;z.s=w.a[i].s;z.f=744-32*round;
            double u=z.rate();z.f+=U;double v=z.rate();z.f+=U;
            double h=(w.mode==1?v:z.rate());
            vector<double> arrival;
            for(int j:{i-1,i+1})if(j>=0&&j<5)
                arrival.push_back(release[j]+w.p->trip[max(i,j)][j<i][round]);
            sort(arrival.begin(),arrival.end());
            if(arrival[0]<=release[i])return false;
            if(arrival.size()==1)h=v;
            next[i]=(1+u*release[i]+(v-u)*arrival[0]+
                     (h-v)*arrival.back())/h;
            if(next[i]<=arrival.back())return false;
            weight=min({weight,u/h,(v-u)/h});
            if(arrival.size()>1)weight=min(weight,(h-v)/h);
        }
        // No following-layer arrival can interrupt a predicted renewal.
        for(int i=1;i<5;i++)for(int dir:{0,1}){
            int from=i-dir,to=i-1+dir;
            if(next[from]+w.p->trip[i][dir][round+1]<=next[to])return false;
        }
        return true;
    }
    void verify(Times next){
        // Stop as each predicted renewal occurs and verify its successor
        // state. The next layer cannot reach this site before that renewal.
        vector<pair<double,int>> order;
        for(int j=0;j<5;j++)order.emplace_back(next[j],j);
        sort(order.begin(),order.end());
        for(auto [t,i]:order){
            w.run(t+1e-10);
            assert(!w.dry&&w.a[i].n==round+2&&w.a[i].f<U);
            double actual=w.t-w.a[i].x/w.a[i].rate();
            error=max(error,abs(t-actual));assert(error<1e-8);
        }
        release=next;round++;
    }
};
double range(const Times& x,const Times& y){
    double lo=INF,hi=-INF;
    for(int i=0;i<5;i++){lo=min(lo,x[i]-y[i]);hi=max(hi,x[i]-y[i]);}
    return hi-lo;
}
int main(){
    puts("seed d mode layer N paired_valid mean_spread max_spread mean_center_shift two_step_checks largest_residual mean_near_shift mean_end_shift");
    for(int seed:{209100000,210100000})for(double d:{.25,.4,.65})for(int mode:{1,2}){
        int n[13]{},bounds[13]{},N=4000;
        double total[13]{},peak[13]{},err[13]{},center[13]{},near[13]{},edge[13]{};
        for(int id=seed;id<seed+N;id++){
            Plan p,q;Test a(p,id,d,0,mode),b(q,id,d,.1,mode);
            double spread[13]{.1},m[13]{};
            for(int k=1;k<=12;k++){
                Times x,y;
                if(!a.step(x)||!b.step(y))break;
                a.verify(x);b.verify(y);n[k]++;
                double r=spread[k]=range(x,y);
                total[k]+=r;peak[k]=max(peak[k],r);
                center[k]+=x[2]-y[2];
                near[k]+=(x[1]-y[1]+x[3]-y[3])*.5;
                edge[k]+=(x[0]-y[0]+x[4]-y[4])*.5;
                err[k]=max({err[k],a.error,b.error});
                assert(r<=spread[k-1]+1e-10);
                m[k]=a.weight;
                if(k>=2&&mode==2){
                    assert(r<=(1-m[k]*m[k-1])*spread[k-2]+1e-10);
                    bounds[k]++;
                }
            }
        }
        for(int k=1;k<=12;k++)printf("%d %.2f %d %d %d %d %.8f %.8f %.8f %d %.3g %.8f %.8f\n",seed,d,mode,k,N,n[k],total[k]/max(1,n[k]),peak[k],center[k]/max(1,n[k]),bounds[k],err[k],near[k]/max(1,n[k]),edge[k]/max(1,n[k]));
    }
}
