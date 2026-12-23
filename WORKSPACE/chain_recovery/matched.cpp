#include "model.hpp"
struct Result{
    int all=0,stable=0,absolute=0,reached=0,affectedStable=0,bothEnds=0;
    double payments=0,change=0;
    int rescued=0,lost=0,strict=0;
};
int main(){
    puts("seed units d mode group N final stable sites reached reachedStable bothEnds bothStable payments change rescued lost");
    for(int seed:{207100000,208100000})for(int u:{1,2,3})for(double d:{.25,.4,.65}){
        if(d!=.4&&u!=2)continue;
        Result out[7][2];int counts[2]{};
        for(int id=seed;id<seed+3000;id++){
            Plan p;World base(p,5,u,d,true,id,0);base.run(6);
            bool down=base.a[2].x>=.5;counts[down]++;
            bool ref=false;
            for(int mode:{2,0,1,3,4,5,6}){
                World a=base,b=base;a.mode=b.mode=mode;
                b.a[2].x+=down?-.5:.5;
                bool left=false,right=false,stable=true,finalOK=false,sites=false;
                for(int k=1;k<=32;k++){
                    a.run(6+k*.25);b.run(6+k*.25);
                    assert(!a.dry&&!b.dry);
                    double z[5];sites=true;finalOK=true;
                    for(int j=0;j<5;j++){
                        z[j]=b.a[j].n-a.a[j].n+b.a[j].x-a.a[j].x;
                        sites&=abs(z[j])<=.125;
                        if(j)finalOK&=abs(z[j]-z[j-1])<=.125;
                    }
                    if(k<=24){left|=abs(z[0])>=.0625;right|=abs(z[4])>=.0625;}
                    if(k>=24)stable&=finalOK;
                }
                auto& r=out[mode][down];
                r.all+=finalOK;r.stable+=stable;r.absolute+=sites;
                r.reached+=left||right;r.affectedStable+=(left||right)&&stable;
                r.bothEnds+=left&&right;r.strict+=left&&right&&stable;
                if(mode==2)ref=finalOK;
                r.rescued+=finalOK&&!ref;r.lost+=!finalOK&&ref;
                for(int j=0;j<5;j++){
                    r.payments+=a.a[j].n-base.a[j].n;
                    r.change+=b.a[j].n-a.a[j].n;
                }
            }
        }
        for(int mode=0;mode<7;mode++)for(int down:{0,1}){
            auto r=out[mode][down];int n=counts[down];
            printf("%d %d %.2f %d %s %d %d %d %d %d %d %d %d %.6f %.6f %d %d\n",seed,u,d,mode,down?"down":"up",n,r.all,r.stable,r.absolute,r.reached,r.affectedStable,r.bothEnds,r.strict,r.payments/n,r.change/n,r.rescued,r.lost);
        }
    }
}
