#define READ_BIT
#include "second.cpp"
const int B=12;
int cell(double x){return min(B,int(B*x));}
void run(int seed,int N,double jitter,double time,int cost,bool dock,double spread){
    Random r(seed);
    int tr[5][1024]{};
    double sum[5]{},sq[5]{};
    int flips=0;
    for(int i=0;i<2*N;i++){
        Tape v(r);
        // Equal-prior bit in A's cycle. Unknown position within the chosen half.
        v.p[0].x*=.5;
        for(auto& a:v.p)a.s=1+(a.s-1)*spread/.03;
        auto lo=simulate(v,.30,jitter,cost,dock,false,time);
        auto hi=simulate(v,.30,jitter,cost,dock,true,time);
        int l[5],h[5];
        auto encode=[](const Out &z,int* f){
            int a=cell(z.phase[0]),b=cell(z.phase[1]);
            f[0]=a;f[1]=b;f[2]=z.n[1];f[3]=a*(B+1)+b;
            f[4]=z.n[1]*(B+1)+b;
            assert(f[4]<1024);
        };
        encode(lo,l);encode(hi,h);
        if(i>=N)flips+=(l[1]!=h[1]);
        for(int j=0;j<5;j++)if(i<N){
            tr[j][l[j]]++;tr[j][h[j]]--;
        }else{
            auto vote=[&](int k){return (tr[j][k]>0)-(tr[j][k]<0);};
            double s=.5+.25*(vote(l[j])-vote(h[j]));
            sum[j]+=s;sq[j]+=s*s;
        }
    }
    printf("%d %d %.2f %.2f %d %d %.2f %d",seed,N,jitter,time,cost,dock,spread,flips);
    for(int j=0;j<5;j++){
        double m=sum[j]/N;printf(" %.6f %.6f",m,sqrt(max(0.,sq[j]/N-m*m)/(N-1)));
    }
    puts("");fflush(stdout);
}
int main(){
    puts("seed N jitter time cost dock spread B_changed_bin A se B se B_count se pair se B_count_phase se");
    for(bool dock:{false,true})for(double t:{1.,2.,4.,8.,16.})run(119773,30000,.2,t,32,dock,.03);
    for(double j:{0.,.5,.9})run(119773,30000,j,16,32,true,.03);
    for(double t:{2.,16.})run(334568,50000,.2,t,32,true,.03);
    for(bool dock:{false,true})for(double j:{0.,.2})for(double t:{4.,16.,32.})run(655391,15000,j,t,0,dock,0.);
}
