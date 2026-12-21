// Local integer count experiments. No table of previous arrangements in scalar modes.
#include <array>
#include <iostream>
#include <cmath>
#include <string>
#include <cassert>
#include <cstdint>
using namespace std;
using U=uint64_t;
using Wide=__uint128_t;
using Triple=array<int,3>;
constexpr U Q=U(1)<<48;
struct Mark { U a,b; };
constexpr int base[6]={2,3,5,7,11,13};
U step_size[6];

Mark mark(U j,int k,int power) {
    if(power==0) {
        U a=0,b=1,r=base[k];
        while(j){a=a*r+j%r;b*=r;j/=r;}
        return {a,b};
    }
    // Evaluate the fractional phase on a fixed 48-bit grid.
    U a=step_size[k];
    for(int d=0;d<power;d++)a=(a*j)&(Q-1);
    return {a,Q};
}
int offer(int n,int i,U j,int power) {
    auto u=mark(j,2*i,power),v=mark(j,2*i+1,power);
    int port=2*u.a>=u.b;
    if(i!=1 && port)return -1;
    U x=u.b+15*(2*u.a-port*u.b);
    if(x>=n*u.b || Wide(x)*v.a>Wide(u.b)*v.b)return -1;
    return i==1?2*port:1;
}
int id[14][14];
void run(string mode,int power,int bits,int offset,int N,bool trace=false) {
    Triple n={8,4,2},paid={0,0,0};
    int count[78]={},trans[78][78]={},double_offer=0,fire=0,prev=0;
    int after[13]={},opp=0,again=0,prior=0;
    U mask=(U(1)<<bits)-1;long long trips=0;
    for(int t=0;t<N;++t){
        int old=id[n[0]][n[1]];
        Triple next=n,dest;
        for(int i=0;i<3;++i){
            // For fixed total 14 the two adjacent stocks identify the third.
            // "visits" is the only mode using a count conditioned on the split.
            int j=mode=="visits"?count[old]:(mode=="paid"?paid[i]:t);
            int shift=offset<0?(-offset)*(i+1):offset;
            dest[i]=offer(n[i],i,1+((j+shift)&mask),power);
            if(dest[i]>=0){next[i]--;next[dest[i]]++;}
        }
        if(prior){++opp;again+=dest[0]==1;after[n[0]]++;}
        prior=dest[0]==1;
        int cost=12;
        for(int i=0;i<3;i++){
            paid[i]+=i==1?18:9;
            if(dest[i]>=0 && dest[dest[i]]!=i){paid[i]--;paid[dest[i]]-=2;cost--;}
        }
        trips+=cost;
        assert(paid[0]+paid[1]+paid[2]==3*trips);
        assert(next[0]>0&&next[1]>0&&next[2]>0&&next[0]+next[1]+next[2]==14);
        int yes=offer(8,0,1+(((mode=="paid"?9*t:t)+abs(offset))&mask),power)==1;
        double_offer+=prev*yes;fire+=yes;prev=yes;
        if(trace && t<65536)
            cout<<"T "<<t<<" "<<n[0]-next[0]<<" "<<(dest[0]==1)<<" "<<(dest[1]==0)<<" "<<cost<<"\n";
        ++count[old];++trans[old][id[next[0]][next[1]]];n=next;
    }
    cout<<mode<<" "<<power<<" "<<bits<<" "<<offset<<" "<<N<<" "<<fire<<" "<<double_offer<<" "<<prev<<" "<<trips;
    cout<<" "<<opp<<" "<<again;
    for(int z:after)cout<<" "<<z;
    for(auto& row:trans)for(auto v:row)cout<<" "<<v;
    cout<<"\n";
}
int main(){
    for(int i=0;i<6;i++)step_size[i]=U(sqrtl((long double)base[i])*Q)%Q;
    int k=0;
    for(int a=1;a<=12;a++)for(int b=1;b<14-a;b++)id[a][b]=k++;
    assert(k==78);
    constexpr int N=3000000;
    for(int b: {6,8,10,12,14,16,18,20,22})run("visits",0,b,0,N);
    for(string mode:{"chain","paid"}){
        for(int d:{0,1,2,3,5,7})run(mode,d,26,0,N,mode=="chain"&&d==3);
        for(int b:{6,8,10,12,14,16,18,20,22})
            for(int offset:{0,137,-7919})run(mode,3,b,offset,N);
    }
    for(string mode:{"chain","paid"})
        for(int b:{20,21,22,23,24,26})
            for(int offset:{0,137,-7919})run(mode,3,b,offset,12000000);
}
