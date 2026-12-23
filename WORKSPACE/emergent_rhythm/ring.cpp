// Three interchangeable visiting units per edge. One waiting slot per site.
#include "../equal_feeds/units.hpp"
#include <vector>
constexpr int L=6;
struct Flight{int from,to;double eta;};
struct History{
    vector<double> paid[L];
    int count[3]{},events=0,held=0;
    double end=0;
};
History ring(int seed,double d,int rule,int rateMode,int cost){
    RNG r(seed);Site a[L];Flight v[3*L];History h;
    int held[L],m=0,base=0;
    auto rate=[&](int i){
        Site u=a[i];
        if(rateMode==1)u.f=776+U*(held[i]!=-1); // remove depletion from speed
        if(rateMode==2)u.f=776; // no response to stock at all
        return u.rate();
    };
    for(int i=0;i<L;i++){
        a[i].x=r.u();a[i].s=1+.03*r.sym();
        held[i]=-1;
        base+=3*U+a[i].f;
        for(int j=0;j<3;j++){
            int u=i,w=(i+1)%L;if(r.u()<.5)swap(u,w);
            v[m++]={u,w,d*(1+.2*r.sym())*r.u()};
        }
    }
    // Separate random sequences per direction, shared across rules.
    vector<mt19937_64> draws;
    for(int i=0;i<2*L;i++)draws.emplace_back(r.g());
    double t=0;
    auto send=[&](int u,int w){
        int q=2*u+int((u+1)%L==w);
        double transit=d*(.8+.4*((draws[q]()>>11)*0x1p-53));
        assert(a[u].f>=U && m<3*L);
        a[u].f-=U;v[m++]={u,w,t+transit};
    };
    while(true){
        int k=0;
        for(int j=1;j<m;j++)if(v[j].eta<v[k].eta)k=j;
        double next=v[k].eta;int p=-1;
        for(int i=0;i<L;i++)if(held[i]!=-1){
            double due=t+(1-a[i].x)/rate(i);
            if(due<next){p=i;next=due;}
        }
        assert(next>=t);
        for(int i=0;i<L;i++)a[i].x=min(1.,a[i].x+(next-t)*rate(i));
        t=next;
        int u,w;
        if(p<0){
            u=v[k].to;w=v[k].from;v[k]=v[--m];a[u].f+=U;
        }else{
            u=p;w=held[u];held[u]=-1;
        }
        auto& s=a[u];
        if(s.x>=1-eps && held[u]<0){
            assert(s.f>=U);
            s.n++;s.x=0;s.f-=cost;h.paid[u].push_back(t);
            h.events++;h.held+=p>=0;
            for(int j=0;j<3;j++)if(t<=5*(1+j)){
                h.count[j]++;
            }
            if(s.f<U){
                // A valid renewal consumed part of the visiting stock. Stop at first short return.
                h.end=t;
            }else send(u,w);
        }else if(rule && held[u]<0){
            assert(p<0);held[u]=w;
        }else send(u,w);
        int total=m*U+cost*h.events;
        for(auto &site:a)total+=site.f;
        assert(total==base);
        if(h.end)break;
        assert(m>=2*L);
        for(int i=0;i<L;i++)assert((a[i].f>=U)==(held[i]!=-1));
    }
    assert(h.end>15);
    return h;
}
struct Stats{
    double groups=0,links=0,interior=0,far=0,alternate=0,consistent=0;
    void record(History* h,int offset,bool swapRuns,int start){
        auto list=[&](int i)->const vector<double>&{
            return h[(offset+swapRuns*i)%L].paid[i];
        };
        auto test=[&](int i,int j,int mode=0){
            const auto &b=list(j);
            double lo=INF,hi=-INF;int k=0,index=0;
            for(double t:list(i)){
                if(t>=start && t<start+5){
                    auto it=lower_bound(b.begin(),b.end(),t);
                    if(it==b.begin()||it==b.end())return false;
                    double x=(t-it[-1])/(*it-it[-1]);
                    bool near=x<.25||x>.75;
                    if((mode==0&&!near)||(mode==1&&near))return false;
                    double delta=(it-b.begin())+x-index;
                    lo=min(lo,delta);hi=max(hi,delta);k++;
                }
                index++;
            }
            return k>=3&&hi-lo<=(mode==2?.25:.5);
        };
        int n=0,opp=0,fixed=0;
        for(int i=0;i<L;i++){
            n+=test(i,(i+1)%L);
            opp+=test(i,(i+1)%L,1);
            fixed+=test(i,(i+1)%L,2);
            far+=test(i,(i+L/2)%L);
        }
        alternate+=opp==L;consistent+=fixed==L;links+=n;groups+=n==L;interior+=n>=L-1;
    }
};
void batch(int seed,int N,double d,int rule,int mode){
    Stats s[2][2];
    double spent[3]{},ending=0,events=0,resident=0;
    for(int n=0;n<N;n+=L){
        History h[L];
        for(int j=0;j<L;j++){
            h[j]=ring(seed+n+j,d,rule,mode,32);
            ending+=h[j].end;events+=h[j].events;resident+=h[j].held;
            for(int k=0;k<3;k++)spent[k]+=h[j].count[k];
        }
        for(int j=0;j<L;j++)for(int b=0;b<2;b++)for(int w=0;w<2;w++)
            s[b][w].record(h,j,b,w?9:1);
    }
    printf("%d %d %.2f %d %d %.5f %.5f %.5f %.5f %.5f %.5f",seed,N,d,rule,mode,spent[0]/N,(spent[1]-spent[0])/N,(spent[2]-spent[1])/N,
           ending/N,events/N,resident/events);
    for(auto& row:s)for(auto& x:row)
        printf(" %.6f %.6f %.6f %.6f",x.links/(L*N),x.far/(L*N),x.interior/N,x.groups/N);
    for(auto& row:s)for(auto& x:row)
        printf(" %.6f %.6f",x.alternate/N,x.consistent/N);
    puts("");
}
int main(){
    puts("seed N d keep rateMode pay0_5 pay5_10 pay10_15 first_short_return total_paid held_fraction early_edge early_far early_5plus early_all late_edge late_far late_5plus late_all shuffled_early_edge shuffled_early_far shuffled_early_5plus shuffled_early_all shuffled_late_edge shuffled_late_far shuffled_late_5plus shuffled_late_all early_alternate early_consistent late_alternate late_consistent swapped_early_alternate swapped_early_consistent swapped_late_alternate swapped_late_consistent");
    for(int seed:{732810,882914})for(double d:{.3,.4,.8}){
        for(int k:{0,1,2})batch(seed,3000,d,1,k);
        batch(seed,3000,d,0,0);
    }
}
