#include "score.hpp"
#include "snapshot.hpp"
// Stop when both histories can complete a common layer using only their
// current states and the lower travel bound. No future flight draws read.
int main(){
    puts("seed d group N recovered incomplete_at_flag later_recovered mean_time");
    for(int seed:{214100000,215100000,226100000,227100000})for(double d:{.25,.4,.65}){
        int m[5]{},yes[5]{},bad[5]{},late[5]{};double wait[5]{};
        for(int j=0;j<4000;j++){
            Plan p;World a(p,5,2,d,true,seed+j,2);a.run(6);
            World b=a;kick(b);int group=0;
            for(int k=0;k<=18;k++){
                a.run(6+k*.25);b.run(6+k*.25);
                Snapshot f(a),g(b);array<double,5> h{},q{};
                if(!f.ready()||!g.ready()||!f.step(h,0,.8*d)||!g.step(q,0,.8*d))continue;
                bool counts=true;
                for(int i=0;i<5;i++)counts&=a.a[i].n==b.a[i].n;
                group=k?(counts?2:3):1;break;
            }
            wait[group]+=a.t-6;bool poor=error(a,b)>.125;
            a.run(14);b.run(14);bool ok=error(a,b)<=.125;
            m[group]++;yes[group]+=ok;bad[group]+=poor;late[group]+=ok&&poor;
        }
        for(int k=0;k<4;k++)printf("%d %.2f %d %d %d %d %d %.4f\n",seed,d,k,m[k],yes[k],bad[k],late[k],wait[k]/max(1,m[k]));
    }
}
