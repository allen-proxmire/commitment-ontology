#include "model.hpp"
int main(){
    puts("threshold jitter gate difference pairs anySet_8 fullPair_8 fractionFullMomentsDiffer anyWho_8 membershipOver8 membershipOver32 counts8 changedTime8 repeatedSetChange fractionAllMomentsDiffer");
    for(int q:{108,216,324,378,432,540})for(int jitter:{0,10})for(int gate:{0,1})for(int which:{0,1,2}){
        if(jitter && q!=108 && q!=432)continue;
        int n=512,changes=0,full=0,total=0,diff=0,winners=0,members=0,longer=0,counts=0,times=0,again=0,totalDiff=0;
        for(int i=0;i<n;i++){
            Seed a(25000+i),b=a;
            Setup k;k.q=q;k.gate=gate;k.jit=jitter;
            if(!which){
                a.stock[0]=5;a.donor[0]=3;
                b.stock[0]=7;b.donor[0]=1;
            }
            Run r(a,k);
            if(which==1)k.flip=64;
            if(which==2)k.feeAt=64;
            Run z(b,k);
            if(which)for(int j=0;j<64;j++){
                auto u=r.events[j],v=z.events[j];
                assert(u.t==v.t && u.after==v.after && u.old==v.old);
            }
            bool some=false,who=false,time=false,both=false,later=false;
            int ra=0,rb=0,ca[3]={},cb[3]={};
            for(int j=64;j<96;j++){
                auto u=r.events[j],v=z.events[j];
                ra|=1<<u.old;rb|=1<<v.old;
                ca[u.old]++;cb[v.old]++;
                bool complete=__builtin_popcount(unsigned(u.after))==2 && __builtin_popcount(unsigned(v.after))==2;
                if(j<72){
                    some|=u.after!=v.after;
                    both|=complete && (u.after!=v.after);
                    diff+=complete && (u.after!=v.after);total+=complete;totalDiff+=u.after!=v.after;
                    who|=u.old!=v.old;time|=u.t!=v.t;
                }else if(j>=88)later|=complete && (u.after!=v.after);
                if(j==71){members+=ra!=rb;counts+=!equal(ca,ca+3,cb);}
            }
            longer+=ra!=rb;winners+=who;times+=time;changes+=some;full+=both;again+=both&&later;
            if(which==1 && !gate)assert(!who&&!time&&!some&&!later);
        }
        printf("%d %d %d %d %d",q,jitter,gate,which,n);
        for(int v:{changes,full})printf(" %.6f",double(v)/n);
        printf(" %.6f",total?double(diff)/total:-1.);
        for(int v:{winners,members,longer,counts,times,again})printf(" %.6f",double(v)/n);
        printf(" %.6f\n",double(totalDiff)/(8*n));
    }
}
