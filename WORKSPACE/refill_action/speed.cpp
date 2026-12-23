#include "travel.hpp"
int main(){
    puts("layout seed factor quarter attempted landed accepted initially_held accepted_from_held");
    for(int style:{0,2})for(int seed:{97333000,99221000}){
        int r[5][4][5]{};
        double scale[]={.05,.5,1,1.5,2};
        for(int id=seed;id<seed+15000;id++){
            int q=-1,held=-1;
            for(int k=0;k<5;k++){
                Path a(id,.5,255);a.arm=4+(a.arm-4)/6;layout(a,id,style);
                a.mode=1;a.early=255;a.factor=scale[k];a.simulate();
                assert(a.atFill>=0&&a.issued>=2);
                if(!k){q=a.atFill/2;held=a.blockFill;}
                assert(q==a.atFill/2&&held==a.blockFill);
                int* v=r[k][q];
                v[0]++;v[1]+=a.ok[2];v[2]+=a.use[2];v[3]+=held;v[4]+=held*a.use[2];
            }
        }
        for(int k=0;k<5;k++)for(int q=0;q<4;q++){
            printf("%d %d %.2f %d",style,seed,scale[k],q);
            for(int v:r[k][q])printf(" %d",v);
            puts("");
        }
    }
}
