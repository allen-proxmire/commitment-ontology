#define SUPPORT
#include "local.cpp"
int main(){
    puts("layout reserve rule N base_renew base_hits dA SE dB SE dC SE dhits SE dtotal SE stops");
    for(int style:{0,2,3,4,5})for(int reserve:{288,320,352}){
        const int n=12000;
        double sum[4][5]{},sq[4][5]{},renew=0,hits=0;
        int stops[4]{};
        Rule candidate[4];
        candidate[0].now[0]=3;candidate[0].now[2]=71;
        for(int j=0;j<3;j++){candidate[1].now[j]=3;candidate[2].now[j]=71;candidate[3].now[j]=255;}
        for(int id=181620000;id<181620000+n;id++){
            auto a=setup(id,style,reserve);auto base=play(a,Rule{});
            renew+=base[0]+base[1]+base[2];hits+=base[3];
            for(int k=0;k<4;k++){
                auto v=play(a,candidate[k]);stops[k]+=base[5]||v[5];
                for(int j=0;j<5;j++){
                    double d=j==4?v[0]+v[1]+v[2]-base[0]-base[1]-base[2]:v[j]-base[j];
                    sum[k][j]+=d;sq[k][j]+=d*d;
                }
            }
        }
        for(int k=0;k<4;k++){
            printf("%d %d %d %d %.6f %.6f",style,reserve,k,n,renew/n,hits/n);
            for(int j=0;j<5;j++)printf(" %.6f %.6f",sum[k][j]/n,sqrt(max(0.,sq[k][j]/n-pow(sum[k][j]/n,2))/(n-1)));
            printf(" %d\n",stops[k]);
        }
    }
}
