#include "network.hpp"
// Each source tried in its own replay. A pattern rides one supply at a time.
struct Message{
    int place,load=0,slot=-1,hops=0,first=-1,last=0,parity=0,slow=0,time=0;
    void ride(const Net& a,int tick,int depart){
        if(time)return;
        if(slot>=0 && (depart>>slot&1)){
            // This leg just reached its destination before any change at this beat.
            slot=-1;
            if(place==0){time=tick;return;}
        }
        if(slot>=0)return;
        int take[M],k=0;
        for(int j=0;j<a.n;j++)if((depart>>j&1) && a.edge[j].a==place)take[k++]=j;
        if(!k)return;
        slot=take[a.draw(tick,51)%k];
        auto l=a.edge[slot];
        last=(a.busy[place]*2>=a.h);
        if(!hops){first=last;load=a.busy[place];}
        parity^=last;slow^=(l.d==2);
        hops++;place=l.b;
    }
    int observation(int which,int local)const{
        if(!time)return 0;
        switch(which){
          case 0:return 1;
          case 1:return 1+time;
          case 2:return 1+hops%3;
          case 3:return 1+last;
          case 4:return 1+parity;
          case 5:return 1+first;
          case 6:return 1+6*time+3*parity+hops%3;
          case 7:return 1+12*time+6*first+3*parity+hops%3;
          case 8:return 1+slow;
          case 9:return 1+load;
          case 10:return 1+local*17+load;
          case 11:return 1+(load>=6);
          case 12:return 1+(load>=7);
          case 13:return 1+(load>=9);
          case 14:return 1+(load>=10);
          default:return 1+(load>=11);
        }
    }
};
constexpr int methods=16,B=800,N=80000;
void scan(int d,int pairs,int wait,bool change){
    int train[methods][B][2]{},test[methods][B][2]{},success[2]{},before[2]{},high[2]{},multi[2]{};
    int equal=0,paired=0;int highBefore[2]{};
    for(int i=0;i<2*N;i++){
        Net a(810001+i,d,pairs,16,80);
        a.prep();
        Message z[2]={{4},{5}};
        int local=a.busy[0];int direct[2]={999,999};
        for(int t=1;t<=endBeat+wait;t++){
            int depart=0;
            for(int j=0;j<a.n;j++){
                if(a.edge[j].d==1)depart|=1<<j;
                for(auto &p:z)if(p.slot==j)assert(p.place==a.edge[j].b);
            }
            if(t==wait+1)local=a.busy[0];
            a.advance(t,change && t>wait);
            if(t<=wait)continue;
            for(int u=0;u<2;u++){
                z[u].ride(a,t-wait,depart);
                if(a.direct()>>(4+u)&1)direct[u]=min(direct[u],t-wait);
            }
            if(z[0].time && z[1].time)break;
        }
        a.check();
        auto &data=i<N?train:test;
        for(int u=0;u<2;u++){
            auto &p=z[u];
            for(int q=0;q<methods;q++)data[q][p.observation(q,local)][u]++;
            if(i>=N && p.time){
                success[u]++;before[u]+=p.time<=direct[u];highBefore[u]+=p.time<=direct[u] && p.first;high[u]+=p.first;multi[u]+=p.hops>=2;
            }
        }
        if(i>=N && z[0].time && z[1].time){
            paired++;equal+=z[0].observation(7,local)==z[1].observation(7,local);
        }
    }
    printf("%d %d %d %d",d,pairs,wait,change);
    for(int u=0;u<2;u++)printf(" %d %d %d %d",success[u],before[u],high[u],multi[u]);
    printf(" %d %d %d %d",paired,equal,highBefore[0],highBefore[1]);
    // Equal-prior classification of received patterns only. Use training likelihoods.
    for(int q=0;q<methods;q++){
        long long n0=N-train[q][0][0],n1=N-train[q][0][1];
        double score=0;
        for(int k=1;k<B;k++){
            long long v=train[q][k][0]*n1-train[q][k][1]*n0;
            for(int u=0;u<2;u++)score+=(v==0?.5:double((v<0)==u))*test[q][k][u]/success[u];
        }
        printf(" %.5f",score/2);
    }
    puts("");
}
#ifndef REPLAY
int main(){
    puts("distance pairs wait switches old_delivered old_before old_high old_multi fresh_delivered fresh_before fresh_high fresh_multi both same_full high_before_old high_before_fresh blank time hop3 last parity first time_hop_parity time_hop_parity_first slow_parity exact_load joint_load ge6 ge7 ge9 ge10 ge11");
    for(int d:{2,4})for(int pairs:{1,2}){
        scan(d,pairs,0,true);scan(d,pairs,16,true);scan(d,pairs,0,false);
    }
}
#endif
