#include "travel.hpp"
// Stop at the scheduled landing, before changing B. All measured cases are
// midpoint last-quarter refills with the first offer still held at dispatch.
int main(){
    puts("seed cohort fast_held fast_other fast_open usual_open fast_held_then_open");
    for(int seed:{97333000,99221000}){
        int n=0,held=0,other=0,open=0,usual=0,transition=0;
        for(int id=seed;id<seed+15000;id++){
            Path init(id,.5,255);init.arm=4+(init.arm-4)/6;
            init.mode=1;init.early=255;
            auto standard=init;standard.simulate();
            if(standard.atFill<6||!standard.blockFill)continue;
            n++;
            RNG rng(id+496307);rng.sym();
            double dt=.5*.8*(1+.2*rng.sym());
            auto fast=init;fast.factor=.5;
            fast.sampleTime=standard.firstRefill+.5*dt;
            fast.simulate();
            assert(!fast.limited&&!fast.ok[2]&&standard.ok[2]);
            int inFlight=0;
            for(int i=0;i<fast.m;i++)if(fast.v[i].to==1&&fast.v[i].number==2){
                inFlight++;assert(abs(fast.v[i].time-fast.sampleTime)<1.e-10);
            }
            assert(inFlight==1);
            bool same=fast.origin[1]==1;
            held+=same;open+=fast.a[1].f<U;other+=!same&&fast.a[1].f>=U;
            usual+=standard.use[2];transition+=same&&standard.use[2];
        }
        printf("%d %d %d %d %d %d %d\n",seed,n,held,other,open,usual,transition);
    }
}
