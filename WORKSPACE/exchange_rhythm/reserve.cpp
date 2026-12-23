#define SUPPORT
#include "../opening_window/local.cpp"
int main(){
    puts("layout guard N wait_stops policy_stops completed wait_A wait_B wait_C wait_hits dA SE dB SE dC SE dhits SE dtotal SE");
    Rule policy{};policy.now[0]=3;policy.now[2]=71;
    for(int l=0;l<6;l++)for(int g:{288,320,352,1,2}){
        int a=0,b=0,n=0,N=15000;
        double base[4]{},sum[5]{},sq[5]{};
        for(int i=0;i<N;i++){
            Path z=setup(197100000+i,l,g);
            if(g<3)z.rounds=g;
            auto x=play(z,Rule{}),y=play(z,policy);
            a+=x[5];b+=y[5];if(x[5]||y[5])continue;
            n++;
            for(int k=0;k<5;k++){
                double d=k==4?y[0]+y[1]+y[2]-x[0]-x[1]-x[2]:y[k]-x[k];
                if(k<4)base[k]+=x[k];
                sum[k]+=d;sq[k]+=d*d;
            }
        }
        printf("%d %d %d %d %d %d",l,g,N,a,b,n);
        for(double f:base)printf(" %.6f",f/n);
        for(int j=0;j<5;j++)printf(" %.6f %.6f",sum[j]/n,sqrt((sq[j]/n-pow(sum[j]/n,2))/(n-1)));
        puts("");
    }
}
