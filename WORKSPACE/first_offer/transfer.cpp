#define TRANSFER
#include "joint.cpp"
#undef main
int main(){
    puts("style reserve seed rule dA SE dB SE dC SE dhits SE dsum SE baseline_sum baseline_hits stopped");
    for(int style:{0,2,3,4})for(int reserve:{256,320,384}){
        if(style>2&&reserve!=320)continue;
        for(int seed:{135720000,137240000}){
            int n=10000;
            Metric m[3][5];int stopped[3]{};double total=0,hits=0;
            for(int id=seed;id<seed+n;id++){
                auto z=start(id,style,1);z.reserve=reserve;
                Row a=play(z,{0,0,0,0});
                total+=a.sum();hits+=a.y[3];
                for(int k=0;k<3;k++){
                    Row v=play(z,{k==1?0:7,0,12,k==0?0:128});
                    stopped[k]+=v.y[5]||a.y[5];
                    for(int j=0;j<4;j++)m[k][j].add(v.y[j]-a.y[j]);
                    m[k][4].add(v.sum()-a.sum());
                }
            }
            for(int k=0;k<3;k++){
                printf("%d %d %d %d",style,reserve,seed,k);
                for(auto d:m[k])d.print(n);
                printf(" %.6f %.6f %d\n",total/n,hits/n,stopped[k]);
            }
        }
    }
}
