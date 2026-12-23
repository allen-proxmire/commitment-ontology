#include "travel.hpp"
// Observe what the first refill could accomplish. Its clock decides nothing in this probe.
int main(){
    for(int style:{0,2})for(int seed:{94132000,95716000}){
        int n[8][8]{},missing=0;
        for(int id=seed;id<seed+30000;id++){
            Path z(id,.5,255);layout(z,id,style);z.mode=1;z.early=255;z.simulate();
            if(z.atFill<0){missing++;continue;}
            int* r=n[z.atFill];r[0]++;r[1]+=z.roomFill;r[2]+=z.blockFill;
            if(z.ok[2]){
                r[3]++;r[4]+=z.use[2];r[5]+=z.use[2]&&!z.roomFill;
                r[6]+=z.use[2]&&z.blockFill;r[7]+=z.use[2]&&z.roomFill;
            }
        }
        printf("layout %d seed %d missing %d\n",style,seed,missing);
        puts("bin fills open first_held landed accepted closed_to_open first_held_to_open open_to_open");
        for(int j=0;j<8;j++){
            printf("%d",j);for(int k:n[j])printf(" %d",k);puts("");
        }
    }
}
