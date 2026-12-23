#include "route.hpp"
int main(){
    puts("seed p offer bin n immediate wait");
    for(double p:{.125,.25,.375,.5,.625,.75,.875}){
        int n[3][8]{},y[3][8][2]{};
        for(int i=0;i<10000;i++){
            for(int j=1;j<=3;j++){
                Path z(11041+i,p,256);
                // Random history before target choice, matched draws in either continuation.
                z.simulate();
                if(z.choices<j)continue;
                int b=z.cell[j];n[j-1][b]++;
                for(int a=0;a<2;a++){
                    Path v(11041+i,p,256);v.forceAt=j;v.forceValue=a;
                    v.simulate();
                    assert(v.cell[j]==b);
                    y[j-1][b][a]+=v.use[j];
                }
            }
        }
        for(int j=0;j<3;j++)for(int b=0;b<8;b++)
            printf("11041 %.3f %d %d %d %.6f %.6f\n",p,j+1,b,n[j][b],y[j][b][0]/double(n[j][b]),y[j][b][1]/double(n[j][b]));
    }
}
