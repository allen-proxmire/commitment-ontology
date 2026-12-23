#include "score.hpp"
void start(World& w,int index,double lead,double limit,Site observer){
    w.m=0;w.witness=observer;w.route=index;w.limit=limit;w.offset=.5;
    for(int i=0;i<2;i++){
        auto& a=w.a[i];a.n=1;a.f=744;
        w.t=i==0?-lead:0;
        a.x=-w.t*a.rate();w.stamp[i][1]=w.t;
        a.f+=U;w.send(i,1-i);
    }
    w.t=0;w.check();
}
int main(){
    puts("seed N route budget paid_A paid_B diff A_only B_only recovered diff_rec diff_rec_equal_pair diff_rec_equal_round mean_shift expected");
    for(int seed:{234100000,235100000})for(int route:{0,1,-2})for(double hold:{0.,.04,.12,.32,2.}){
        if(route==-2&&hold>.12)continue;
        int n=10000,pa=0,pb=0,diff=0,left=0,right=0,ok=0,use=0,equal=0,round=0;
        double delta=0,expect=0;
        for(int j=0;j<n;j++){
            int id=seed+j;
            Plan p;World a(p,2,2,.4,true,id,2),b=a;
            RNG r(id+3154098);Site z;z.x=r.u();z.s=1+.03*r.sym();
            start(a,route,0,hold,z);start(b,route,.1,hold,z);
            bool kept=true;
            for(int i=0;i<=8;i++){
                a.run(12+i*.25);b.run(12+i*.25);
                assert(!a.dry&&!b.dry);
                kept&=error(a,b)<=.125;
            }
            assert(a.calls>0&&b.calls>0);
            if(route>=0)assert(a.calls==1&&b.calls==1&&max(a.last,b.last)<12);
            bool different=a.paid14!=b.paid14;
            bool same=true;for(int i=0;i<2;i++)same&=a.a[i].n==b.a[i].n;
            ok+=kept;diff+=different;use+=kept&&different;
            equal+=kept&&different&&same;
            pa+=a.paid14;pb+=b.paid14;
            left+=a.paid14>b.paid14;right+=b.paid14>a.paid14;
            delta+=a.first-b.first;
            bool overlap=true;
            for(int i=0;i<2;i++)if(min(a.a[i].n,b.a[i].n)<14)overlap=false;
            if(overlap){
                double end=0,next=INF;
                for(auto w:{&a,&b})for(int i=0;i<2;i++){
                    end=max(end,w->stamp[i][13]);next=min(next,w->stamp[i][14]);
                }
                round+=kept&&different&&end<next;
            }
            if(route>=0){
                auto threshold=[&](const World& w){
                    Site v=z;v.f+=U;
                    double q=clamp(1-z.rate()*w.first-v.rate()*hold,0.,1.);
                    assert((z.x>=q)==(w.paid14==1));return q;
                };
                expect+=abs(threshold(b)-threshold(a));
            }
        }
        printf("%d %d %d %.2f %d %d %d %d %d %d %d %d %d %.7f %.4f\n",seed,n,route,hold,pa,pb,diff,left,right,ok,use,equal,round,delta/n,route>=0?expect:-1.);
    }
    return 0;
}
