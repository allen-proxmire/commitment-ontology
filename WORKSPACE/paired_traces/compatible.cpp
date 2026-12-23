#define REPLAY
#include "riders.cpp"
#include <cmath>
using U=uint64_t;
using Trace=array<int,16>;
U trans[9][64]{};
int id(int s,int a,int b){return 16*s+4*a+b;}
void setup(){
    // Shared feed is due now at 0 or 1 (s=0,1) or next beat there (s=2,3).
    // a and b count down independent return trips on the private links.
    for(int s=0;s<4;s++)for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        int c=3*((s==0)+(a==0))+(s==1)+(b==0);
        for(int i=0;i<4;i++)if(s>=2?i==s-2:i%2!=s)
        for(int j=0;j<4;j++)if(a?j==a-1:j>=1)
        for(int k=0;k<4;k++)if(b?k==b-1:k>=1)
            trans[c][id(s,a,b)]|=U(1)<<id(i,j,k);
    }
}
bool fits(const Trace& a,const Trace& b,int n,int shift=0){
    U current=~U(0);
    for(int t=16-n;t<16;t++){
        if(t+shift<16-n || t+shift>=16)continue;
        int c=3*a[t]+b[t+shift];
        U next=0;
        while(current){
            next|=trans[c][__builtin_ctzll(current)];
            current&=current-1;
        }
        if(!next)return false;
        current=next;
    }
    return true;
}
Trace window(const Net& a,int u){
    Trace v;
    for(int j=0;j<16;j++)v[j]=a.due[u][(128-15+j)%16];
    return v;
}
struct Stats{
    int n[2]{},bad[2]{},joint=0,bothBad=0;
    void score(bool l,bool r,bool x,bool y){
        n[0]+=l;n[1]+=r;bad[0]+=l&&x;bad[1]+=r&&y;
        joint+=l&&r;bothBad+=l&&r&&x&&y;
    }
};
void run(int d,int gain,int seed){
    Stats stats[11];
    for(int i=0;i<100000;i++){
        Net a(seed+i,d,2,16,gain);a.prep();
        Trace local=window(a,0),words[2]={window(a,4),window(a,5)};
        Message z[2]={{4},{5}};
        int when[2]={999,999};
        for(int t=1;t<=endBeat;t++){
            int depart=0;
            for(int j=0;j<a.n;j++)if(a.edge[j].d==1)depart|=1<<j;
            a.advance(t,true);
            for(int u=0;u<2;u++){
                z[u].ride(a,t,depart);
                if(a.direct()>>(4+u)&1)when[u]=min(when[u],t);
            }
            if(z[0].time && z[1].time)break;
        }
        a.check();
        bool bad[2][11]{};
        for(int u=0;u<2;u++){
            const auto& b=words[u];
            for(int j=0;j<4;j++)bad[u][j]=!fits(local,b,4+4*j);
            bad[u][4]=bad[u][3];
            bad[u][5]=!fits(local,b,16,1); // wrong alignment with one sample lost
            for(int j=6;j<=8;j++){
                int width=1<<(j-6);
                bool ok=false;
                for(int k=-width;k<=width;k++)if(fits(local,b,16,k)){ok=true;break;}
                bad[u][j]=!ok;
            }
            auto noisy=b;
            int pos=a.draw(-60,35)%16;noisy[pos]=(noisy[pos]+1+a.draw(-60,36)%2)%3;
            bad[u][9]=!fits(local,noisy,16);
            // A binary activity trace, with 1 and 2 merged.
            U state=~U(0);
            for(int t=0;t<16;t++){
                U next=0;
                for(int x=0;x<=2;x++)for(int y=0;y<=2;y++)if(bool(x)==bool(local[t]) && bool(y)==bool(b[t])){
                    U set=state;
                    while(set){next|=trans[3*x+y][__builtin_ctzll(set)];set&=set-1;}
                }
                state=next;
            }
            bad[u][10]=!state;
        }
        for(int j=0;j<11;j++){
            if(j!=5 && j!=9)assert(!bad[0][j]);
            stats[j].score(z[0].time && (j!=4 || z[0].time<=when[0]),
                           z[1].time && (j!=4 || z[1].time<=when[1]),bad[0][j],bad[1][j]);
        }
    }
    for(int i=0;i<11;i++){
        auto x=stats[i];
        double p=x.bad[0]/double(x.n[0]),q=x.bad[1]/double(x.n[1]);
        printf("%d %d %d %d %d %d %d %d %d %d %.6f\n",seed,d,gain,i,x.n[0],x.n[1],x.bad[0],x.bad[1],x.joint,x.bothBad,.5*(1+q-p));
    }
}
#ifndef FILTER_TEST
int main(){
    setup();puts("seed d gain test old_delivered fresh_delivered old_ruled_out fresh_ruled_out both_delivered both_ruled_out balanced_accuracy");
    run(2,80,1650000);run(4,80,1650000);run(2,0,1650000);
}
#endif
