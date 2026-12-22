#define MAP_ONLY
#include "census.cpp"
int main(){
    // Start the common supply high, low, or with its start unknown.
    for(int late:{1,0}){
        map<State,W> seeds[2];
        map<int,W> joint[3],stock[3],present[3],contact[3],paired[3];
        for(int r:{0,1}){
            for(int a=0;a<q;a++)for(int c=0;c<q;c++)for(int b=0;b<108;b++)
            for(int o:{0,1})for(int p=0;p<3;p++){
                auto e=next_event({a,c,b,7-2*r,3,3,o},p,3,late);
                W w{};w[e.winner]=1;add(seeds[r],e.s,w);
            }
            auto cur=seeds[r];
            for(int n=2;n<=512;n++){
                map<State,W> later;
                for(auto& [s,f]:cur){
                    auto e=next_event(s,0,3,late);add(later,e.s,f);
                    if(n<429)continue;
                    int t=max(0,(q-1-s[e.winner])/s[3]);
                    int l=t+32+late*e.winner;
                    int phase=l%3;
                    bool hit=advance_clock(s[2],3,l,108)+7>=108;
                    int direct=hit && phase==0;
                    int rich=s[3]==7;
                    if(!r && late)assert(direct==e.winner);
                    for(int a:{r,2}){
                        add(joint[a],rich*2+direct,f);
                        add(stock[a],rich,f);add(present[a],direct,f);
                        add(contact[a],phase,f);add(paired[a],rich*3+phase,f);
                    }
                }
                cur.swap(later);
            }
        }
        for(int r:{0,1,2}){
            printf("delay difference %d start %d pool %.9f direct %.9f joint %.9f phase %.9f phase_and_pool %.9f\n",late,r,
              success(stock[r]),success(present[r]),success(joint[r]),success(contact[r]),success(paired[r]));
            if(!late)assert(success(joint[r])==.5);
        }
    }
}
