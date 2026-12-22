// Independent forward check. Track only places missing a spendable unit.
// Exact lattice geometry through T rounds. No outer boundary or source.
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int T=128, S=2*T+9, runs=1024;
constexpr int shift[6]={1,-1,S,-S,S*S,-S*S};
uint64_t priority_at(int site,int dir,uint64_t salt){
    int lower=site+(dir%2?shift[dir]:0);
    uint64_t id=uint64_t(int64_t(lower)*3+dir/2);
    // SplitMix64 finalizer as a deterministic simulation mixer.
    uint64_t x=id+salt;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
int vote(int site,int d,uint64_t salt){
    int best=0;
    auto lo=priority_at(site,0,salt);
    for(int i=1;i<2*d;i++){
        auto q=priority_at(site,i,salt);
        if(q<lo){lo=q;best=i;}
    }
    return best;
}
int main(){
    cout<<fixed<<setprecision(6);
    const double forecast[]={0,29.43895599,75.67137882,102.12304266};
    for(int d=1;d<=3;d++){
        mt19937_64 rng(4031+d);
        double sum=0,sq=0;
        int first=0,mx=0,least=2*T,most=0;
        for(int sample=0;sample<runs;sample++){
            vector<int> holes;
            int phase=0,paid=0,gap=0;
            for(int t=0;t<T;t++){
                bool full=find(holes.begin(),holes.end(),0)==holes.end();
                if(t==1&&full)first++;
                int halves=full?3:1;
                for(int b=0;b<3;b++){
                    if(phase<3)phase+=halves;
                    if(phase>=3&&halves>=2){
                        paid++;
                        phase-=3;
                        halves--;
                    }
                }
                assert(halves==1);
                if(full){holes.push_back(0);gap=0;}
                else mx=max(mx,++gap);
                assert(2*int(holes.size())==paid);
                auto salt=rng();
                // Matching transposes neighbouring contents. Only holes
                // need moving. Two matched holes just exchange labels.
                for(auto& v:holes){
                    int i=vote(v,d,salt);
                    int u=v+shift[i];
                    if(vote(u,d,salt)==(i^1))v=u;
                }
                sort(holes.begin(),holes.end());
                assert(adjacent_find(holes.begin(),holes.end())==holes.end());
            }
            sum+=paid; sq+=paid*paid;
            least=min(least,paid);most=max(most,paid);
        }
        double avg=sum/runs,se=sqrt((sq/runs-avg*avg)/(runs-1));
        cout<<"dimension "<<d<<" runs "<<runs<<" rounds "<<T<<" predicted "<<forecast[d]
            <<" observed "<<avg<<" standard error "<<se<<" min/max "<<least<<" "<<most
            <<" longest empty streak "<<mx<<" second round full "<<double(first)/runs<<'\n';
        assert(abs(avg-forecast[d])<5*se);
    }
}
