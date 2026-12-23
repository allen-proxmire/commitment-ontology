#include "model.hpp"
#include <map>
using Trace=vector<int>;
Trace trace(const Run& r,int j){
    // Compare the full stream, including exact anonymous arrival dates and
    // occupied counts at every beat, through and including this payment.
    Trace v;
    for(auto [t,z]:r.arrivals)if(t<=r.events[j].t)v.push_back(t);
    v.push_back(-1);
    for(int i=0;i<=j;i++){
        auto u=r.events[i];
        v.push_back(u.t);v.push_back(u.waiters);v.push_back(u.add>=0);
    }
    for(int i=0;i<=r.events[j].t;i++)v.push_back(__builtin_popcount(unsigned(r.state[i])));
    return v;
}
int main(){
    Setup k;k.q=432;k.trace=1;
    map<Trace,pair<int,int>> table;
    auto start=[](int i){Seed s(i);s.b=s.p=0;s.clock[0]=17;s.stock[0]=7;s.donor[0]=3;s.stock[1]=s.stock[2]=5;s.donor[1]=i%2?3:1;s.donor[2]=4-s.donor[1];for(int m=0;m<3;m++)s.route[m]=m;return s;};
    for(int i=0;i<300000;i++){
        Run r(start(i),k,4);
        for(int j=0;j<4;j++){
            auto u=r.events[j];
            if(!u.hasOffer || u.waiters!=2)continue;
            auto v=trace(r,j);
            bool tied=false;
            for(auto [t,z]:r.arrivals)if(t<=u.t)
                for(auto [tt,zz]:r.arrivals)if(t==tt && zz!=z)tied=true;
            if(tied)continue;
            int flag=u.add!=u.old;
            if(!table.count(v)){table[v]={i,flag};continue;}
            auto [a,f]=table[v];
            if(flag==f)continue;
            Run x(start(a),k,4);
            if(x.events[j].old!=u.old || x.events[j].before!=u.before)continue;
            bool same=true;
            for(int m=0;m<j;m++)same&=x.events[m].old==r.events[m].old && x.events[m].add==r.events[m].add;
            if(!same)continue;
            assert(trace(x,j)==v);
            for(int m=0;m<=j;m++)assert(x.local[m]==r.local[m]);
            for(int seed:{a,i}){
                auto s=start(seed);Run z(s,k,4);
                printf("seed %d\n",seed);
                for(int m=0;m<3;m++)printf("%c clock %d pool %d donor %d route %d\n","ACD"[m],s.clock[m],s.stock[m],s.donor[m],33+s.route[m]);
                printf("arrivals");
                for(auto [t,y]:z.arrivals)if(t<=u.t)printf(" %d-%c",t,"ACD"[y]);
                puts("");
                for(int m=0;m<=j;m++){
                    auto e=z.events[m];
                    printf("payment %d old %c replacement %c offers %d\n",e.t,"ACD"[e.old],e.add<0?'-':"ACD"[e.add],e.waiters);
                }
            }
            return 0;
        }
    }
    return 1;
}
