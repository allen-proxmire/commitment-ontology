#define CLOCK_CHECK
#include "port.cpp"
int main(){
    for(int dist:{1,8})for(int s:{34}){
        auto target=run(s,dist);
        double isolated[2*K][3]={};
        for(int w=0;w<W;w++){
            mt19937_64 rng(927913+s);
            vector<L> holes;
            double x=(s+.5)/M,initial=x,lost=0,exposure=0;
            int h=3,pay=0,idx=0;
            for(int t=1;t<=T;t++){
                auto salt=rng();
                auto has=[&](L p){return find(holes.begin(),holes.end(),p)!=holes.end();};
                if(w>=2*K && !has(dist))holes.push_back(dist);
                bool open=w/K%2;
                if(open)h=(has(0)?1:3)+(pay%2);
                else if(h!=2)h=has(0)?1:3;
                if(w==W-1)exposure+=h/3.;
                else{
                    double rate=v[w%K],time=(1-x)*3/h;
                    if(time>rate+1e-12 || h==1){
                        x+=rate*h/3;
                        lost+=max(0.,x-1);x=min(1.,x);
                    }else{
                        pay++;h--;x=max(0.,rate-time)*h/3.;
                    }
                    if((h==1 || (open && h==2)) && !has(0))holes.push_back(0);
                }
                auto vote=[&](L a){
                    int best=0;
                    for(int i=1;i<6;i++)if(rank_edge(a,i,salt)<rank_edge(a,best,salt))best=i;
                    return a+dir[best];
                };
                for(auto &p:holes){
                    L q=vote(p);
                    if(!(q==0 && h==2 && !open) && vote(q)==p)p=q;
                }
                if(t==2048||t==4096||t==8192){
                    auto u=target[idx++][w==W-1?2*K:w%(2*K)];
                    double measured=w==W-1?exposure:pay+x-initial;
                    assert(abs(measured-(w<2*K?u.a:u.b))<1e-8);
                    if(w<2*K)isolated[w][idx-1]=lost;
                    if(w>=2*K && w<W-1)assert(abs(lost-isolated[w-2*K][idx-1]-u.blocked)<1e-8);
                }
            }
        }
    }
    puts("individual transport and clock checks passed");
}
