#include "travel.hpp"
int main(int argc,char** argv){
    assert(argc==4);
    int seed=atoi(argv[1]),N=atoi(argv[2]),style=atoi(argv[3]);
    for(int i=0;i<N;i++){
        int id=seed+i;Path z(id,.5,252);layout(z,id,style);
        RNG r(id+9320000);
        z.snapshot=.25+1.75*r.u();
        z.simulate();
        int row[]={z.secondF,z.secondX,z.fine,z.fromBin,z.secondPos,z.atSecond,z.observeF,z.observeX,z.observePos,z.observeA,z.lagBin[2]};
        assert(fwrite(row,sizeof(int),11,stdout)==11);
    }
}
