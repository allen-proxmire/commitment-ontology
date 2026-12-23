#include "route.hpp"
// Diagnostic only. C's actual sending rule never reads a label or a trained table.
struct Table{
    int a[2][8]{},n[2]{};
    void add(int x,int y){a[y][x]++;n[y]++;}
    void test(const Table& other)const{
        double hit[2]{};
        for(int j=0;j<8;j++){
            long long k=1LL*a[1][j]*n[0]-1LL*a[0][j]*n[1];
            for(int y=0;y<2;y++)hit[y]+=other.a[y][j]*(k==0?.5:double((k>0)==y));
        }
        double f=hit[0]/other.n[0],s=hit[1]/other.n[1];
        printf(" %d %d %.5f %.5f %.5f\n",other.n[0],other.n[1],f,s,.5*(f+s));
    }
};
void readout(double p,int policy,int train,int test,int N,double jit=.2){
    Table grid[2][6];
    for(int h=0;h<2;h++)for(int i=0;i<N;i++){
        Path z((h?test:train)+i,p,policy,32,.8,jit);
        z.simulate();
        auto t=grid[h];
        if(z.filled>=1 && z.ok[1]){
            t[0].add(z.atFill,z.use[1]);
            if(!z.source[1])t[1].add(z.atFill,z.use[1]);
        }
        if(z.choices>=2){
            t[2].add(z.cell[2],z.atSecond);
            if(z.ok[2])t[3].add(z.cell[2],z.use[2]);
            if(z.ok[1])t[4].add(z.cell[2],z.use[1]);
            if(z.ok[1]&&!z.source[1])t[5].add(z.cell[2],z.use[1]);
        }
    }
    for(int q=0;q<6;q++){
        printf("%d %d %d %.3f %.2f %d %d",train,test,N,p,jit,policy,q);
        grid[0][q].test(grid[1][q]);
    }
}
#ifndef TABLE_ONLY
int main(){
    puts("train test N position jitter policy question negative positive specificity sensitivity balanced_accuracy");
    for(int seed:{1280020,1346012})for(int policy:{0,255,252})
        readout(.5,policy,1130481,seed,10000);
    for(double p:{.125,.25,.375,.625,.75,.875})readout(p,252,1130481,1280020,10000);
    readout(.5,252,1130481,1280020,10000,.4);
}
#endif
