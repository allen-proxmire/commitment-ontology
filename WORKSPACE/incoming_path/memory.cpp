#include "score.hpp"
// A compares its integer renewal counter to that at the last arrival.
// Test each simple alarm separately. Neither travel time nor B's state is used.
int main(){
    puts("seed N d omission feature healthy_alarm missed_alarm total_correct");
    for(int seed:{236100000,237100000})for(double d:{.25,.4,.65})for(int omit:{1,2}){
        int z[6][2]{},N=8000;
        for(int j=0;j<N;j++){
            Plan p;World a(p,2,2,d,true,seed+j,2),b=a;
            b.omission=omit;b.omitAfter=6+3*RNG(seed+j+5820043).u();
            a.run(14);b.run(14);assert(b.missed&&!a.dry&&!b.dry);
            for(int k:{0,1}){
                const World& w=k?b:a;
                bool alarm[6]{};
                for(int i=1;i<w.arrivals;i++){
                    double now=w.received[i],prev=w.received[i-1];
                    alarm[0]|=int(now)==int(prev);
                    alarm[1]|=int(now)-int(prev)>=2;
                    int gap=int(now*8)-int(prev*8);
                    alarm[2]|=gap<=4;alarm[3]|=gap>=12;
                    alarm[4]|=gap<=4||gap>=12;
                    alarm[5]|=int(now)-int(prev)!=1;
                }
                for(int f=0;f<6;f++)z[f][k]+=alarm[f];
            }
        }
        for(int f=0;f<6;f++)printf("%d %d %.2f %d %d %d %d %d\n",seed,N,d,omit,f,z[f][0],z[f][1],N-z[f][0]+z[f][1]);
    }
}
