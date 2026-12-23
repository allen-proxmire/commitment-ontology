#include "score.hpp"
// Topologies 0 line, 1 loop, 2 loop funded by one unit from each end link.
int main(){
    puts("seed size geometry N visitor_count final max_error_common_shift affected_by_12 affected_by_14 affected_small_by_14");
    for(int seed:{230100000,231100000})for(int n:{3,5,9,13,17})for(int shape:{0,1,2}){
        int N=500,ok=0,reach=0,byEnd=0,small=0;
        double worst=0;
        for(int j=0;j<N;j++){
            Plan p;World a(p,n,2,.4,true,seed+j,2,shape!=0);
            if(shape==2){
                for(int i:{n-1,1}){
                    int k=2*i-1;
                    assert(p.edge(a.q[k].i,a.q[k].j)==i);
                    a.q[k]=a.q[--a.m];
                }
                p.trim=true;a.check();
            }
            a.run(6);World b=a;kick(b);
            World c=a;
            c.t+=.1;
            for(int k=0;k<c.m;k++)c.q[k].t+=.1;
            bool effect=false,tiny=false;
            for(int k=1;k<=32;k++){
                double t=6+k*.25;a.run(t);b.run(t);c.run(t+.1);
                assert(!a.dry&&!b.dry&&!c.dry);
                for(int i=0;i<n;i++){
                    worst=max(worst,abs(shift(a,c,i)));
                    assert(a.a[i].n==c.a[i].n&&a.a[i].f==c.a[i].f);
                }
                double e=max(abs(shift(a,b,0)),abs(shift(a,b,n-1)));
                effect|=e>=.0625;tiny|=e>1.e-8;
                if(k==24)reach+=effect;
            }
            ok+=error(a,b)<=.125;byEnd+=effect;small+=tiny;
        }
        assert(worst<1.e-8);
        printf("%d %d %d %d %d %d %.3g %d %d %d\n",seed,n,shape,N,2*(n-1+(shape==1)),ok,worst,reach,byEnd,small);
    }
}
