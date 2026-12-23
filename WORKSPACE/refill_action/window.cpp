#define main action_main
#include "action.cpp"
#undef main
int main(){
    puts("style seed cost duration guard baseline_hits early_hits limited_ref limited_early dh SE dA SE dB SE dC SE dTotal SE A_intake SE B_intake SE");
    for(int style:{0,2})for(int seed:{85104000,86528000})for(int k:{0,1,2}){
        double duration=k==0?2:5;
        int cost=k==2?16:32,n=10000;Diff dif[7];double base=0,act=0;
        int stopped=0,limited=0;
        for(int i=seed;i<seed+n;i++){
            Path a(i,.5,255,cost);layout(a,i,style);
            a.arm=4+(a.arm-4)/(k==0?6:3);
            Path b=a;b.early=192;b.mode=1;
            if(k==1)a.guard=b.guard=true;
            a.simulate(duration);b.simulate(duration);
            limited+=a.limited;stopped+=b.limited;
            base+=a.hits;act+=b.hits;
            dif[0].add(b.hits-a.hits);
            int total=0;
            for(int j=0;j<3;j++){
                int d=b.pays[j]-a.pays[j];total+=d;dif[j+1].add(d);
            }
            dif[4].add(total);
            for(int j=0;j<2;j++)dif[5+j].add(b.takes[j]-a.takes[j]);
        }
        printf("%d %d %d %.1f %d %.6f %.6f %d %d",style,seed,cost,duration,k==1,base/n,act/n,limited,stopped);
        for(auto d:dif)d.print(n);
        puts("");
    }
}
