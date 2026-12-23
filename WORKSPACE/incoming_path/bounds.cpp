#include "score.hpp"
using Times=array<double,5>;
// Layer k starts with k payments per site. Evaluate all lower endpoints or all upper.
Times layer(const World& z,Times x,int k,double d){
    Times y{};
    for(int i=0;i<5;i++){
        Site a=z.a[i];a.f=776-k*32;
        double u=a.rate();a.f+=U;double v=a.rate();a.f+=U;
        double w=(i>0&&i<4)?a.rate():v;
        double t=x[i?i-1:1]+d,r=(i>0&&i<4)?x[i+1]+d:t;
        y[i]=(1+u*x[i]+(v-u)*min(t,r)+(w-v)*max(t,r))/w;
    }
    return y;
}
int main(){
    puts("seed N d jitter lead certified1 certified3 certified6 certified12 realized12 identical12 avg_certified");
    for(int seed:{238100000,239100000})for(double d:{.25,.40,.65})for(double jitter:{.01,.05,.10,.20})for(double lead:{0.,.1}){
        int N=1000,pass[13]{},same=0,actual=0,sum=0;
        for(int j=0;j<N;j++){
            Plan p;World a(p,5,2,d,true,seed+j,2);
            for(int i=1;i<5;i++)for(auto& dir:p.trip[i])for(auto& x:dir)x=d+(x-d)*jitter/.2;
            Times low{},high{},ls[13]{},hs[13]{};
            a.m=0;
            for(int i=0;i<5;i++){
                a.a[i].n=1;a.a[i].f=744;
                low[i]=high[i]=a.t=i==2?-lead:0;
                a.a[i].x=-a.t*a.a[i].rate();
                for(int h:{i-1,i+1})if(h>=0&&h<5){a.a[i].f+=U;a.send(i,h);}
            }
            a.t=0;a.check();
            double l=d*(1-jitter),h=d*(1+jitter);
            int through=0;
            for(int k=1;k<=12;k++){
                auto nextL=layer(a,low,k,l),nextH=layer(a,high,k,h);
                bool ok=true;
                for(int i=0;i<5;i++)for(int r:{i-1,i+1})if(r>=0&&r<5){
                    ok&=low[r]+l>high[i]&&high[r]+h<nextL[i]&&nextL[r]+l>nextH[i];
                }
                if(!ok)break;
                ls[k]=low=nextL;hs[k]=high=nextH;through=k;pass[k]++;
            }
            sum+=through;
            World b=a;b.mode=13;
            a.run(14);b.run(14);assert(!a.dry&&!b.dry);
            bool paired=true,match=true;
            for(int i=0;i<5;i++)for(int k=1;k<=12;k++){
                double t=a.stamp[i][k+1],u=b.stamp[i][k+1];
                bool agree=t>0&&u>0&&abs(t-u)<1.e-9;
                if(k<=through)assert(agree&&t>=ls[k][i]-1.e-9&&t<=hs[k][i]+1.e-9&&b.proper[i][k+1]);
                paired&=b.proper[i][k+1];match&=agree;
            }
            actual+=paired;same+=match;
        }
        printf("%d %d %.2f %.2f %.2f %d %d %d %d %d %d %.4f\n",seed,N,d,jitter,lead,pass[1],pass[3],pass[6],pass[12],actual,same,double(sum)/N);
    }
}
