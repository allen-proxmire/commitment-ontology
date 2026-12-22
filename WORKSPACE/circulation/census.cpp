// Independent one-exchange map, at the instant the carrier gives access.
#include <array>
#include <map>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cassert>
using namespace std;
using Count=long long;
using State=array<int,7>; // A, C, B, pool, donors A/C, offset order
struct Event{State s; int winner,rem,time;};
using W=array<Count,2>;
int q=114;
int advance_clock(int x,int g,int n,int limit){
    if(x>=limit)return x;
    return x+g*min(n,(limit-x+g-1)/g);
}
Event next_event(State s,int p=0,int m=3,int late=1,int jitter=0){
    int w=-1;int t=0;
    while(w<0){
        for(int j:{s[6],1-s[6]}){
            if(s[j]<q)s[j]+=s[3];
            if(s[j]>=q&&s[3]>=4){
                w=j;s[j]-=q;s[3]-=4;
                s[4+j]=4-s[4+j];
            }
        }
        if(w<0)t++;
    }
    int l=t+32+w*late+jitter;
    int z=advance_clock(s[2],3,l,108);
    int h=1;
    if(z<108){h=(108-z+6)/7;z+=h*7;}
    z-=108;
    int wait=(m-(p+l)%m)%m;
    int T=l+h+wait;
    s[2]=advance_clock(z,3,wait,108);
    for(int j:{0,1})s[j]=advance_clock(s[j],s[3],T-t-1,q);
    s[3]=(s[3]==1?7:5);
    return {s,w,z,T};
}
template<typename K> void add(map<K,W>& table,K k,W v){
    auto& u=table[k];u[0]+=v[0];u[1]+=v[1];
}
template<typename K> double success(const map<K,W>& table){
    Count n=0,z=0;
    for(auto& [s,u]:table){n+=u[0]+u[1];z+=max(u[0],u[1]);}
    return double(z)/n;
}
void run(int m,int late){
    map<State,W> seeds;
    map<int,W> r;
    Count n=0;
    for(int a=0;a<q;a++)for(int c=0;c<q;c++)for(int b=0;b<108;b++)
    for(int o:{0,1})for(int p=0;p<m;p++){
        auto e=next_event({a,c,b,7,3,3,o},p,m,late);
        W u{};u[e.winner]=1;
        add(seeds,e.s,u);add(r,e.rem,u);n++;
    }
    printf("period %d, C additional delay %d, starts %lld, distinct after first %zu, first remainder score %.9f\n",
        m,late,n,seeds.size(),success(r));
    map<State,W> orbits;map<int,Count> lengths;
    int longest=0,lastrepeat=0;
    Count repeats=0;
    for(auto& [s0,f]:seeds){
        map<State,int> seen;
        vector<State> path;
        vector<int> winners;
        auto s=s0;
        while(!seen.count(s)){
            seen[s]=int(path.size());path.push_back(s);
            auto e=next_event(s,0,m,late);
            winners.push_back(e.winner);s=e.s;
        }
        int k=seen.at(s);int P=int(path.size())-k;
        add(orbits,*min_element(path.begin()+k,path.end()),f);
        lengths[P]+=f[0]+f[1];
        longest=max(longest,k+1);
        assert(P%2==0);
        for(int j=k;j<k+P;j++)assert(winners[j]!=winners[k+(j-k+1)%P]);
        for(int who:{0,1})if(f[who]){
            int last=who;bool repeated=false;
            for(int j=0;j<k+P;j++){
                if(winners[j]==last){repeated=true;lastrepeat=max(lastrepeat,j+2);}
                last=winners[j];
            }
            if(repeated)repeats+=f[who];
        }
    }
    for(auto [p,c]:lengths)printf("cycle length %d number of starts %lld\n",p,c);
    printf("orbits %zu latest entry %d starts ever repeating winner %lld last consecutive win at %d orbit-only score %.9f\n",orbits.size(),longest,repeats,lastrepeat,success(orbits));
    auto current=seeds;
    for(int j=2;j<=128;j++){
        map<State,W> later;
        map<int,W> rem,now;
        for(auto& [s,u]:current){
            auto e=next_event(s,0,m,late);
            add(later,e.s,u);add(rem,e.rem,u);add(now,e.winner,u);
        }
        current.swap(later);
        if(j<=8||j==16||j==32||j==64||j==128)
            printf("round %d states %zu first-winner scores from B remainder %.8f current winner %.8f full boundary %.8f\n",
                   j,current.size(),success(rem),success(now),success(current));
        if(!late)assert(success(rem)==.5);
    }
}
#ifndef MAP_ONLY
int main(){run(3,1);run(1,1);run(3,0);}
#endif
