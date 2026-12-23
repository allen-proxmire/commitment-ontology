#define READ_BIT
#define LONG_TEST
#include "second.cpp"
constexpr int K=13;
void test(int seed,int N,double time,double err,double spread,int cost,double uncertainty,bool dock){
    Random r(seed),readTime(seed+34323);
    int tr[6][K]{};
    double score[6]{};
    for(int i=0;i<2*N;i++){
        Tape v(r);
        v.p[0].x*=.5;
        for(auto &a:v.p)a.s=1+(a.s-1)*spread/.03;
        double t=time+uncertainty*readTime.sym();
        Out y[2]={simulate(v,.30,err,cost,dock,false,t),simulate(v,.30,err,cost,dock,true,t)};
        // Cut by removing the feed and the extra whole from circulation, including a parked unit.
        // At B, 0 < remaining loose stock < 1, so no autonomous renewal can follow.
        double waits[]={0,.1,.25,.5,1.,4.};
        for(int j=0;j<6;j++){
            int k[2];
            for(int u=0;u<2;u++){
                Site b=v.p[1];b.f-=cost*y[u].n[1];assert(b.f>0 && b.f<U);
                double x=min(1.,y[u].phase[1]+b.rate()*waits[j]);
                k[u]=int(x*(K-1));
            }
            if(i<N){tr[j][k[0]]++;tr[j][k[1]]--;}
            else{
                auto vote=[&](int b){return (tr[j][b]>0)-(tr[j][b]<0);};
                score[j]+=.5+.25*(vote(k[0])-vote(k[1]));
            }
        }
    }
    printf("%d %d %.2f %.2f %.2f %d %.2f %d",seed,N,time,err,spread,cost,uncertainty,dock);
    for(double x:score)printf(" %.6f",x/N);
    puts("");fflush(stdout);
}
int main(){
    puts("seed N time jitter spread cost read_uncertainty dock B_at_cut plus_0.1 plus_0.25 plus_0.5 plus_1 plus_4");
    for(double w:{0.,.1,.5,1.,4.})test(237683,12000,16,.2,.03,32,w,true);
    for(double t:{32.,128.,512.})for(double spread:{0.,.03})test(78124,5000,t,.2,spread,0,0,true);
    for(bool dock:{false,true})test(881731,5000,512,0,0,0,0,dock);
}
