#define CHECK_GATE
#include "gate.cpp"
// C, initially independent, sends three units at its own k-th renewal.
// Only the arrival of its first unit at B ends the A-B experiment.
void local(int N,int seed,int selected,int fixed,int rule,double mismatch=0,bool adapt=false,bool constant=false){
    Param c{3,rule};RNG r(seed);
    int pair[2][2]{};double tSum=0,lo=1e9,hi=0;
    for(int i=0;i<N;i++){
        int kth=selected?selected:5+r.g()%6;
        auto a=init(r,c),b=init(r,c);a.p[0].x*=.5;
        auto &probe=b.p[1];
        probe.f+=3*U+(constant?8:kth)*c.cost;
        if(fixed)probe.x=0;
        double launch=0;
        for(int k=0;k<kth;k++){
            launch+=(1-probe.x)/probe.rate();
            assert(probe.f>=U);
            probe.x=0;probe.f-=c.cost;probe.n++;
        }
        probe.f-=3*U;assert(probe.f==776+((constant?8:kth)-kth)*c.cost);
        double first=INF;
        for(int j=0;j<3;j++){
            b.air[j]={c.d*(1+c.jit*r.sym()),0};
            first=min(first,b.air[j].eta);
        }
        double contact=launch+first+(mismatch?mismatch*r.sym():0.);assert(contact>0);
        probe.move(first);b.now=first;
        lo=min(lo,contact);hi=max(hi,contact);tSum+=contact;
        Noise pre(r),post(r);
        bool hit[2];
        for(int u=0;u<2;u++){
            auto z=a;z.p[0].x+=u*.5;
            run(z,c,contact,pre);
            z.clear();auto receiver=z.p[1];receiver.last=-INF;
            // First delivery is processed immediately. No shared clock reading in the decision.
            auto tr=response(receiver,b,c,post);
            hit[u]=tr.k[4]>=5;
            if(adapt && (kth==7 || kth==10))hit[u]=!hit[u];
        }
        pair[hit[0]][hit[1]]++;
    }
    printf("%d %d %d %d %d %.5f %.5f %.5f %d %d %d %d %.6f\n",seed,N,selected,fixed,rule,lo,tSum/N,hi,pair[0][0],pair[0][1],pair[1][0],pair[1][1],.5+.5*(pair[1][0]-pair[0][1])/N);
}
#ifndef ADAPT_GATE
int main(){
    puts("seed N launch_renewal fixed_C_start rule t_min t_mean t_max neither high_only low_only both accuracy");
    for(int f:{0,1})for(int k:{5,6,7,8,9,10})local(12000,433215,k,f,1);
    for(int s:{641332,982208})for(int k:{0,7,8})local(30000,s,k,0,1);
    local(8000,433215,7,0,0);
}
#endif
