#include "travel.hpp"
int main(int argc,char** argv){
    assert(argc==5);
    int seed=atoi(argv[1]),N=atoi(argv[2]),style=atoi(argv[3]),policy=atoi(argv[4]);
    for(int i=0;i<N;i++){
        int id=seed+i;Path z(id,.5,policy);layout(z,id,style);
        z.simulate();
        if(z.choices>=2){
            assert(z.elapsed>=z.arrivalGap&&z.arrivalGap>=0);
            if(z.action[1])assert(z.elapsed%8==z.secondX);
        }
        int row[]={z.secondX,z.elapsed,z.arrivalGap,z.atSecond,z.ok[2]?z.use[2]:-1,z.action[1],z.fromBin};
        assert(fwrite(row,sizeof(int),7,stdout)==7);
    }
}
