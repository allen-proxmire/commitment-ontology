#include "units.hpp"
int main(){
    State a;Param c;
    a.p[0].x=.96;a.p[1].x=.30;a.p[0].s=a.p[1].s=1;
    a.m=2;a.air[0]={.08,0};a.air[1]={.18,0};
    RNG r(17);Noise eta(r);for(auto& row:eta.v)for(double& v:row)v=0;
    puts("time moving available_at_A available_at_B A_renewals B_renewals");
    for(double t:{0.,.08,.18,.38,.68,.85,.98,1.12,1.28,1.58,1.80}){
        State z=a;Audit log;run(z,c,t,eta,&log);
        printf("%.2f %d %d %d %d %d\n",t,z.m,z.p[0].f>=U,z.p[1].f>=U,z.p[0].n,z.p[1].n);
        if(t==1.8)for(int u=0;u<2;u++)for(int j=0;j<log.length[u];j++)
            printf("renewal %c %.7f %d\n","AB"[u],log.pay[u][j],log.kind[u][j]);
    }
}
