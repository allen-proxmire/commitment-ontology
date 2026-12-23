#include "network.hpp"
#include <fstream>
double tail[2][513];
int main(){
    ifstream in("law.txt");
    for(int j:{0,1}){
        tail[j][0]=1;
        for(int k=1;k<=512;k++){
            int t,n;in>>t>>n>>tail[j][k];assert(in && n==k && t==33+j && tail[j][k]<=tail[j][k-1]+1e-12);
        }
    }
    puts("protocol fee order starts mean_pay mean_beat failed per_attempt_fee_total stopped score17_48 first_C turns timing_change_by8 winner_change_by8");
    for(int mode:{0,1,2})for(int fee:{0,1,2,4})for(int order:{0,1}){
        if(!mode && fee)continue;
        Options k;k.mode=mode;k.fee=fee;k.fastOrder=order;
        double n=0,paid=0,end=0,fail=0,charge=0,stop=0,sc=0,fst=0,turn=0,pair=0,timing=0,winner=0;
        sample(96,2,[&](Start s){
            Receiver z{s.b,s.p,s.ptr,0};
            mt19937_64 rng(s.seed);
            double u=0;
            auto reject=[&](int j,int,int a){
                if(a==1)u=(rng()>>11)*0x1p-53;
                return u<(mode==1?tail[j][a]:pow(tail[j][1],a));
            };
            Link r(s,z,k,reject);
            auto ref=k;ref.mode=ref.fee=0;
            Link baseline(s,z,ref);
            n++;paid+=r.logs.size();end+=r.end;fail+=r.failed;charge+=r.billed/8.;stop+=r.stopped;
            assert(r.logs.size()>=48);
            sc+=r.score(s.h,16,48);fst+=r.score(r.draws[0].who,16,48);
            for(int j=2;j<int(r.draws.size());j++){pair++;turn+=r.draws[j].who!=r.draws[j-1].who;}
            bool dt=false,dw=false;
            for(int j=0;j<8;j++){
                dt|=r.draws[j].t!=baseline.draws[j].t;
                dw|=r.draws[j].who!=baseline.draws[j].who;
            }
            timing+=dt;winner+=dw;
        },1137);
        printf("%d %d %d %.0f",mode,fee,order,n);
        for(double a:{paid,end,fail,charge,stop,sc,fst,turn*n/pair,timing,winner})printf(" %.6f",a/n);
        puts("");
    }
}
