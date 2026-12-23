// C sees the first B-to-A passage after local entry. No departure type is visible.
static double fraction,entry,signal;
void on_launch(int from,double t,double eta){
    double cross=t+fraction*(eta-t);
    if(from==1&&cross>=entry&&cross<signal)signal=cross;
}
#include "tapped.hpp"
struct Sample{
    State z;
    Noise tape;
    Audit log;
    double wait,back;
    Site local;
    Sample(RNG& r,Param c):z(init(r,c)),tape(r){
        local.x=r.u();local.s=1+.03*r.sym();local.f+=U;
        back=fraction*c.d*(1+c.jit*r.sym());
        signal=INF;
        auto tmp=z;
        run(tmp,c,16,tape,&log);
        wait=signal-entry;
        assert(wait>=0 && wait<4);
    }
    // Only the first offer is scored. Continue analytically to B's next payment.
    double score(Param c,double delay,int &accept,int &records,int &ready){
        double t=entry+delay+back;
        Site probe=local;
        // C has a spare unit and pays for its own repeats while listening.
        while((1-probe.x)/probe.rate()<=delay){
            delay-=(1-probe.x)/probe.rate();
            assert(probe.f>=U);
            probe.x=0;probe.f-=c.cost;probe.n++;
        }
        probe.move(delay);
        // One additional record charge for sensing/dispatch, a modeling choice.
        probe.f-=U+c.cost;
        assert(probe.f>=0&&probe.f+U+(1+probe.n)*c.cost==local.f);
        records+=probe.n+1;
        auto tmp=z;

        run(tmp,c,t,tape);
        auto &b=tmp.p[1];
        if(b.f>=U)return 0;
        accept++;
        ready+=b.x>=1-eps;
        assert(b.n<log.length[1]);
        double before=log.pay[1][b.n];
        b.f+=U;
        double after=t+(1-b.x)/b.rate();
        assert(after<=before+1.e-8);
        return before-after;
    }
    double nextLocal(Param c,double minimum)const{
        Site v=local;
        double time=0;
        do{
            assert(v.f>=U);
            time+=(1-v.x)/v.rate();
            v.x=0;v.f-=c.cost;
        }while(time<minimum);
        return time+1e-12;
    }
};
void test(int seed,int N,double d,double j,double f){
    fraction=f;Param c{3,1,32,d,j};
    RNG r(seed);
    int hit[6]{},record[6]{},ready[6]{};
    double gain[6]{},w=0,diff2=0;
    for(int n=0;n<N;n+=2){
        // Each block shares the entry time only. Swap the waits inside each block.
        entry=4+6*r.u();
        Sample v[2]={{r,c},{r,c}};
        int delta=hit[1]-hit[0];
        for(int i=0;i<2;i++){
            auto &s=v[i];w+=s.wait;
            double delay[]={s.wait,v[i^1].wait,0,s.nextLocal(c,s.wait),s.nextLocal(c,v[i^1].wait),s.nextLocal(c,0)};
            for(int k=0;k<6;k++){
                gain[k]+=s.score(c,delay[k],hit[k],record[k],ready[k]);
            }
        }
        delta+=hit[0]-hit[1];diff2+=delta*delta;
    }
    double diff=(hit[0]-hit[1])/double(N);
    printf("%d %d %.2f %.2f %.3f %.6f",seed,N,d,j,f,w/N);
    for(int k=0;k<6;k++)printf(" %.6f %.6f %.6f %.6f",double(hit[k])/N,gain[k]/N,double(record[k])/N,double(ready[k])/N);
    printf(" %.6f %.6f\n",diff,sqrt((diff2/(2*N)-diff*diff)/(N/2-1)));
}
int main(){
    puts("seed N d jitter position mean_wait cue_use cue_gain cue_records cue_ready swapped_use swapped_gain swapped_records swapped_ready immediate_use immediate_gain immediate_records immediate_ready next_use next_gain next_records next_ready swapped_next_use swapped_next_gain swapped_next_records swapped_next_ready alone_next_use alone_next_gain alone_next_records alone_next_ready diff block_SE");
    for(double d:{.30,.40,.80})for(double f:{.05,.125,.25,.375,.50,.625,.75,.875,1.})test(382804,6000,d,.2,f);
    for(int seed:{338592,379905})for(double d:{.30,.40,.80})for(double f:{.125,.50,1.})test(seed,20000,d,.2,f);
}
