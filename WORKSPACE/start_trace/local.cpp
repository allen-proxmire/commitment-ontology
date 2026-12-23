#define SAMPLE_B
#define TRIAL_ONLY
#include "lane.cpp"
#include <map>
using Bin=array<array<long long,2>,2>;
struct Scores{
    map<int,Bin> buckets[3][4];
    void add(int g,int b,int p,int y,int held,int age,int h,int bit,int first){
        int k=((b*3+p)*64+y)*64+held;
        int keys[]={p,b,k,k*128+min(127,age)};
        int truth[]={h,bit,first};
        for(int i=0;i<3;i++)for(int j=0;j<4;j++)
            buckets[i][j][keys[j]][g][truth[i]]++;
    }
    void show(){
        for(auto &row:buckets)for(auto &table:row){
            double good=0,total=0;
            for(auto &[k,w]:table){
                auto d=w[0][1]-w[0][0],n=w[1][0]+w[1][1];
                good+=d?w[1][d>0]:n*.5;total+=n;
            }
            printf(" %.6f",good/total);
        }
        puts("");
    }
};
struct Probe:Trial{
    Scores *data;
    int group,high,bit;
    void see(int t,int b,int pos,int y,int held,int prior,int first) override{
        if(t<2000||t>=4000)return;
        assert(first>=0 && prior>=0 && y<64 && held<64);
        data->add(group,b,pos,y,held,t-prior,high,bit,first);
    }
};
int main(){
    puts("policy prep | high: position clock joint with_age | combined: same | first: same");
    for(bool credit:{true,false})for(int prep:{0,1,2}){
        Scores data;
        mt19937 rng(98314);
        for(int g:{0,1})for(int i=0;i<128;i++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
            for(int h:{0,1})for(int rev:{0,1})for(int mask=0;mask<(prep==2?4:prep==1?2:1);mask++){
                int f=prep==2?mask:prep==1 && h?1+mask:0;
                Probe r;
                r.data=&data;r.group=g;r.high=h;r.bit=h^(f==1||f==2);
                r.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,8,credit);
            }
        }
        printf("%s %d",credit?"credit":"early",prep);data.show();
    }
}
