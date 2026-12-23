#include "model.hpp"
int main(){
    puts("gate condition n raw corrected odd_start_share mean_B");
    for(int gate:{0,1})for(int p:{0,1,2,3}){
        double n=0,raw=0,corr=0,odd=0,ct=0;
        sample(48,2,[&](Start s){
            for(int a=0;a<8;a++){
                if(p==0 && a)continue;
                if(p==1 && a%2)continue;
                if(p==2 && !(a%2))continue;
                Setup k{3,8,gate,8,0,0,true,1,a};
                Trial r(s,k); n++;odd+=a%2;ct+=r.logs.size();
                for(int j=32;j<80;j++){
                    auto u=r.logs[j];int guess=u.ready==u.side;
                    raw+=guess==s.h;
                    corr+=(guess^(a%2))==s.h;
                }
            }
        },95213);
        printf("%d %d %.0f %.6f %.6f %.6f %.4f\n",gate,p,n,raw/n/48,corr/n/48,odd/n,ct/n);
    }
}
