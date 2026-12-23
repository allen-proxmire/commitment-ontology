#define ADAPT_GATE
#include "initiate.cpp"
int main(){
    puts("adapt fixed_stock offset seed N launch fixed_phase rule t_min t_mean t_max neither high_only low_only both accuracy");
    for(int seed:{113215,729122})for(bool fixed:{false,true})for(double w:{0.,.25,1.,2.})for(bool adapt:{false,true}){
        printf("%d %d %.2f ",adapt,fixed,w);local(12000,seed,0,0,1,w,adapt,fixed);
    }
}
