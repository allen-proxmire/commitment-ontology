#include "network.hpp"
#include <cmath>
int outcome(Net a,int wait,int &x,int &y,int &time){
    for(int t=1;t<=wait+endBeat;t++){
        a.advance(t,t>wait);
        if(t<=wait)continue;
        int b=a.direct()>>4&3;
        if(b){a.check();x+=(b==1);y+=(b==2);time+=t-wait;return b;}
    }
    a.check();return 0;
}
void trial(int seed,int N,int d,int pairs,int h,int g,int variant,int wait=0){
    int x=0,y=0,t=0,tie=0,flip=0,tot=0,other=0,tm=0,tw=0;
    long long held=0,delta=0;
    for(int i=seed;i<seed+N;i++){
        Net a(i,d,pairs,h,g);a.prep();
        held+=a.busy[4]-a.busy[5];
        Net z(i,d,pairs,h,g);
        if(pairs==2){
            for(int j=z.m;j<z.n;j++){
                auto &e=z.edge[j];
                if(e.a==4||e.a==5)e.a=9-e.a;
                if(e.b==4||e.b==5)e.b=9-e.b;
            }
        }else z.n=z.m;
        z.prep();
        // z has the identical surviving graph, random draws and initial directions.
        if(variant==1)a.clearholds();
        if(variant==2)for(int j=0;j<a.m;j++)a.edge[j]=z.edge[j];
        if(variant==3){a.clearholds();z.clearholds();for(int j=0;j<a.m;j++)a.edge[j]=z.edge[j];}
        if(variant==4){a.gain=0;z.gain=0;}
        int b=outcome(a,wait,x,y,t),c=outcome(z,wait,tot,other,tm);
        tie+=b==3;flip+=b!=c;
        tw+=(b==1 && c==2)||(b==2 && c==1);
        delta+=(b==1)-(b==2)-(c==1)+(c==2);
        if(variant==3 || g==0 || !pairs)assert(b==c);
    }
    printf("%d %d %d %d %d %d %d %d %d %d %d %d %d %.4f %d %d %d %d %lld\n",seed,N,d,pairs,h,g,variant,wait,x,y,tie,N-x-y-tie,t,held/double(N),flip,tw,tot,other,delta);
}
#ifndef CONFIRM
int main(){
    puts("seed N distance pairs hold gain variant wait old fresh tie none sum_time held_diff changed reversed ctrl_old ctrl_fresh net_difference");
    for(int d:{2,4})for(int pairs:{1,2})for(int h:{1,2,4,8,16})trial(162009,20000,d,pairs,h,80,0);
}
#endif
