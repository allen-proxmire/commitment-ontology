#include "score.hpp"
struct Rule{int mode;double lag=0;bool common=false;};
int main(){
    puts("seed N start size mode lag common final stable renewed change pairs singles split_same intact balanced gained lost");
    for(int seed:{218100000,219100000})for(int size:{3,5})for(int start:{0,2}){
        const int N=3000;
        for(auto rule:vector<Rule>{{2},{0},{3},{4},{5},{7},{8},{9},{10},{11,.02},{11,.08},{11,.16},{11,.32},{2,.02},{2,.08},{2,.16},{2,.32},{2,.08,true},{2,.16,true},{2,.32,true}}){
            if(start&&rule.mode!=2&&rule.mode!=11)continue;
            static int ref[N];
            int success=0,stable=0,base=0,diff=0,pairs=0,singles=0,split=0,alive=0,balanced=0,gain=0,loss=0;
            for(int j=0;j<N;j++){
                Plan p;World a(p,size,2,.4,true,seed+j,start);
                a.run(6);int subtotal=pays(a),duo=a.paired,one=a.singles;
                a.mode=rule.mode;a.gap=rule.lag;a.common=rule.common;
                World b=a;kick(b);bool good=true,ok=false;
                for(int k=0;k<=8;k++){
                    a.run(12+k*.25);b.run(12+k*.25);assert(!a.dry&&!b.dry);
                    ok=error(a,b)<=.125;good&=ok;
                }
                if(rule.mode==2&&rule.lag==0)ref[j]=ok;
                success+=ok;stable+=good;gain+=ok&&!ref[j];loss+=!ok&&ref[j];
                base+=pays(a)-subtotal;diff+=pays(b)-pays(a);
                pairs+=a.paired-duo;singles+=a.singles-one;split+=a.extra;
                int lo=20,hi=0;
                for(int i=1;i<size;i++){
                    int units=a.held[i-1][i]+a.held[i][i-1];
                    for(int k=0;k<a.m;k++)units+=p.edge(a.q[k].i,a.q[k].j)==i;
                    lo=min(lo,units);hi=max(hi,units);
                }
                alive+=lo>0;balanced+=lo==hi;
            }
            printf("%d %d %d %d %d %.2f %d %d %d %.5f %.5f %d %d %d %d %d %d %d\n",seed,N,start,size,rule.mode,rule.lag,rule.common,success,stable,double(base)/N,double(diff)/N,pairs,singles,split,alive,balanced,gain,loss);
        }
    }
}
