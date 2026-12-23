#define TRIAL_ONLY
#include "lane.cpp"
int main(){
    puts("policy initial jitter_percent delay n_runs phase_start_33_96 phase_last8 phase_first_arrival first_winner_from_position switch combined_bit_33_96");
    for(int scenario=0;scenario<=6;scenario++)for(int delay:{1,2,3,4,5,6,7,8,9,11,16,31,32,33,64}){
        int jitter=scenario==3?1:scenario==4?10:0;
        bool credit=scenario!=1;
        int bit=0,n=0,mid=0,end=0,opening=0,winner=0,turns=0,pairs=0;
        mt19937 gen(528224);
        for(int sample=0;sample<256;sample++){
            int a=gen()%114,c=gen()%114,b=gen()%108,p=gen()%3,o=gen()%2,ptr=gen()%5;
            unsigned seed=gen();
            for(int h:{0,1})for(int rev:{0,1}){
                int da=3,dc=3;
                if(scenario==2 && h)(rev?da:dc)=1;
                if(scenario==5)da=dc=1;
                if(scenario==6){da=gen()%2?3:1;dc=gen()%2?3:1;}
                Trial t;
                t.run(rev?c:a,rev?a:c,b,o^rev,p,ptr,h,da,dc,delay,credit,jitter,seed);
                auto guess=[&](int k){return t.logs[k].pos==(2*(delay+1))%3;};
                for(int i=32;i<96;i++){
                    mid+=guess(i)==h;
                    bit+=guess(i)==(h^(da!=dc));
                    winner+=guess(i)==t.wins[0];
                }
                opening+=guess(0)==h;
                for(int i=t.pay-8;i<t.pay;i++)end+=guess(i)==h;
                turns+=t.turns;pairs+=t.draws-2;n++;
            }
        }
        printf("%s %s %d %d %d %.6f %.6f %.6f %.6f %.6f %.6f\n",credit?"credit":"early",
            scenario==2?"matched":scenario==5?"both_low":scenario==6?"random":"both_high",jitter,delay,n,
            double(mid)/n/64,double(end)/n/8,double(opening)/n,double(winner)/n/64,double(turns)/pairs,double(bit)/n/64);
    }
}
