#define PROBE
#include "crowd.cpp"
// Ask for vacancy at planned, common times. Actual traffic continues uninterrupted.
int main(){
    puts("seed rivals units starts initially_empty_unready offset planned natural_open reflected_open gained lost no_feedback predicted mistakes");
    for(int seed:{177680000,179320000})for(int n:{2,3,5,9,16})for(int units:{1,3}){
        int N=5000,eligible=0,rows[4][8]{};
        double offset[]={-.1,.1,.5,1.1};
        for(int id=seed;id<seed+N;id++){
            double tape[17][2][64];
            Star s(n,units,.4,id,tape);
            vector<double> ignored;
            bool found=s.next(4,10,ignored);assert(found);
            if(s.held[0]>=0||s.a[0].x>=1-eps)continue;
            eligible++;Window w(s.a[0]);
            Star r=s,forecast=s;double t=s.now;
            vector<double> a;
            // Include every leaf after initial contact, including leaf 1.
            bool paused=false;
            do{
                paused=forecast.next(t,t+.64,a,true);
                if(paused)a.push_back(forecast.now-t);
            }while(paused);
            s.take(0,1);r.take(0,1,true);
            for(int k=0;k<4;k++){
                double h=w.tau*(1+offset[k]*w.alpha);
                bool test=h<.64&&h<w.horizon;
                bool pred=test&&w.helps(a,h);
                s.next(INF,t+h,ignored);r.next(INF,t+h,ignored);
                s.check();r.check();
                bool x=s.held[0]<0,y=r.held[0]<0;
                int *p=rows[k];p[0]++;p[1]+=x;p[2]+=y;p[3]+=x&&!y;p[4]+=!x&&y;
                p[5]+=test;p[6]+=pred;p[7]+=test&&(pred!=(x&&!y));
            }
        }
        for(int k=0;k<4;k++){
            printf("%d %d %d %d %d %.1f",seed,n-1,units,N,eligible,offset[k]);
            for(int v:rows[k])printf(" %d",v);
            puts("");assert(!rows[k][7]);
        }
    }
}
