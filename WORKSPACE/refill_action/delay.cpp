#include "network.hpp"
int main(){
    puts("seed lag width ring oracle gained lost checked missed false_drops false_units dry total_units");
    for(int seed:{732810,882914})for(double t:{0.,.005,.01,.02,.04,.08}){
        double width[]={1./64,1./32,1./16,1./8,1./4,1.01};
        int dry[6]{},units[6]{},ok[6]{},ref=0,win[6]{},lost[6]{},checked[6]{},miss[6]{},bad[6]{},sent[6]{};
        for(int j=0;j<3000;j++){
            Track base=experiment(seed+j,0,.30,32,0,4,0,0,0,t);
            assert(!base.dry);int y=ring(base);ref+=y;
            for(int k=0;k<6;k++){
                Track h=experiment(seed+j,0,.30,32,1,4,0,0,0,t,width[k]);
                dry[k]+=h.dry;units[k]+=h.released;int x=!h.dry&&ring(h);ok[k]+=x;win[k]+=x&&!y;lost[k]+=!x&&y;
                checked[k]+=h.checked;miss[k]+=h.missed;bad[k]+=h.falseDrops;sent[k]+=h.falseUnits;
            }
        }
        for(int k=0;k<6;k++)printf("%d %.3f %.6f %d %d %d %d %d %d %d %d %d %d\n",
            seed,t,width[k],ok[k],ref,win[k],lost[k],checked[k],miss[k],bad[k],sent[k],dry[k],units[k]);
    }
}
