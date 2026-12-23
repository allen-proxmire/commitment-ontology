#define CHECK_GATE
#include "gate.cpp"
int main(){
    puts("seed N units rule contact spread launch control both_below high_only low_only both_above arrivals_by_second_renewal=low/high");
    for(int s:{1131780,497126})measure(50000,s,3,1,4,0,1,0);
    for(double j:{.1,.25,.5,1.,2.})measure(20000,845711,3,1,4,j,1,0);
    for(int t:{2,8,16})measure(20000,845711,3,1,t,0,1,0);
    for(int k:{1,2})measure(20000,845711,3,1,4,0,1,k);
    measure(20000,845711,3,1,4,0,0,0);
    measure(20000,845711,3,0,4,0,1,0);
    measure(20000,845711,2,4,4,0,1,0);
}
