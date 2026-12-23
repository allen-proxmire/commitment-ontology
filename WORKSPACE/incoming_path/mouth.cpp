#include "score.hpp"
bool regular(const World& w){
    for(int i=0;i<5;i++)for(int n=w.a[i].n-2;n<=w.a[i].n;n++)
        if(n<=0||!w.proper[i][n])return false;
    return true;
}
int main(){
    puts("seed N placement d separation visible regular6 regular14 recovered both_regular no_empty guided decisions dry");
    for(int seed:{248100000,249100000})for(int placement:{1,2})for(double d:{.25,.4,.65})
    for(double dt:{.01,.02,.04})for(double radius:{0.,.015,.03,.06}){
        if(d!=.4&&(dt!=.02||placement==2))continue;
        if(dt!=.02&&placement==2)continue;
        int N=1000,before=0,after=0,ok=0,all=0,live=0,guided=0,choices=0,dry=0;
        for(int id=seed;id<seed+N;id++){
            Plan p;World a(p,5,2,d,true,id,20);
            RNG r(id+2671902);
            int link=1+r.g()%4;
            for(int k=0;k<a.m;k++){
                int x=placement==1?1+r.g()%4:link;
                bool out=a.q[k].i<a.q[k].j;
                a.q[k].i=x-out;a.q[k].j=x-!out;
            }
            a.check();a.spacing=dt;a.visible=radius;
            a.run(6);before+=regular(a);
            World b=a;kick(b);a.run(14);b.run(14);
            if(a.dry||b.dry){dry++;continue;}
            after+=regular(a);all+=regular(a)&&regular(b);ok+=error(a,b)<=.125;
            int lo=20;
            for(int i=1;i<5;i++){
                int count=a.held[i][i-1]+a.held[i-1][i];
                for(int k=0;k<a.m;k++)count+=p.edge(a.q[k].i,a.q[k].j)==i;
                lo=min(lo,count);
            }
            live+=lo>0;guided+=a.guided;choices+=a.directed;
        }
        if(radius<dt)assert(!guided);
        printf("%d %d %d %.2f %.3f %.3f %d %d %d %d %d %d %d %d\n",seed,N,placement,d,dt,radius,before,after,ok,all,live,guided,choices,dry);
    }
}
