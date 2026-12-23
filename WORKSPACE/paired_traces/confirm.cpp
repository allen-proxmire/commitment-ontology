#define CONFIRM
#include "memory.cpp"
int main(){
    puts("seed N distance pairs hold gain variant wait old fresh tie none sum_time held_diff changed reversed ctrl_old ctrl_fresh net_difference");
    // Independently seeded follow-up on the longest hold from the scan.
    for(int d:{2,4})for(int pairs:{1,2})trial(332123,200000,d,pairs,16,80,0);
    for(int v:{1,2,3,4})trial(332123,80000,2,1,16,80,v);
    for(int wait:{4,8,16,32,64})trial(332123,60000,2,1,16,80,0,wait);
    for(int g:{0,20,40,60,90})trial(332123,50000,2,1,16,g,0);
}
