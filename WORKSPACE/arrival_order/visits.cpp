// No random source. Only the two irrational timing controls need floating point.
#include <cmath>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;
using State = array<int,3>;
using ll = int64_t;
struct Mark {ll num, den;};
Mark reversed_digits(int j, int base) {
    ll p=0,q=1;
    while(j) {p=p*base+j%base; q*=base; j/=base;}
    return {p,q};
}
int offer(int n, int i, int j, const string& rule) {
    constexpr int primes[6]={2,3,5,7,11,13};
    int b=rule=="same"?0:2*i;
    if(rule=="phase" || rule=="lag") {
        // Sample two incommensurate periodic arrival phases, or the same
        // stream twice one decision apart. Only the marks affect timing here.
        auto phase=[](int k,int p){double t=k*sqrt(double(p));return t-floor(t);};
        double u=phase(j,primes[b]);
        double v=rule=="lag"?phase(j-1,primes[b]):phase(j,primes[b+1]);
        int port=(u>=.5);
        double x=1+15*(2*u-port);
        if((i!=1 && port==1)||x>=n||x*v>1)return -1;
        return i==1?2*port:1;
    }
    Mark u,v;
    if(rule=="beats" || rule=="locked") {
        // Relative phases of two periodic streams at the jth encounter.
        int a=primes[b], c=primes[b+1];
        u={ (ll(j)*a)%31,31 };
        v=rule=="locked"?u:Mark{(ll(j)*c)%37,37};
    } else {
        u=reversed_digits(j,primes[b]);v=reversed_digits(j,primes[b+1]);
    }
    // First half of u chooses port 0. Rescale the remainder into [1,16).
    int port=(2*u.num>=u.den);
    if(i!=1 && port==1)return -1;
    ll x=u.den+15*(2*u.num-port*u.den);
    if(x>=n*u.den || x*v.num>u.den*v.den)return -1;
    return i==1?2*port:1;
}
int main() {
    constexpr int N=3000000;
    int id[14][14]={},states=0;
    for(int a=1;a<=12;++a)for(int b=1;b<14-a;++b)id[a][b]=states++;
    assert(states==78);
    for(string mode:{"locked","beats","lag","phase","running","own","same","wrap","context"}) {
        State n={8,4,2};
        int counts[78][78]={},seen[3][200]={};
        ll trips=0;
        for(int t=1;t<=N;t++) {
            int old=id[n[0]][n[1]];
            State next=n;
            int dest[3];
            for(int i=0;i<3;i++) {
                // Only the site and its immediate neighbors supply the key.
                // Here the central site sees both ends. Total stock is fixed.
                int key=i==2?14*n[2]+n[1]:14*n[0]+n[1];
                if(i==1)key=old;
                if(mode=="own")key=n[i];
                if(mode=="phase"||mode=="lag"||mode=="beats"||mode=="running"||mode=="locked")key=0;
                int j=++seen[i][key];
                if(mode=="wrap")j=1+(j-1)%64;
                dest[i]=offer(n[i],i,j,mode);
                if(dest[i]>=0) {next[i]--; next[dest[i]]++;}
            }
            // Stock announcement, pledge, settlement, with opposite offers canceled.
            trips+=12;
            for(int i=0;i<3;i++)if(dest[i]>=0 && dest[dest[i]]!=i)--trips;
            assert(next[0]+next[1]+next[2]==14 && next[0]>0 && next[1]>0 && next[2]>0);
            n=next;
            ++counts[old][id[n[0]][n[1]]];
            if(t==30000||t==300000||t==N) {
                cout<<mode<<" "<<t<<" "<<trips;
                for(auto &row:counts) for(int val:row)cout<<" "<<val;
                cout<<"\n";
            }
        }
    }
}
