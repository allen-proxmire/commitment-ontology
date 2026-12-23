#define PRIOR_CONTACT
#include "rhythm.cpp"
// Start a new link with particles taken from unrelated earlier contacts.
int main(){
    puts("seed N rule prior swapped from to span_le_half mean_span mean_cos close_fraction alternating_fraction mean_A mean_B short_samples tight_near tight_alternating");
    for(int seed:{801071,912709})for(int rule:{1,0})for(int prior:{0,1,2}){
        RNG r(seed);
        const int N=5000;
        Param c{3,rule,32,.4,.2};
        Measures m[2][2];
        for(int n=0;n<N;n+=2){
            Audit log[2];
            for(int j=0;j<2;j++){
                State z=init(r,c);
                for(int i=0;i<2;i++){
                    Param first{3,1};
                    auto old=init(r,first);Noise tape(r);
                    run(old,first,1+3*r.u(),tape);
                    old.clear();
                    if(prior==1)z.p[i]=old.p[i];
                }
                if(prior==2)z.p[1].x=fmod(z.p[0].x+.5,1.);
                Noise tape(r);run(z,c,14,tape,&log[j]);
            }
            for(int s=0;s<2;s++)for(int j=0;j<2;j++){
                m[s][0].add(log[j],log[j^s],1,6);
                m[s][1].add(log[j],log[j^s],8,13);
            }
        }
        for(int s=0;s<2;s++)for(int k=0;k<2;k++){
            printf("%d %d %d %d %d %d %d",seed,N,rule,prior,s,1+7*k,6+7*k);
            m[s][k].print();
        }
    }
}
