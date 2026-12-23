#include "network.hpp"
int main(){
    puts("seed maxlag gate width ring reference gains losses checked missed false_checks false_units dry");
    for(int seed:{732810,882914})for(double lag:{.04,.08,.12,.16}){
        double w[]={.0625,.125,.25,1.77*lag,0,.004,.012};
        int ok[7]{},wins[7]{},loss[7]{},checks[7]{},miss[7]{},bad[7]{},units[7]{},dry[7]{},ref=0;
        for(int id=seed;id<seed+3000;id++){
            auto base=experiment(id,0,.3,32,0,4,0,0,0,lag);
            assert(!base.dry);int y=ring(base);ref+=y;
            for(int k=0;k<7;k++){
                auto h=experiment(id,0,.3,32,k<4?1:2,4,0,0,0,lag,w[k]);
                int x=!h.dry&&ring(h);
                ok[k]+=x;wins[k]+=x&&!y;loss[k]+=!x&&y;checks[k]+=h.checked;
                miss[k]+=h.missed;bad[k]+=h.falseDrops;units[k]+=h.falseUnits;dry[k]+=h.dry;
            }
        }
        for(int k=0;k<7;k++)printf("%d %.2f %d %.6f %d %d %d %d %d %d %d %d %d\n",
            seed,lag,k,w[k],ok[k],ref,wins[k],loss[k],checks[k],miss[k],bad[k],units[k],dry[k]);
    }
}
