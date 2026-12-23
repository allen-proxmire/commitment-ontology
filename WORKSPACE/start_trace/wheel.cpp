#define TRIAL_ONLY
#include "lane.cpp"
struct Tally{
    int n=0,right=0,ready=0,first=0,side=0;
    void observe(Reading r){
        int b=r.local/36==108;
        int high=b==r.side;
        right+=high==r.h;ready+=b==r.h;side+=r.side==r.h;
        first+=high==r.first;n++;
    }
    void show(){
        printf(" %.6f %.6f %.6f %.6f",double(right)/n,double(ready)/n,double(side)/n,double(first)/n);
    }
};
int main(){
    puts("policy delay jitter prep runs | joint ready side first for arrivals 1-8 then 33-96 then last8");
    for(bool credit:{true,false})for(int delay:{1,7,8,9,32,64})for(int jitter:{0,10})for(int prep:{1,2}){
        Tally early,mid,late;
        int n=0;
        mt19937 rng(41908);
        for(int i=0;i<256;i++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
            unsigned seed=rng();
            for(int h:{0,1})for(int rev:{0,1})for(int mask=0;mask<(prep==1?2:4);mask++){
                int f=prep==2?mask:h?1+mask:0;
                Trial r;
                r.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,delay,credit,jitter,seed);
                for(int j=0;j<8;j++)early.observe(r.logs[j]);
                for(int j=32;j<96;j++)mid.observe(r.logs[j]);
                for(int j=r.pay-8;j<r.pay;j++)late.observe(r.logs[j]);
                n++;
            }
        }
        printf("%s %d %d %d %d",credit?"credit":"early",delay,jitter,prep,n);
        early.show();mid.show();late.show();puts("");
    }
}
