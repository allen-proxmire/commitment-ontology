#define MAP_ONLY
#include "../circulation/census.cpp"
using Hist=map<State,W>;
using Key=array<int,8>;
struct Audit{
    map<int,W> origin[4],who[5];
    map<Key,W> all,allStart;
    Count total=0, rule=0,known=0;
    void observe(State s, Event e,int start,W f){
        int w=e.winner,t=max(0,(q-1-s[w])/s[3]);
        int l=t+32+w;
        int p=advance_clock(s[2],3,l,108);
        int direct=l%3==0 && p+7>=108;
        int rich=s[3]==7, a=e.s[4]==1, c=e.s[5]==1, odd=a^c;
        int high=rich==odd;
        int code=2*rich+direct;
        int estimate=(direct==odd);
        int withStart=direct==(rich==start);
        Count n=f[0]+f[1];
        W mass{};mass[start]=n;
        total+=n;rule+=f[estimate];known+=f[withStart];
        add(origin[0],rich,mass);add(origin[1],odd,mass);
        add(origin[2],2*rich+odd,mass);add(origin[3],high,mass);
        add(who[0],code,f);add(who[1],2*code+odd,f);add(who[2],2*direct+odd,f);
        add(who[3],2*code+a,f);add(who[4],2*code+c,f);
        Key key={e.s[0],e.s[1],e.s[2],e.s[3],e.s[4],e.s[5],e.s[6],direct};
        add(all,key,f);add(allStart,key,mass);
    }
    void show(int control){
        printf("control %d weighted observations %lld\n",control,total);
        printf("start rich / mismatch / joint / full %.9f %.9f %.9f %.9f\n",
            success(origin[0]),success(origin[1]),success(origin[2]),success(allStart));
        printf("first winner old two / add mismatch / replace rich / add A only / add C only");
        for(auto& x:who)printf(" %.9f",success(x));
        printf("\nexplicit paired rule %.9f rule with known start %.9f\n",double(rule)/total,double(known)/total);
        // Output full-state success separately.
        printf("full boundary with direct flag %.9f\n",success(all));
        if(control==0){
            assert(success(origin[2])==1 && rule==known);
            assert(success(who[2])>.969 && success(who[0])<.51);
        }
    }
};
int main(){
    Hist seeds[2];
    for(int h=0;h<=1;h++)for(int a=0;a<q;a++)for(int c=0;c<q;c++)
    for(int b=0;b<108;b++)for(int o:{0,1})for(int p=0;p<3;p++){
        auto e=next_event({a,c,b,5+2*h,3,3,o},p);
        W w{};w[e.winner]=1;add(seeds[h],e.s,w);
    }
    for(int mode=0;mode<3;mode++){
        Audit out;
        for(int h:{0,1})for(int flip:{0,1,2,3}){
            // 0: prepared, 1: same total local stock, 2: unknown donors
            if(mode==0 && flip!=0)continue;
            if(mode==1 && (h ? (flip!=1 && flip!=2) : flip!=0))continue;
            Hist cur;
            for(auto& [s,f]:seeds[h]){
                State u=s;
                if(flip&1)u[4]=4-u[4];
                if(flip&2)u[5]=4-u[5];
                W v=f;
                if(mode==1&&!h)for(auto& x:v)x*=2;
                add(cur,u,v);
            }
            for(int n=2;n<=512;n++){
                Hist later;
                for(auto& [s,f]:cur){
                    auto e=next_event(s);
                    int diff=e.s[4]!=e.s[5];
                    assert(diff==((n%2)^int(flip==1||flip==2)));
                    if(n>=429)out.observe(s,e,h,f);
                    add(later,e.s,f);
                }
                cur.swap(later);
            }
        }
        out.show(mode);
    }
}
