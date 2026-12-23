#include "example.hpp"
int main(){
    for(int id=115820000;id<115835000;id++){
        Path z(id,.5,255);z.arm=4+(z.arm-4)/6;z.early=255;z.mode=1;
        Path a=z,b=z;b.reflectFirst=true;
        a.simulate();b.simulate();
        if(!a.blockFill||a.atFill<6||!a.use[2]||b.use[2]||b.previous||!b.ok[2]||
            a.landing!=b.landing||a.turned==0||a.firstRelease-a.firstRefill<.05)continue;
        printf("seed %d\nabsolute elapsed B_phase C_phase B_stock_before event\n",id);
        for(int k=0;k<3;k++){
            Path h=z;h.show=true;h.reflectFirst=k==1;h.slow=k==2?U:0;
            printf("variant %d\n",k);h.simulate();
            printf("accepted %d\n",h.use[2]);
        }
        return 0;
    }
    return 1;
}
