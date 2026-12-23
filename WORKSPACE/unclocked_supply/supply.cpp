// Compare a memoryless pool to a fixed holding time, with exactly the same traffic rule.
#define REPLAY
#include "../paired_traces/riders.cpp"
#include <cmath>
#include <vector>
#include <numeric>
#include <random>
struct Pool{
    Leg edge[M]{};
    int busy[M]{},n=0,h,gain,spent=0;
    uint64_t key;
    unsigned draw(int t,int i)const{return mix(key+uint64_t(t+128)*64+i)>>32;}
    Pool(int seed,int distance,int hold,int g):h(hold),gain(g),key(mix(seed)){
        auto add=[&](int a,int b){if(draw(-49,n)&1)swap(a,b);edge[n++]={a,b,1};};
        if(distance==2){add(0,3);add(6,3);}
        else{add(0,1);add(1,2);add(2,3);add(6,1);}
        add(3,4);add(3,5);add(0,4);add(6,5);
    }
    void advance(int t,bool change){
        // Independently release each occupied portion with probability 1/h.
        // No age, expiry slot, or persistent identity for any held portion.
        for(int u=0;u<M;u++){
            int b=busy[u];
            for(int j=0;j<b;j++)if(mix(key+1000000+(t+256)*256+u*32+j)%h==0)busy[u]--;
        }
        int list[M][M],k[M]{};
        for(int j=0;j<n;j++)if(!--edge[j].d){
            auto& l=edge[j];swap(l.a,l.b);
            list[l.a][k[l.a]++]=j;
        }
        for(int u=0;u<M;u++){
            busy[u]=min(h,busy[u]+k[u]);assert(busy[u]>=0 && busy[u]<=h);
            if(change && k[u]>=2){
                int x=draw(t,16+2*u)%k[u],y=(x+1+draw(t,17+2*u)%(k[u]-1))%k[u];
                edge[list[u][y]].a=edge[list[u][x]].b;
                spent++;
            }
        }
        for(int j=0;j<n;j++)if(!edge[j].d){
            auto &l=edge[j];l.d=1+(int(draw(t,j)%(100*h))<10*h+gain*busy[l.a]);
        }
    }
    void prep(){
        for(int t=-47;t<=0;t++)advance(t,false);
        for(int j=0;j<2;j++)edge[--n]={};
    }
    int direct()const{
        int b=0;
        for(int j=0;j<n;j++){
            auto l=edge[j];if(!l.a)b|=1<<l.b;if(!l.b)b|=1<<l.a;
        }
        return b;
    }
    void check()const{
        int group[M];iota(group,group+M,0);
        for(int j=0;j<n;j++){
            auto l=edge[j];int i=group[l.a],k=group[l.b];assert(i!=k && l.d>0);
            for(int &v:group)if(v==i)v=k;
        }
        assert(group[0]==group[4] && group[0]==group[5] && spent<=64*M);
    }
};
struct Rider{
    int here,slot=-1,load=-1,at=-1,received=0;
    template<class G>void ride(const G& a,int t,int departures){
        if(received)return;
        if(slot!=-1){
            if(!(departures>>slot&1))return;
            slot=-1;
            if(here==0){at=a.busy[0];received=t;return;}
        }
        int v[M],n=0;
        for(int j=0;j<a.n;j++)if((departures>>j&1)&&a.edge[j].a==here)v[n++]=j;
        if(!n)return;
        if(load<0)load=a.busy[here];
        slot=v[a.draw(t,51)%n];here=a.edge[slot].b;
    }
};
constexpr int K=17*17,tests=7;
struct Record{int obs[tests][2]{};};
struct Data{
    int train[tests][K][2]{},n[tests][2]{},wins[4]{};
    vector<Record> rows;
    template<class G>void trial(G a,int wait,bool learn,bool switches){
        a.prep();
        Rider r[2]={{4},{5}};int win=0,initial[3]={a.busy[0],a.busy[4],a.busy[5]};
        for(int t=1;t<=wait+64;t++){
            int departures=0;
            for(int j=0;j<a.n;j++)if(a.edge[j].d==1)departures|=1<<j;
            a.advance(t,switches && t>wait);
            if(t<=wait)continue;
            if(!win)win=a.direct()>>4&3;
            for(auto &p:r)p.ride(a,t-wait,departures);
            if((win || !switches)&&r[0].received&&r[1].received)break;
        }
        a.check();
        if(!learn)wins[win]++;
        Record z;
        for(int u=0;u<2;u++){
            auto p=r[u];
            int obs[]={initial[0]*17+initial[1+u],initial[0]*17+p.load,
                       p.load*17+p.at,p.at,p.load,p.received,initial[1+u]};
            for(int j=0;j<tests;j++){
                int k=(j==0 || j==6 || p.received)?obs[j]:-1;
                z.obs[j][u]=k;
                if(learn && k>=0){train[j][k][u]++;n[j][u]++;}
            }
        }
        if(!learn)rows.push_back(z);
    }
    void report(){
        printf(" %d %d %d %d",wins[1],wins[2],wins[3],wins[0]);
        for(int q=0;q<tests;q++){
            int cnt[2]{};double avg[2]{},val[K]{};
            for(int k=0;k<K;k++){
                long long x=1LL*train[q][k][0]*n[q][1]-1LL*train[q][k][1]*n[q][0];
                val[k]=x>0?1:x==0?.5:0;
            }
            for(auto &row:rows)for(int u=0;u<2;u++){
                int k=row.obs[q][u];if(k>=0){avg[u]+=val[k];cnt[u]++;}
            }
            for(int u=0;u<2;u++)avg[u]/=cnt[u];
            double v=0;
            for(auto &row:rows){
                double e=0;
                for(int u=0;u<2;u++){
                    int k=row.obs[q][u];if(k>=0)e+=(1-2*u)*(val[k]-avg[u])/cnt[u];
                }
                v+=e*e;
            }
            if(q==2)printf(" %d %d",cnt[0],cnt[1]);
            printf(" %.6f %.6f",.5*(1+avg[0]-avg[1]),.5*sqrt(v));
        }
        puts("");fflush(stdout);
    }
};
void compare(int d,int h,int g,int wait,bool sw,bool calendar,int num,int seed){
    Data a;
    for(int i=0;i<2*num;i++){
        if(calendar)a.trial(Net(i+seed,d,2,h,g),wait,i<num,sw);
        else a.trial(Pool(i+seed,d,h,g),wait,i<num,sw);
    }
    printf("%d %d %d %d %d %d %d %d",d,h,g,wait,sw,calendar,num,seed);
    a.report();
}
int main(){
    puts("d H gain wait switches calendar N seed old_first fresh_first tie none break_pair se break_first se delivered_old delivered_fresh first_arrival se arrival_only se first_only se timing se tip_break se");
    for(int d:{2,4})for(int c:{1,0})compare(d,16,80,0,1,c,100000,2258000);
    for(int h:{1,2,4,8})compare(2,h,80,0,1,0,50000,2258000);
    compare(2,16,0,0,1,0,50000,2258000);
    compare(2,16,80,0,0,0,50000,2258000);
    compare(2,16,80,16,1,0,50000,2258000);
    compare(2,16,80,0,1,0,100000,2898000);
}
