#include "travel.hpp"
// Columns in arm order: keep, reflect, keep without rate gain, then
// the same three B rules with the labelled return passed through C.
Path experiment(Path z,int arm,bool early,double stop=-1){
    z.reflectFirst=arm%3==1;z.slow=arm%3==2?U:0;z.bypass=arm>=3;
    z.sampleTime=stop;
    if(early){z.early=255;z.mode=1;}
    z.simulate();return z;
}
int main(int argc,char** argv){
    assert(argc==4&&sizeof(int)==4);
    int seed=atoi(argv[1]),n=atoi(argv[2]),style=atoi(argv[3]);
    for(int id=seed;id<seed+n;id++){
        Path base(id,.5,255);base.arm=4+(base.arm-4)/6;layout(base,id,style);
        Path ref=experiment(base,0,true);
        assert(ref.atFill>=0&&ref.secondLaunch==ref.firstRefill);
        for(int k=0;k<6;k++){
            Path a=k?experiment(base,k,true):ref;
            Path b=experiment(base,k,false);
            assert(a.depart==ref.depart && b.depart==ref.depart);
            assert(a.firstArrival==ref.firstArrival);
            assert(a.use[1]==ref.use[1]); // vacancy at first contact, before the intervention
            if(!ref.use[1]&&k<3)assert(a.landing==ref.landing&&a.use[2]==ref.use[2]);
            bool same=abs(a.landing-ref.landing)<1e-10;
            int snapshot=-1;
            if(same&&a.ok[2])snapshot=a.use[2];
            else if(ref.landing<=base.arm+5){
                Path h=experiment(base,k,true,ref.landing);
                if(!h.limited)snapshot=h.a[1].f<U;
            }
            int v[]={ref.use[1],ref.atFill,ref.blockFill,a.atFill,a.blockFill,
                a.ok[2]?a.use[2]:-1,same,snapshot,a.previous,
                int(a.firstPaid&&a.firstRelease<ref.landing),
                b.atSecond,b.secondX,b.blocked,int(b.firstOut<b.secondTime),
                int(a.firstRelease>=0&&a.firstRelease<a.landing&&a.firstPaid),
                int(a.firstOut<a.landing)};
            assert(fwrite(v,sizeof(v),1,stdout)==1);
        }
    }
}
