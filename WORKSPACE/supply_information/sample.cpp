#include "travel.hpp"
// Common arming time and route within each pair, independent clocks and traffic.
int main(int argc,char** argv){
    assert(argc==6);
    int seed=atoi(argv[1]),N=atoi(argv[2]),style=atoi(argv[3]),policy=atoi(argv[4]),vary=atoi(argv[5]);
    for(int j=0;j<N;j+=2){
        RNG shared(seed+j+7452181);
        double start=4+6*shared.u();
        for(int k=0;k<2;k++){
            int id=seed+j+k;
            Path z(id,.5,policy);z.arm=start;layout(z,seed+j,style);
            if(vary){
                RNG local(id+4989671);
                z.balanceAdjust=(int(local.g()%7)-3)*32;
                z.a[2].f+=z.balanceAdjust;
            }
            z.simulate();
            int row[]={z.observeF,z.observeX,z.observePos,z.observeA,z.observeB,
                z.secondF,z.secondX,z.atSecond,z.secondA,z.secondB,
                z.ok[1]?z.use[1]:-1,z.ok[2]?z.use[2]:-1,z.secondPos,z.choices,
                int(4*(start-4)),z.issued,z.hits};
            assert(fwrite(row,sizeof(int),17,stdout)==17);
        }
    }
}
