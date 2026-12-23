#define TRIAL_ONLY
#include "lane.cpp"
#include <map>
struct Test{
    map<array<int,4>,array<array<int,2>,2>> table;
    void add(array<int,4> key,int group,int truth){table[key][group][truth]++;}
    double score(){
        int total=0;
        double good=0;
        for(auto &[k,w]:table){
            auto d=w[0][1]-w[0][0],n=w[1][0]+w[1][1];
            good+=d?w[1][d>0]:n*.5;
            total+=n;
        }
        return good/total;
    }
};
int main(){
    puts("policy delay jitter n_test third_at_least_42 three_gap_rule | start: gaps positions readiness position_and_ready | first: same");
    for(bool credit:{true,false})for(int delay:{7,8,9})for(int jitter:{0,1,10}){
        Test test[2][4];
        int n=0,simple=0,tree=0;
        mt19937 rng(11730);
        for(int g:{0,1})for(int i=0;i<256;i++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
            unsigned seed=rng();
            for(int h:{0,1})for(int rev:{0,1})for(int f:{0,1,2,3}){
                Trial r;
                r.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,delay,credit,jitter,seed);
                array<int,4> key[4]={};
                for(int j=0;j<4;j++){
                    auto &u=r.logs[j];
                    if(j)key[0][j-1]=u.time-r.logs[j-1].time;
                    key[1][j]=u.pos;
                    key[2][j]=u.local/36==108;
                    key[3][j]=2*u.pos+key[2][j];
                }
                for(int j=0;j<4;j++){
                    test[0][j].add(key[j],g,h);
                    test[1][j].add(key[j],g,r.wins[0]);
                }
                if(g){
                    n++;
                    int x=key[0][0],y=key[0][1],z=key[0][2];
                    simple+=(z>=42)==h;
                    bool high=(z>=35 && z<=38)||(z>=42 && x>=34 && (x>=49 || z>=50 || y>=42));
                    tree+=high==h;
                }
            }
        }
        printf("%s %d %d %d %.6f %.6f",credit?"credit":"early",delay,jitter,n,double(simple)/n,double(tree)/n);
        for(auto &row:test)for(auto &t:row)printf(" %.6f",t.score());
        puts("");
    }
}
