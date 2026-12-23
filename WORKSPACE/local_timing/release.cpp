#include "ring.hpp"
void releaseBatch(int seed,int N,double d,int rule,double scatter){
    int total=0,near=0,exact=0,both=0,late=0,strong=0,links=0,paid=0;
    double lag=0;
    for(int j=0;j<N;j++){
        Run other;
        if(rule==2)other=runGroup(seed+j+708231,d,0,1);
        auto a=runGroup(seed+j,d,0,rule,scatter,&other);
        int n=chains(a,9,6);links+=n;late+=n==6;
        if(n==6){
            bool all=true;for(int i=0;i<L;i++)for(int k=0;k<L;k++)if(i!=k)all&=close(a.pay[i],a.pay[k],9);
            strong+=all;
        }
        total+=a.after;both+=a.both;near+=a.brief;exact+=a.exact;lag+=a.lag;paid+=a.paid;
    }
    printf("%d %d %.2f %d %.2f %d %d %d %d %.6f %.6f %d %d %.6f\n",seed,N,d,rule,scatter,total,both,near,exact,lag/both,links/(6.*N),late,strong,double(paid)/N);
}
int main(){
    puts("seed N d policy scatter late_payments both near exact mean_separation edge_fraction ring_count all_pairs total_payments");
    for(int seed:{318455,742054})for(double d:{.30,.40}){
        for(int policy:{0,1,2})releaseBatch(seed,2000,d,policy,0);
        for(double x:{.05,.20})releaseBatch(seed,2000,d,3,x);
        for(double x:{.9,1.1})releaseBatch(seed,2000,d,4,x);
    }
}
