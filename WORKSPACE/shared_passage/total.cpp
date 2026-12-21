// A site reads one total. The other counts are audit-only, except for explicit controls.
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
int b=24;
int sid[14][14];

struct Gate {
    I q,coeff[6];
    Gate(int digits):q(I(1)<<digits){
        for(int i=0;i<6;i++)coeff[i]=I(sqrtl((long double)primes[i])*q)%q;
    }
    int offer(int n,int site,int role,I count) const {
        I j=1+(count% (I(1)<<b));
        I z=j*j*j;
        I u=coeff[2*role]*z&(q-1),v=coeff[2*role+1]*z&(q-1);
        int port=(2*u>=q);
        if(port&&site!=1)return -1;
        I x=q+15*(2*u-port*q);
        if(x>=q*n || __uint128_t(x)*v>__uint128_t(q)*q)return -1;
        return site==1?2*port:1;
    }
};

enum Mode {NORMAL, HALF, UNEVEN, VISIT, TRAVEL, IDEAL, ZERO_TURN, COMMON, COMMON_ODD, PHASE, PHASE_RAW, STALE};
const string labels[]={"full","slow","shuttle","visitor","passage","constant","no_turn","common","common_slow","phase","direct_phase","stale"};
// Each regular crossing produces two marks at dispatch, one at receipt,
// and optionally one at turnaround. A diversion keeps one would-be return.
void simulate(Mode m,int offset,int N){
    Gate gate(48);
    constexpr I Q=I(1)<<48;
    const I rad=I(Q/(2*acosl(-1.L)));
    Triple n={8,4,2},total{},speed={1,2,3};
    array<I,3> phase={0,rad,2*rad};
    int freq[78][78]={},runs[6]={},length=0;
    long long trips=0,turns=0,repeats=0;
    for(int t=0;t<N;t++){
        Triple next=n,dest{};
        int k=sid[n[0]][n[1]];
        for(int i=0;i<3;i++){
            int r=(m==COMMON||m==COMMON_ODD)?0:i;
            I shift=offset<0?(-offset)*(i+1):offset;
            I count=m==PHASE?(phase[i]>>24):total[i];
            auto offer=[&](int stock){
                if(m!=PHASE_RAW)return gate.offer(stock,i,r,count+shift);
                // Split a single turn into equal-width coarse and fine digits.
                I a=(phase[i]+shift*(I(1)<<24))&(Q-1);
                I q=I(1)<<24,u=a>>24,v=a&(q-1),port=2*u>=q;
                I x=q+15*(2*u-port*q);
                if((port&&i!=1)||x>=q*stock||x*v>q*q)return -1;
                return i==1?int(2*port):1;
            };
            int j=dest[i]=offer(n[i]);
            if(j>=0){next[i]--;next[j]++;}
            if(i==0){
                length=offer(8)==1?min(5,length+1):0;
                for(int l=0;l<=length;l++)runs[l]++;
            }
        }
        assert(next[0]+next[1]+next[2]==14 && min(next[0],min(next[1],next[2]))>0);
        freq[k][sid[next[0]][next[1]]]++;
        n=next;
        int tour[4]={0,1,2,1};
        for(int i=0;i<3;i++){
            int add=1;
            if(m==HALF||m==STALE||m==COMMON_ODD)add=t%2;
            if(m==UNEVEN)add=speed[i];
            if(m==VISIT)add+=tour[t%4]==i;
            if(m==TRAVEL)add=0;
            int flights=(i==1?6:3);
            int rev=m==ZERO_TURN?0:flights;
            total[i]+=add+3*flights+rev;
            repeats+=add;trips+=flights;turns+=rev;
            phase[i]=(phase[i]+rad)&(Q-1);
        }
        // A net offer i to j cancels a j to i crossing. Its planned
        // turnaround at j is also skipped. The unit at i comes from reserve.
        for(int i=0;i<3;i++){
            int j=dest[i];
            if(j>=0 && dest[j]!=i && m!=IDEAL){
                total[j]-=2;total[i]--;trips--;
                if(m!=ZERO_TURN){total[j]--;turns--;}
            }
        }
        if(m==STALE)for(int i=0;i<3;i++)total[i]=t/2+(t%2);
        int left=t%2;
        swap(speed[left],speed[left+1]);swap(phase[left],phase[left+1]);
    }
    long long gross=3*trips+turns+repeats;
    assert(m==STALE || total[0]+total[1]+total[2]==gross);
    cout<<labels[m]<<(b==24?"":to_string(b))<<" "<<offset<<" "<<N<<" "<<trips<<" "<<turns<<" "<<repeats<<" "<<gross;
    for(int v:runs)cout<<" "<<v;
    for(auto &row:freq)for(int f:row)cout<<" "<<f;
    cout<<"\n";
}
int main(){
    int k=0;
    for(int a=1;a<=12;a++)for(int b=1;b<14-a;b++)sid[a][b]=k++;
    assert(k==78);
    for(int m=NORMAL;m<=STALE;m++)
        for(int offset:{0,137,-7919})simulate(Mode(m),offset,12000000);
    for(int width:{22,26,28,32}){
        b=width;
        for(int offset:{0,137,-7919})simulate(TRAVEL,offset,12000000);
    }
}
