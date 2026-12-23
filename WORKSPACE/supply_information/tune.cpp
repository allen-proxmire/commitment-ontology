#include "travel.hpp"
// Initial screen on the changing schedule. Keep all starts, including budget stops.
int main(){
    puts("mask low_threshold high_threshold split hits_per_start");
    const int N=1200;
    for(int mask=0;mask<=259;mask++){
        if(mask==256||mask==257||mask==258)continue;
        for(int lo=0;lo<(mask==259?9:1);lo++)for(int hi=0;hi<(mask==259?9:1);hi++){
            if(mask==259&&lo==hi)continue;
            for(int split:{160,320,480}){
                if(mask!=259&&split!=160)continue;
                double hits=0;
                for(int i=0;i<N;i++){
                    Path a(26773100+i,.5,mask);
                    layout(a,26773100+i,2);
                    a.lowcut=lo;a.cutoff=hi;a.split=split;
                    a.simulate();hits+=a.hits;
                }
                printf("%d %d %d %d %.6f\n",mask,lo,hi,mask==259?split:0,hits/N);
            }
        }
    }
}
