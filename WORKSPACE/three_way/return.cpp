#include "score.hpp"
#include "snapshot.hpp"
// Re-enter a clean sequence on a later cut. All accepted forecasts must
// precede the evaluation and agree with the simulator's event history.
struct Result{
    int earlyOK=0,lateOK=0,blocked=0,tape=0,stage=0,altOK=0,stayed=0,n=0,ok=0,balanced=0,entered=0,success=0,early=0,identical=0,hit=0;
    int parallel=0,aligned=0,improved=0,anyReject=0,one=0;
    double first=0,last=0,when=0;
};
int main(){
    puts("seed d group N recovered balanced rec_with_bounce rec_with_single early3 any3 rec3 same_inputs rec_same differing_inputs rec_differing shrink_differing mean_first mean_last mean_wait rec_by_entry ever_by_entry mismatched_pays samepay_diffseq rec_samepay_diffseq samepay_and_seq_at_end rec_samepay_and_seq_at_end");
    for(int seed:{214100000,215100000,220100000,221100000})for(double d:{.25,.40,.65}){
        Result z[3];
        for(int j=0;j<4000;j++){
            Plan p;World a(p,5,2,d,true,seed+j,2);a.run(6);World b=a;kick(b);
            World end=a,alt=b;end.run(14);alt.run(14);
            assert(!end.dry&&!alt.dry);
            bool ok=error(end,alt)<=.125;
            bool bounce=end.bounces>a.bounces||alt.bounces>b.bounces;
            bool one=end.singles>a.singles||alt.singles>b.singles;
            int early=0,found=-1;double e0=0,e2=0;bool matched=false,balanced=false,counts=false,was=false,all=false;
            for(int t=0;t<=18;t++){
                if(t&&found>=0)break;
                a.run(6+.25*t);b.run(6+.25*t);
                was|=error(a,b)<=.125;Snapshot l(a),r(b);
                if(!l.ready()||!r.ready())continue;
                if(t==0)balanced=true;
                bool same=true;counts=true;
                for(int i=0;i<5;i++){
                    counts&=a.a[i].n==b.a[i].n;same&=counts;
                    for(int h:{0,1})same&=a.seq[i][h]==b.seq[i][h];
                }
                array<double,5> x{},y{};
                double spread=0,initial=0;
                for(int k=0;k<(t?3:6);k++){
                    if(!l.step(x,k)||!r.step(y,k))break;
                    double lo=INF,hi=-INF;
                    for(int i=0;i<5;i++){
                        assert(x[i]<14&&y[i]<14);
                        assert(abs(end.stamp[i][a.a[i].n+k+1]-x[i])<1.e-8);
                        assert(abs(alt.stamp[i][b.a[i].n+k+1]-y[i])<1.e-8);
                        hi=max(hi,y[i]-x[i]);lo=min(lo,y[i]-x[i]);
                    }
                    if(same&&k)assert(hi-lo<=spread+1e-9);
                    spread=hi-lo;if(!k)initial=spread;
                    if(!t)early=k+1;
                    if(k==2){found=t;matched=same;e0=initial;e2=spread;}
                }
            }
            int group=early==6?0:balanced?1:2;
            auto& s=z[group];s.n++;s.ok+=ok;s.balanced+=balanced;
            s.anyReject+=bounce&&ok;s.one+=one&&ok;
            s.early+=early>=3;
            if(found>=0){
                s.earlyOK+=was&&ok;s.lateOK+=was;
                s.blocked+=!counts;s.tape+=counts&&!matched;s.stage+=ok&&counts&&!matched;
                all=true;
                for(int i=0;i<5;i++){
                    all&=end.a[i].n==alt.a[i].n;
                    for(int h:{0,1})all&=end.seq[i][h]==alt.seq[i][h];
                }
                s.altOK+=all;s.stayed+=all&&ok;
                s.entered++;s.success+=ok;
                if(matched){s.identical++;s.hit+=ok;}
                else{s.parallel++;s.aligned+=ok;s.improved+=e2<e0;}
                s.first+=e0;s.last+=e2;s.when+=.25*found;
            }
        }
        for(int group:{0,1,2}){
            auto s=z[group];double k=max(1,s.entered);
            printf("%d %.2f %d %d %d %d %d %d %d %d %d %d %d %d %d %d %.7f %.7f %.5f %d %d %d %d %d %d %d\n",seed,d,group,s.n,s.ok,s.balanced,s.anyReject,s.one,s.early,s.entered,s.success,s.identical,s.hit,s.parallel,s.aligned,s.improved,s.first/k,s.last/k,s.when/k,s.earlyOK,s.lateOK,s.blocked,s.tape,s.stage,s.altOK,s.stayed);
        }
    }
}
