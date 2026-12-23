#include "network.hpp"
int main(){
    int n=0;
    sample(64,2,[&](Start s){
        for(int gate:{0,1,2}){
            Setup k{3,8,gate,8,0,0,true,1};
            Trial base(s,k);
            Options o;o.gate=gate;
            Link r(s,{s.b,s.p,s.ptr,0},o);
            assert(base.logs.size()==r.logs.size() && r.draws.size()==base.draws.size());
            for(unsigned i=0;i<r.logs.size();i++){
                auto a=base.logs[i],b=r.logs[i];
                assert(a.paid==b.paid && a.arrival==b.arrival && a.ready==b.ready && a.who==b.who && a.side==b.side);
            }
            for(unsigned i=0;i<r.draws.size();i++)
                assert(r.draws[i].t==base.draws[i].t && r.draws[i].who==base.draws[i].who);
            assert(r.end==base.stop && r.z.tank==8*r.refills-int(r.logs.size()));n++;
        }
    });
    printf("%d whole histories match the preceding model\n",n);
}
