#include "travel.hpp"
struct Rule{
    int mask[9]{};
    void apply(Path& a)const{
        for(int j=0;j<8;j++)a.rates[j]=mask[j];
        a.cutoff=mask[8];
    }
    void print()const{for(auto v:mask)printf(" %d",v);puts("");}
};
Rule derive(int seed,int num,bool remember){
    int n[9][8]{},gain[9][8]{};
    for(int i=0;i<num;i++){
        int id=seed+i;
        Path a(id,.5,0);layout(a,id,2);a.simulate();
        for(int j=1;j<=a.choices;j++){
            Path b(id,.5,0);layout(b,id,2);
            b.forceAt=j;b.forceValue=1;b.simulate();
            int u=remember?a.lagBin[j]:0,v=a.cell[j];
            n[u][v]++;gain[u][v]+=b.hits-a.hits;
        }
    }
    Rule r;
    for(int j=0;j<9;j++)for(int i=0;i<8;i++){
        int cell=remember?j:0;
        if(gain[cell][i]>.02*n[cell][i])r.mask[j]|=1<<i;
    }
    return r;
}
int main(){
    Rule current=derive(50500000,16000,false),gap=derive(50500000,16000,true);
    printf("current");current.print();printf("gap");gap.print();
    puts("seed N layout jitter gap_cost rule hits rate vs_now SE_now vs_current SE_current wait_frac");
    for(int seed:{52331000,54331000})for(int s:{0,1,2,3,4,5})for(int bill:{0,1}){
        if(bill&&s!=2)continue;
        int N=s==2?10000:3000;
        double total[3]{},seen[3]{},wd[3]{},actions[3]{},squares[3][2]{};
        for(int i=0;i<N;i++){
            int hits[3]{};
            for(int k=0;k<3;k++){
                int id=seed+i;
                Path a(id,.5,k?260:0);layout(a,id,s);
                if(k)(k==1?current:gap).apply(a);
                a.gapCost=k==2?bill:0;
                a.simulate();
                hits[k]=a.hits;total[k]+=a.hits;seen[k]+=a.seen;
                for(int j=1;j<=a.choices;j++)wd[k]+=a.action[j];
                actions[k]+=a.choices;
            }
            for(int k=0;k<3;k++)for(int b=0;b<2;b++)squares[k][b]+=pow(hits[k]-hits[b],2);
        }
        for(int k=0;k<3;k++){
            printf("%d %d %d .20 %d %d %.6f %.6f",seed,N,s,bill,k,total[k]/N,total[k]/seen[k]);
            for(int b=0;b<2;b++){
                double delta=(total[k]-total[b])/N;
                printf(" %.6f %.6f",delta,sqrt(max(0.,squares[k][b]/N-delta*delta)/(N-1)));
            }
            printf(" %.6f\n",wd[k]/actions[k]);
        }
    }
}
