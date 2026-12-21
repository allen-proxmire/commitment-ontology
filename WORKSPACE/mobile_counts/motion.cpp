// Resolved renewals are imposed controls. Only the count source varies.
#include <array>
#include <iostream>
#include <cmath>
#include <cassert>
#include <cstdint>
#include <string>
using namespace std;
using I=uint64_t;
using Triple=array<int,3>;
using Vec=array<int,4>;
constexpr int primes[6]={2,3,5,7,11,13};
constexpr int b=24;
int sid[14][14];

struct Gate {
    I q,coeff[6];
    Gate(int digits):q(I(1)<<digits){
        for(int i=0;i<6;i++)coeff[i]=I(sqrtl((long double)primes[i])*q)%q;
    }
    int offer(int n,int site,int role,I count) const {
        I j=1+(count% (1<<b));
        I z=j*j*j;
        I u=coeff[2*role]*z&(q-1),v=coeff[2*role+1]*z&(q-1);
        int port=(2*u>=q);
        if(port&&site!=1)return -1;
        I x=q+15*(2*u-port*q);
        if(x>=q*n || __uint128_t(x)*v>__uint128_t(q)*q)return -1;
        return site==1?2*port:1;
    }
};

enum Case {EVEN, AGED, UNEQUAL, SHUTTLE, DUAL, HALF, HALF_EVENT, BROKEN, PARKED, NEAR};
const string labels[]={"even","aged","unequal","shuttle","two","slow","on_repeat","staggered","parked","near"};
const string readers[]={"place","chain","chain_role"};
// In "two" a fourth chain commutes 0,1,2,1 while each site retains a resident.
// In the permutation controls adjacent chains cross each other between decisions.
void simulate(Case trial,int reader,int prec,int offset,int N){
    Gate gate(prec);
    Vec age{},place{},pos={0,1,2,0},rate={1,1,1,1};
    if(trial==UNEQUAL || trial==SHUTTLE)rate={1,2,3,1};
    if(trial==NEAR)age={0,1,2,0};
    if(trial==AGED||trial==PARKED)age={0,17,877,0};
    int nc=trial==DUAL?4:3;
    Triple n={8,4,2};
    int freq[78][78]={},runs[6]={},length=0,changed=0,distinct=0;
    long long trips=0;
    for(int t=0;t<N;t++){
        int k=sid[n[0]][n[1]];
        Triple carried{},role={0,1,2};
        for(int c=0;c<nc;c++){
            carried[pos[c]]+=age[c];
            if(c<3)role[pos[c]]=c;
        }
        Triple next=n,dest{};
        for(int i=0;i<3;i++){
            if(place[i]!=carried[i])distinct++;
            int r=reader==2?role[i]:i;
            int shift=offset<0?(-offset)*(r+1):offset;
            int how=reader==0?place[i]:carried[i];
            int j=gate.offer(n[i],i,r,how+shift);
            if(j!=gate.offer(n[i],i,i,place[i]+(offset<0?(-offset)*(i+1):offset)))changed++;
            dest[i]=j;
            if(j>=0){next[i]--;next[j]++;}
            if(i==0){
                bool yes=gate.offer(8,i,r,how+shift)==1;
                length=yes?min(5,length+1):0;
                for(int l=0;l<=length;l++)runs[l]++;
            }
        }
        trips+=12;
        for(int i=0;i<3;i++)if(dest[i]>=0 && dest[dest[i]]!=i)--trips;
        assert(next[0]+next[1]+next[2]==14 && next[0]>0 && next[1]>0 && next[2]>0);
        freq[k][sid[next[0]][next[1]]]++;
        n=next;
        for(int c=0;c<nc;c++){
            int add=rate[c];
            if(trial==HALF || (trial==BROKEN && c==0))add=t%2;
            age[c]+=add;place[pos[c]]+=add;
        }
        if(trial==DUAL){int tour[4]={0,1,2,1};pos[3]=tour[(t+1)%4];}
        if(trial==EVEN || trial==NEAR || trial==AGED || trial==SHUTTLE){
            int left=t%2;
            for(int c=0;c<3;c++)if(pos[c]==left || pos[c]==left+1)pos[c]=2*left+1-pos[c];
        }
    }
    int repeats=place[0]+place[1]+place[2];
    assert(age[0]+age[1]+age[2]+age[3]==repeats+((trial==AGED||trial==PARKED)?894:trial==NEAR?3:0));
    cout<<labels[trial]<<" "<<readers[reader]<<" "<<prec<<" "<<offset<<" "<<N
        <<" "<<(trial==HALF_EVENT?2*N:N)<<" "<<distinct<<" "<<changed<<" "<<trips<<" "<<repeats;
    for(int val:runs)cout<<" "<<val;
    for(auto &row:freq)for(int f:row)cout<<" "<<f;
    cout<<"\n";
}

int main(){
    int k=0;
    for(int a=1;a<=12;a++)for(int b=1;b<14-a;b++)sid[a][b]=k++;
    assert(k==78);
    for(int offset:{0,137,-7919}){
        for(auto test:{EVEN,AGED,UNEQUAL,SHUTTLE,DUAL,HALF,HALF_EVENT,BROKEN,PARKED,NEAR}){
            simulate(test,0,48,offset,12000000);
            if(test==PARKED||test==NEAR||test==EVEN||test==AGED||test==SHUTTLE||test==DUAL)
                simulate(test,1,48,offset,12000000);
            if(test==SHUTTLE||test==EVEN||test==AGED||test==NEAR||test==PARKED)simulate(test,2,48,offset,12000000);
        }
        for(int prec:{16,24,32,40,56})simulate(EVEN,0,prec,offset,12000000);
    }
}
