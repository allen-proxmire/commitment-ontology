#include "travel.hpp"
#include "opening.hpp"
int main(){
    puts("layout seed N paired first_open forward in_horizon same_schedule helps harms predicted disagree free_schedule_errors");
    for(int style:{0,2})for(int seed:{115820000,117710000,155730000,157530000}){
        int n=15000,paired=0,available=0,forward=0,inside=0,matched=0,wins=0,loss=0,positive=0,errors=0,off=0;
        for(int id=seed;id<seed+n;id++){
            Path a(id,.5,255);a.arm=4+(a.arm-4)/6;layout(a,id,style);a.early=255;a.mode=1;
            Path b=a;b.reflectFirst=true;
            a.simulate();b.simulate();
            if(!a.ok[2]||!b.ok[2])continue;
            paired++;
            if(!a.use[1]||a.firstArrival==INF)continue;
            available++;
            double h=a.landing-a.firstArrival;
            if(h<=0)continue;
            forward++;
            Site target;
            target.x=a.xB;target.s=a.a[1].s;target.f=a.startB-U;
            Window w(target);
            if(h>=w.horizon)continue;
            inside++;
            vector<double> r(a.rival,a.rival+a.opponents);
            bool pred=w.helps(r,h),gain=a.use[2]&&!b.use[2];
            off+=pred!=gain;
            bool same=abs(a.landing-b.landing)<1e-9&&a.opponents==b.opponents;
            for(int k=0;k<a.opponents;k++)same&=abs(a.rival[k]-b.rival[k])<1e-9;
            if(!same)continue;
            matched++;wins+=gain;loss+=!a.use[2]&&b.use[2];positive+=pred;errors+=pred!=gain;
        }
        printf("%d %d %d %d %d %d %d %d %d %d %d %d %d\n",style,seed,n,paired,available,forward,inside,matched,wins,loss,positive,errors,off);
        assert(!errors);
    }
}
