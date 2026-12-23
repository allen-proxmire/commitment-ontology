#define TRIAL_ONLY
#include "lane.cpp"
int main(){
    puts("policy delay jitter prep runs | fraction ready on arrivals 1 2 3 4 5 6 7 8 given low then given high | guess_high_if_ready_4 guess_high_if_paid_at_4 guess_high_if_direct_4 ready_4_first_C");
    for(bool credit:{true,false})for(int delay:{7,8,9})for(int jitter:{0,10})for(int prep:{1,2}){
        int rates[2][8]={},n=0,ready=0,paid=0,direct=0,first=0;
        mt19937 rng(409111);
        for(int i=0;i<512;i++){
            int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
            unsigned seed=rng();
            for(int h:{0,1})for(int rev:{0,1})for(int mask=0;mask<(prep==1?2:4);mask++){
                int f=prep==2?mask:h?1+mask:0;
                Trial r;
                r.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,delay,credit,jitter,seed);
                for(int j=0;j<8;j++)rates[h][j]+=r.logs[j].local/36==108;
                auto u=r.logs[3];
                assert(u.local/6%2==0); // one unit has just arrived
                int b_before=u.local/36;
                ready+=(b_before==108)==h;
                paid+=(b_before+7>=108)==h;
                direct+=u.direct==h;
                first+=(b_before==108)==r.wins[0];
                n++;
            }
        }
        printf("%s %d %d %d %d",credit?"credit":"early",delay,jitter,prep,n);
        for(auto &row:rates)for(auto z:row)printf(" %.6f",2.*z/n);
        for(int z:{ready,paid,direct,first})printf(" %.6f",double(z)/n);
        puts("");
    }
}
