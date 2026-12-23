#include "model.hpp"
#include <string>
string names(int mask){
    string r;
    for(int i=0;i<3;i++)if(mask>>i&1)r+="ACD"[i];
    return r.empty()?"-":r;
}
int main(){
    puts("q extra gate fee seed_count same_time_any_full same_time_8beats fraction_full fraction_full_different different_8memberships different_8shares missing_one_any_copy");
    bool shown=false;
    for(int q:{108,216,324,378,432,540})for(int extra:{0,1})for(int gate:{0,1})for(int fee:{0,1}){
        int n=512,any=0,lasts=0,window=0,full=0,shift=0,group=0,shares=0,missing=0;
        for(int i=0;i<n;i++){
            Seed a(i+25000),b=a;
            Setup k;k.q=q;k.trace=1;k.extra=extra;k.gate=gate;
            if(!fee){a.stock[0]=5;a.donor[0]=3;b.stock[0]=7;b.donor[0]=1;}
            Run x(a,k);
            if(fee)k.feeAt=64;
            Run y(b,k);
            int start=max(x.events[63].t,y.events[63].t)+1,end=min(x.events[71].t,y.events[71].t);
            assert(end>=start);
            int run=0,best=0,when=0;
            for(int t=start;t<=end;t++){
                int u=x.state.at(t),v=y.state.at(t);
                bool pair=__builtin_popcount(unsigned(u))==2 && __builtin_popcount(unsigned(v))==2;
                window++;full+=pair;shift+=pair && u!=v;run=pair && u!=v?run+1:0;
                if(run>best){best=run;when=t-run+1;}
            }
            if(!shown && fee && !extra && gate && q==432 && best>=8){
                fprintf(stderr,"seed %d q %d first beat %d length %d\n",i+25000,q,when,best);
                fprintf(stderr,"beat active_regular active_extra_fee\n");
                for(int t=when-2;t<=when+best+1;t++)
                    fprintf(stderr,"%d %s %s\n",t,names(x.state.at(t)).c_str(),names(y.state.at(t)).c_str());
                shown=true;
            }
            any+=best>0;lasts+=best>=8;
            array<int,3> u{},v{};
            for(int j=64;j<72;j++){u[x.events[j].old]++;v[y.events[j].old]++;}
            shares+=u!=v;
            int members=0;
            for(int l=0;l<3;l++)members+=(u[l]!=0)!=(v[l]!=0);
            group+=members!=0;
            missing+=(*min_element(u.begin(),u.end())==0 || *min_element(v.begin(),v.end())==0);
        }
        printf("%d %d %d %d %d %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",q,extra,gate,fee,n,
            double(any)/n,double(lasts)/n,double(full)/window,full?double(shift)/full:-1.,
            double(group)/n,double(shares)/n,double(missing)/n);
    }
}
