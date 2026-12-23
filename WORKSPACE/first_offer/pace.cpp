#include "travel.hpp"
// Resolve held first offers into three outcomes, and check the first renewal time.
int main(){
    puts("seed parts cohort open still_held other competition_wins competition_losses A_occupies_natural_wins");
    for(int seed:{97333000,99221000,115820000,117710000}){
        int n[5]{},open[5]{},held[5]{},other[5]{},win[5]{},loss[5]{},third[5]{};
        for(int id=seed;id<seed+15000;id++){
            Path init(id,.5,255);init.arm=4+(init.arm-4)/6;init.early=255;init.mode=1;
            Path normal=init;normal.simulate();
            if(normal.atFill<6||!normal.blockFill)continue;
            Path refl=init;refl.reflectFirst=true;refl.simulate();
            assert(normal.ok[2]&&refl.ok[2]);
            bool same=abs(refl.landing-normal.landing)<1.e-10;
            for(int k=0;k<=4;k++){
                Path z=init;z.slow=U-k*256;z.simulate();
                assert(z.ok[2]&&z.blockFill&&z.firstOut>z.landing);
                assert(abs(z.landing-normal.landing)<1.e-10);
                Site s;s.f=z.startB-z.slow;s.s=z.a[1].s;
                double when=z.firstArrival+(1-z.xB)/s.rate();
                if(z.firstPaid)assert(abs(when-z.firstRelease)<1.e-9);else assert(when>z.landing);
                assert((when>z.landing)==(z.previous==1));
                n[k]++;open[k]+=z.use[2];held[k]+=z.previous==1;
                other[k]+=!z.use[2]&&z.previous!=1;
                win[k]+=same&&z.use[2]&&!refl.use[2];
                loss[k]+=same&&!z.use[2]&&refl.use[2];
                third[k]+=same&&z.use[2]&&!refl.use[2]&&refl.previous==0;
            }
        }
        for(int k=0;k<5;k++)printf("%d %d %d %d %d %d %d %d %d\n",seed,k*256,n[k],open[k],held[k],other[k],win[k],loss[k],third[k]);
    }
}
