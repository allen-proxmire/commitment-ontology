#define MAP_ONLY
#include "census.cpp"
using Weights=array<double,2>;
template<typename K> void inc(map<K,Weights>& a,K k,Weights w,double p){
    auto& u=a[k];u[0]+=p*w[0];u[1]+=p*w[1];
}
template<typename K> double score(const map<K,Weights>& a){
    double all=0,good=0;
    for(auto& [k,v]:a){all+=v[0]+v[1];good+=max(v[0],v[1]);}
    assert(abs(all-1)<1.e-8);return good/all;
}
void test(int m){
    map<State,W> seeds[2];
    const double N=114.*114*108*2*m;
    for(int a=0;a<q;a++)for(int c=0;c<q;c++)for(int b=0;b<108;b++)
    for(int o:{0,1})for(int p=0;p<m;p++)for(int j=0;j<2;j++){
        auto e=next_event({a,c,b,7,3,3,o},p,m,1,j);
        W w{};w[e.winner]=1;add(seeds[j],e.s,w);
    }
    for(double prob:{0.,.01,.1,.5}){
        map<State,Weights> cur;
        for(int k:{0,1})for(auto& [s,v]:seeds[k])
            inc(cur,s,{v[0]/N,v[1]/N},k?prob:1-prob);
        map<int,Weights> pooled,remember,action,source,parity,parityB,port,release,notice,pair;
        for(int n=2;n<=512;n++){
            map<State,Weights> later;
            map<int,Weights> fromB,fromWinner,bothDonors,immediate,combined;
            for(auto& [s,v]:cur)for(int j:{0,1}){
                double p=j?prob:1-prob;
                if(p==0)continue;
                auto e=next_event(s,0,m,1,j);
                int ticks=max(0,(q-1-s[e.winner])/s[3]);
                int before=advance_clock(s[2],3,ticks+32+e.winner+j,108);
                int hit=(before+7>=108);
                int stocked=s[3]==7;
                assert(stocked==(n%2));
                if(n>428){
                    // Receive at a visit when phase equals zero. Half goes directly
                    // to the common pool if the receiver can pay on this beat.
                    int free_now=((ticks+32+e.winner+j)%m==0);
                    int transfer_now=hit && free_now;
                    inc(port,2*stocked+transfer_now,v,p/84);
                    inc(notice,int(transfer_now && stocked),v,p/84);
                    inc(release,2*stocked+(e.s[2]>=3),v,p/84);
                    inc(pair,2*stocked+hit,v,p/84);
                }
                assert(e.rem==(before>=108?before-108:before+7*(hit?1:2)-108));
                inc(immediate,hit,v,p);inc(combined,hit*7+e.rem,v,p);
                inc(later,e.s,v,p);inc(fromB,e.rem,v,p);inc(fromWinner,e.winner,v,p);
                inc(bothDonors,10*e.s[4]+e.s[5],v,p);
            }
            if(n>428){
                for(auto& [b,v]:combined)inc(pooled,b,v,1./84);
                for(auto& [b,v]:immediate)inc(parity,2*(n%2)+b,v,1./84);
                for(auto& [b,v]:fromB)inc(parityB,7*(n%2)+b,v,1./84);
                for(auto& [b,v]:fromB)inc(remember,b,v,1./84);
                for(auto& [b,v]:immediate)inc(action,b,v,1./84);
                for(auto& [b,v]:fromWinner)inc(source,b,v,1./84);
            }
            if(n==2||n==3||n==4||n==16||n==64||n==128||n==512)
               printf("%d %.2f %d %.9f %.9f %.9f %.9f %.9f %.9f\n",m,prob,n,score(fromB),score(fromWinner),score(bothDonors),score(later),score(immediate),score(combined));
            cur.swap(later);
        }
        assert(abs(score(pair)-score(parity))<1e-10);
        printf("port %d %.2f balance_and_on_time %.9f actual_immediate_and_stock %.9f actual_immediate_only %.9f visit_high_progress_and_stock %.9f\n",m,prob,score(pair),score(port),score(notice),score(release));
        printf("with-parity %d %.2f B %.9f flag %.9f\n",m,prob,score(parityB),score(parity));
        printf("unknown-round %d %.2f B %.9f flag %.9f combined %.9f winner %.9f\n",m,prob,score(remember),score(action),score(pooled),score(source));
    }
}
int main(){
    puts("visit_period extra_beat_probability round B winner donor_pair full_internal immediate combined");
    test(3);test(1);
}
