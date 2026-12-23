#include "feedback.hpp"
// Stop at first lost feed or loss of C's operating reserve. Never subsidize a run.
int main(){
    puts("seed N units cost position arm broken reserve_crossing completed_16 completed_28 mean_confirmed");
    for(int u:{3,4})for(int cost:{2,4,32})for(double p:{.125,.5,.875})for(int choice:{0,1}){
        int seed=808913,N=1000,lost=0,shortage=0,n16=0,n28=0,sum=0;
        for(int j=0;j<N;j++){
            World w(seed+j,u,1,p,cost);
            int done=0;
            for(int i=0;i<28;i++){
                w.attempt(i<16?(i+j)%2:choice);
                if(w.broken){lost++;break;}
                if(w.limited){shortage++;break;}
                done++;
            }
            sum+=done;n16+=done>=16;n28+=done==28;
        }
        assert(lost+shortage+n28==N);
        printf("%d %d %d %d %.3f %d %d %d %d %d %.4f\n",seed,N,u,cost,p,choice,lost,shortage,n16,n28,double(sum)/N);
    }
}
