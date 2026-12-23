#include "star.hpp"
int main(){
    puts("seed d N time attempts crossing valid represented mean_abs_multiplier min_signed max_signed smaller_gap max_error");
    for(int seed:{200100000,201100000})for(double d:{.25,.4,.65})for(int t:{2,9}){
        int N=5000,op=0,cross=0,count=0,any=0,smaller=0;
        double coef=0,lo=1,hi=-1,err=0;
        for(int i=0;i<N;i++){
            double tape[17][2][64];Star s(1,2,d,seed+i,tape);
            s.record=true;vector<double> ignore;s.next(INF,15,ignore);s.check();
            auto *p=s.pay;auto *a=s.dueTime;
            bool found=false;
            for(int j=0;j+1<int(p[0].size());j++){
                double b=p[0][j];if(b<t||b>=t+4)continue;
                op++;
                for(int k=0;k+1<int(p[1].size());k++){
                    double c=p[1][k],intoB=a[1][k],intoC=a[0][j];
                    if(intoB<=b||intoC<=c)continue;
                    cross++;
                    Site x=s.a[0],y=s.a[1];
                    x.f=776-32*(j+1);y.f=776-32*(k+1);
                    if(x.rate()*(intoB-b)>=1||y.rate()*(intoC-c)>=1)continue;
                    double u=x.rate(),w=y.rate();x.f+=U;y.f+=U;
                    double A=1-u/x.rate(),D=1-w/y.rate();
                    double B=b+1/x.rate()+A*(intoB-b);
                    double C=c+1/y.rate()+D*(intoC-c);
                    if(B+.8*d<=intoC||C+.8*d<=intoB)continue;
                    double r=1-A-D;
                    double delta=r*(b-c)+1/x.rate()-1/y.rate()+A*(intoB-c)-D*(intoC-b);
                    err=max({err,abs(B-p[0][j+1]),abs(C-p[1][k+1]),abs(delta-(p[0][j+1]-p[1][k+1]))});
                    assert(err<1e-9&&abs(r)<1);
                    count++;found=true;smaller+=abs(delta)<abs(b-c);
                    coef+=abs(r);lo=min(lo,r);hi=max(hi,r);
                }
            }
            any+=found;
        }
        printf("%d %.2f %d %d %d %d %d %d %.6f %.6f %.6f %d %.3g\n",seed,d,N,t,op,cross,count,any,coef/count,lo,hi,smaller,err);
    }
}
