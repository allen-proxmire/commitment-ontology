#define FILTER_TEST
#include "compatible.cpp"
constexpr int R=100000;
void test(int d,int length,int limit,int rule){
    int won=0,lost=0,tied=0,checks=0,veto=0,old=0,fresh=0,early=0,renew=0;
    for(int i=0;i<R;i++){
        Net a(1890000+i,d,2,16,80);
        int degree[M]{},fuel[M]{},front[M]{},loaded[M]{};
        for(int j=0;j<a.n;j++){degree[a.edge[j].a]++;degree[a.edge[j].b]++;}
        a.prep();
        Trace v[M];
        for(int u=0;u<M;u++){
            int source=rule==3 && (u==4 || u==5)?9-u:u;
            v[u]=window(a,source);fuel[u]=64;
        }
        int x=999,y=999;
        for(int t=1;t<=64;t++){
            for(int j=0;j<a.n;j++)front[j]=a.edge[j].d==1;
            a.step(t,true,[&](int u,int j,int k,int s,int z){
                if(t>limit || !loaded[j] || !loaded[k] || degree[s]!=2 || degree[z]!=2)return true;
                assert(fuel[u]>0);fuel[u]--;checks++;
                bool pass=fits(v[s],v[z],length,rule==2);
                if(rule==4)pass=fits(v[s],v[z],length,1)||fits(v[s],v[z],length,-1)||pass;
                veto+=!pass && rule!=0;
                return pass || rule==0;
            });
            for(int j=0;j<a.n;j++)if(front[j])loaded[j]=1;
            int mask=a.direct();if(mask&16)x=min(x,t);if(mask&32)y=min(y,t);
        }
        a.check();won+=x<y;lost+=y<x;tied+=x==y && x<=64;
        old+=x<=64;fresh+=y<=64;early+=x<=8;renew+=(a.direct()>>4)&1;
    }
    printf("%d %d %d %d %d %d %d %d %d %d %d %d %d %d\n",d,length,limit,rule,won,lost,tied,R-won-lost-tied,old,fresh,early,renew,checks,veto);
}
int main(){
    setup();puts("distance length use_until rule old_first fresh_first tie none ever_old ever_fresh old_by8 old_at64 reads vetoes");
    for(int d:{2,4}){
        test(d,16,64,0);
        for(int len:{4,8,12,16})test(d,len,64,1);
        for(int t:{4,8,16})test(d,16,t,1);
        for(int r:{2,3,4})test(d,16,64,r);
    }
}
