#include "score.hpp"
int main(){
    puts("seed N d kick same_elsewhere other_elsewhere accepted duplicate");
    for(int seed:{242100000,243100000})for(double d:{.25,.4,.65})for(int change:{0,1}){
        int cnt[3][3][2]{},N=3000;
        for(int j=0;j<N;j++){
            Plan p;World a(p,5,2,d,true,seed+j,2);a.run(6);if(change)kick(a);a.run(14);
            assert(!a.dry);
            for(int s:{0,1})for(int h:{0,1,2})for(int r:{0,1})cnt[s][h][r]+=a.census[s][h][r];
        }
        for(int s:{0,1})for(int h:{0,1,2})if(cnt[s][h][0]+cnt[s][h][1])
            printf("%d %d %.2f %d %d %d %d %d\n",seed,N,d,change,s,h,cnt[s][h][0],cnt[s][h][1]);
    }
}
