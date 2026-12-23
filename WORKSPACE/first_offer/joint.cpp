#define main previous_search
#include "welfare.cpp"
#undef main
// Search for improvements across all four mean outcomes, including accepted offers.
struct Mix{int mask,low,high,send;};
Row play(Path z,Mix p){
    z.low=p.low*32;z.high=p.high*32;
    return run(z,{0,p.mask,p.send});
}
double minGain(Row v,Row ref){
    double s=1.e9;
    for(int i=0;i<4;i++)s=min(s,v.y[i]-ref.y[i]);
    return s;
}
#ifndef TRANSFER
int main(){
    vector<Mix> candidates;
    for(int low:{0,11,13})for(int high:{12,14,18})if(low<high)
        for(int j:{0,128,192})for(int mask:{0,1,2,3,4,6,7,8,12,14,15,16,24,28,32,48,64,96,128,129,192,224,240,252,255})
            candidates.push_back({mask,low,high,j});
    Mix keep={0,0,0,0};
    for(int style:{0,2})for(int setting:{0,1}){
        vector<Row> rows(candidates.size());Row ref;
        for(int id=129450000;id<129454000;id++){
            auto z=start(id,style,setting);ref.include(play(z,keep));
            for(size_t j=0;j<rows.size();j++)rows[j].include(play(z,candidates[j]));
        }
        int best=-1,better=0;
        for(size_t j=0;j<rows.size();j++){
            double score=minGain(rows[j],ref);
            better+=score>0;
            if(best<0||score>minGain(rows[best],ref))best=j;
        }
        auto p=candidates[best];
        printf("layout %d setting %d candidates %zu improved %d mask %d low %d high %d send %d training_min %.6f\n",
            style,setting,rows.size(),better,p.mask,p.low,p.high,p.send,minGain(rows[best],ref)/4000);
        puts("seed baseline_A B C hits deltaA SE dB SE dC SE dhits SE dTotal SE dbills SE");
        for(int seed:{131070000,133250000}){
            Metric m[6];Row b;int n=20000;
            for(int i=seed;i<seed+n;i++){
                Path z=start(i,style,setting);
                Row a=play(z,keep),v=play(z,p);
                assert(!a.y[5]&&!v.y[5]);
                b.include(a);
                for(int j=0;j<4;j++)m[j].add(v.y[j]-a.y[j]);
                m[4].add(v.sum()-a.sum());m[5].add(v.y[4]-a.y[4]);
            }
            printf("%d",seed);for(int j=0;j<4;j++)printf(" %.6f",b.y[j]/n);
            for(auto d:m)d.print(n);
            puts("");
        }
    }
    return 0;
}
#endif
