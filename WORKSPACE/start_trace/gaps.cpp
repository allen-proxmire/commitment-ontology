#define TRIAL_ONLY
#include "lane.cpp"
#include <map>
using Counts=array<array<int,2>,2>;
struct Window{
    map<array<int,6>,Counts> table[2];
    void add(int group,const Trial &r,int h,int first,int start,int length){
        array<int,6> key{};
        for(int i=0;i<length;i++)
            key[i]=r.logs[start+i+1].time-r.logs[start+i].time;
        table[0][key][group][h]++;
        table[1][key][group][first]++;
    }
    void show(){
        for(auto &b:table){
            int total=0,missing=0;
            double good=0;
            for(auto &[k,w]:b){
                auto d=w[0][1]-w[0][0],n=w[1][0]+w[1][1];
                good+=d?w[1][d>0]:n*.5;total+=n;
                if(!w[0][0]&&!w[0][1])missing+=n;
            }
            printf(" %.6f %.6f",good/total,double(missing)/total);
        }
    }
};
int main(){
    puts("policy prep n_test | high unseen first unseen for 1,2,3,4,6 opening gaps then 6 middle gaps");
    for(bool credit:{true,false})for(int prep:{0,1,2}){
        Window tests[7];
        int n=0;
        mt19937 rng(293413);
        for(int g:{0,1})for(int i=0;i<1024;i++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
            for(int h:{0,1})for(int rev:{0,1})for(int mask=0;mask<(prep==2?4:prep==1?2:1);mask++){
                int f=prep==2?mask:prep==1 && h?1+mask:0;
                Trial r;
                r.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,8,credit);
                for(int k:{1,2,3,4,6})tests[k].add(g,r,h,r.wins[0],0,k);
                for(int j=32;j<90;j++)tests[0].add(g,r,h,r.wins[0],j,6);
                n+=g;
            }
        }
        printf("%s %d %d",credit?"credit":"early",prep,n);
        for(int k:{1,2,3,4,6,0})tests[k].show();
        puts("");
    }
}
