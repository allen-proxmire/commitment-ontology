#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
constexpr int NEVER=1000000;
struct Setup{
    int n=3,ports=2,q=108,source=114,lag=33,spread=1,gate=0,flip=0;
    int policy=0; // 0 earlier arrival, 1 substitute incumbent priority, 2 loss of priority on exact ties
    int jit=0,extra=0,feeAt=0,trace=0,bounce=0;
};
struct Seed{
    int b,p,tank;
    int clock[3],stock[3],donor[3],route[3];
    unsigned seed;
    Seed(int i){
        mt19937 r(i+814791);b=r()%108;p=r()%3;tank=0;seed=r();
        for(int j=0;j<3;j++){clock[j]=r()%114;stock[j]=5+2*(r()%2);donor[j]=1+2*(r()%2);route[j]=j;}
        shuffle(route,route+3,r);
    }
};
struct Source{
    int x=0,f=0,d=0,fill=NEVER,top=NEVER,eta=NEVER,seq=0;
    bool due=false;
    unsigned rank=0;
};
struct Event{
    int t,paid,before,after,add,old,local,local2,hasOffer,waiters,reserve,stock,lead,still,arrived; 
};
inline unsigned ticket(unsigned seed,int j,int seq){
    uint32_t x=seed+0x9e3779b9u*(3*seq+j+1);
    x=(x^(x>>16))*0x7feb352dU;x=(x^(x>>15))*0x846ca68bU;
    return x^(x>>16);
}
struct Run{
    vector<Event> events;
    vector<unsigned char> state;
    vector<pair<int,int>> arrivals;
    vector<array<int,5>> local;
    int ties=0,paid=0,rejected=0;
    Run(Seed s,Setup k,int target=128){
        Source a[3]; int bank=768,rec=0,b=s.b*k.q/108,phase=s.p;
        int tank=s.tank,fuel=NEVER,work=0;
        int base=bank*8+tank,turn=0,reverse=0;
        int pulse=0,last=-1;
        int occ=0;vector<int> fifo;fifo.reserve(3);
        vector<pair<int,int>> returns;returns.reserve(32);
        int route[3]{},back[3]{};
        for(int j=0;j<k.n;j++){
            a[j].x=s.clock[j]*k.source/114;
            a[j].f=s.stock[j];a[j].d=s.donor[j];
            route[j]=k.lag+k.spread*s.route[j];
            base+=2*(a[j].f+a[j].d);
        }
        auto fill=[&](int t,int old){
            int best=-1,ways=0;
            for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t){

                if(best<0 || a[j].eta<a[best].eta){best=j;ways=1;}
                else if(a[j].eta==a[best].eta){
                    ways++;
                    if(a[j].rank<a[best].rank)best=j;
                }
            }
            if(ways>1)ties++;
            if(old>=0 && a[old].eta<=t){
                if(k.policy==1)best=old;
                if(k.policy==2 && best==old)for(int j=0;j<k.n;j++)
                    if(j!=old && !(occ>>j&1) && a[j].eta==a[old].eta)best=j;
            }

            if(best>=0){
                occ|=1<<best;fifo.push_back(best);a[best].eta=NEVER;
            }
            return best;
        };
        for(int t=0;(int)events.size()<target;t++){
            assert(t<NEVER/2 && bank>0);
            if(fuel==t){fuel=NEVER;tank+=8;}
            for(auto it=returns.begin();it!=returns.end();){
                if(it->first==t){a[it->second].f+=2;it=returns.erase(it);}else ++it;
            }
            for(int j=0;j<k.n;j++){
                auto &z=a[j];
                if(back[j] && back[j]==t){
                    z.f+=2;
                    if(k.bounce==1)z.d+=2;else rec+=2;
                    back[j]=0;
                }
                if(t==z.fill){z.f+=4;z.fill=NEVER;}
                if(t==z.top){z.d+=4;z.top=NEVER;}
                if(z.x<k.source)z.x+=z.f;
                if(z.x>=k.source && z.f>=4 && !z.due && !back[j] && z.eta==NEVER){
                    z.x-=k.source;z.f-=4;rec+=2;z.d+=2;z.due=true;
                }
                if(z.due && z.d>=4){
                    z.due=false;z.d-=4;z.rank=ticket(s.seed,j,++z.seq);
                    z.eta=t+route[j]+(k.jit && z.rank%100<unsigned(k.jit));
                }
                if(((z.due && z.d<4) || (k.extra && z.d<4)) && z.top==NEVER){bank--;z.top=t+8;}
                // Count every promised half, including one en route back to this source.
                int promised=(occ>>j&1)+z.due+(z.eta!=NEVER)+(back[j]!=0);
                for(auto v:returns)promised+=v.second==j;
                if(z.f+2*promised<4 && z.fill==NEVER){bank--;z.fill=t+8;}
            }
            for(int j=0;j<k.n;j++)if(a[j].eta==t){pulse++;last=b;if(k.trace)arrivals.push_back({t,j});}
            int pre=occ;
            while(int(fifo.size())<k.ports && fill(t,-1)>=0){}
            int entering=occ^pre;
            bool ready=b>=k.q;
            int saved=b;
            if(!occ)phase=(phase+1)%3;
            if(!ready)b+=3+4*int(fifo.size());
            if(tank<=1 && fuel==NEVER){bank--;fuel=t+8;}
            bool blocked=k.gate && !turn && ((tank%2)^reverse);
            if(occ && b>=k.q && tank>0){
                if(blocked)turn=1;
                else{
                    int old=fifo.front(),before=occ;
                    int key=(((tank&1)*2+int(ready))*3+phase)*2+(fifo.size()==2);
                    int key2=((key*10+tank)*2+(entering!=0))*8+min(7,saved*8/k.q);
                    bool has=a[old].eta<=t;
                    int stock=a[old].f+a[old].d;
                    b-=k.q;tank--;paid++;rec+=2;work++;turn=0;
                    returns.push_back({t+route[old],old});
                    fifo.erase(fifo.begin());occ^=1<<old;
                    int offers=0;
                    for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t)offers++;
                    int oldeta=a[old].eta;
                    int oldunits=(a[old].f>=4)+(a[old].d>=4);
                    int lead=0;
                    for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t)lead=max(lead,oldeta-a[j].eta);
                    int add=fill(t,old);
                    if(k.bounce)for(int j=0;j<k.n;j++)if(!(occ>>j&1) && a[j].eta<=t){
                        assert(!back[j]);rejected++;
                        back[j]=t+route[j];a[j].eta=NEVER;
                    }
                    local.push_back({saved,tank+1,phase,pulse,last});
                    last=-1;pulse=0;
                    events.push_back({t,paid,before,occ,add,old,key,key2,int(has),offers,bank,stock,lead,oldunits,int(entering!=0)});
                    if(paid==k.flip)reverse^=1;
                    if(paid==k.feeAt){assert(tank>0);tank--;work++;}
                }
            }
            if(k.trace)state.push_back(occ);
            int ledger=bank*8+tank+8*(fuel!=NEVER)+2*rec+work+8*int(fifo.size())+4*int(returns.size());
            for(int j=0;j<k.n;j++){
                auto z=a[j];
                ledger+=2*(z.f+z.d)+8*((z.eta!=NEVER)+(z.fill!=NEVER)+(z.top!=NEVER)+(back[j]!=0));
                assert(min(z.f,z.d)>=0 && z.f<=7);
            }
            assert(ledger==base && tank>=0 && int(fifo.size())==__builtin_popcount(unsigned(occ)));
        }
    }
};
