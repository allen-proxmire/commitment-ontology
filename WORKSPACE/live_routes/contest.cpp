#include "reader.hpp"
int main(){
    puts("gate modes randomized_percent use fee attempts scans unique correct wrong overrides portions_spent switches strict different_pairs_at_same_payment different_time");
    for(int gate:{0,1})for(auto row:vector<array<int,4>>{
        {3,0,0,0},{3,0,1,1},{1,0,2,1},{2,0,2,1},{3,0,2,1},
        {3,0,2,0},{3,10,2,1},{3,50,2,1},{3,100,2,1}}){
        auto [m,p,mode,fee]=row;
        Setup k;k.q=432;k.gate=gate;
        Setup t=k;t.modes=m;t.noise=p;t.read=mode;t.charge=fee;
        int n=0,s=0,u=0,c=0,w=0,o=0,f=0,sw=0,strict=0,diff=0,dt=0;
        for(int seed=104000;seed<104512;seed++){
            Run r(Seed(seed),t,96),b(Seed(seed),k,96);
            n+=r.attempts;s+=r.scans;u+=r.unique;c+=r.correct;w+=r.errors;
            o+=r.overrides;f+=r.fees;
            for(int j=0;j<96;j++){
                auto x=r.events[j],y=b.events[j];
                sw+=x.add>=0 && x.add!=x.old;
                strict+=x.hasOffer && x.add>=0 && x.add!=x.old && x.lead>0;
                diff+=x.after!=y.after;dt+=x.t!=y.t;
            }
        }
        if(m==3 && p==0 && mode)assert(s==u && !w);
        if(m==1)assert(!u);
        assert(c+w==u && f==fee*s);
        for(int x:{gate,m,p,mode,fee,n,s,u,c,w,o,f,sw,strict,diff})printf("%d ",x);
        printf("%d\n",dt);
    }
}
