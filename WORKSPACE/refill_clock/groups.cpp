// Adapted from ../supply_information/group.cpp. The extra pair is independent
// until a replacement. The withdrawal tests use just the intact ring for scoring.
#define COHORT
#include "../learning_returns/neighbours.cpp"
constexpr int sites=8;
struct Track{
    vector<double> pay[sites];
    int dips=0,falseDrops=0,falseUnits=0,renewals=0;
};
Track experiment(int seed,int change,double d,int amount=0,int trigger=0,int repeats=0){
    RNG r(seed),pairR(seed+1812544),splice(seed+4112734),times(seed+6281243);
    Site a[sites];Flight v[21];int m=0,retired=0,initial=0,n=0;
    bool occupied[sites][sites]{};
    auto start=[&](RNG& draw,int i){
        a[i].x=draw.u();a[i].s=1+.03*draw.sym();initial+=a[i].f;
    };
    auto link=[&](RNG& draw,int i,int j,double t,int count=3){
        for(int k=0;k<count;k++){
            int u=i,w=j;if(draw.u()<.5)swap(u,w);
            v[m++]={u,w,t+d*(1+.2*draw.sym())*draw.u()};
        }
    };
    for(int i=0;i<L;i++){start(r,i);link(r,i,(i+1)%L,0);}
    start(pairR,6);start(pairR,7);link(pairR,6,7,0);
    initial+=m*U;
    vector<mt19937_64> noise;
    for(int i=0;i<12;i++)noise.emplace_back(r.g());
    for(int i=0;i<8;i++)noise.emplace_back(pairR.g());
    double t=0;
    auto send=[&](int i,int j){
        int q=2*i+((i+1)%6==j);
        if(i>=6||j>=6){
            if(i>=6&&j>=6)q=i+6;
            else if(i==6||j==6)q=14+(j==6);
            else q=16+(j==7);
        }
        assert(m<21 && a[i].f>=U);
        a[i].f-=U;
        v[m++]={i,j,t+d*(.8+.4*((noise[q]()>>11)*0x1p-53))};
    };
    Track h;
    // 0 sees renewal directly. 1 uses any small fall, 2 exact size,
    // 3 also requires first eighth of cycle, 4 requires an exact reset.
    auto drop=[&](int i,int before,bool renewal){
        int fall=before-a[i].f;
        assert(fall>0);
        bool release=trigger==0 ? renewal : trigger==1 ? fall<U :
            fall==32 && (trigger==2 || (trigger==3 ? a[i].x<.125 : a[i].x==0));
        if(renewal)assert(release);
        if(!release)return;
        if(i<L && !renewal)h.falseDrops++;
        for(int j=0;j<sites;j++)if(occupied[i][j]){
            if(i<L && !renewal)h.falseUnits++;
            occupied[i][j]=false;send(i,j);
        }
    };
    double dip[sites],plan[sites][4]{};
    int held[sites]{},index[sites]{};
    for(int i=0;i<sites;i++){
        for(int j=0;j<repeats;j++)plan[i][j]=(repeats==1?9.:2.+3*j)+2*times.u();
        dip[i]=i<L&&repeats?plan[i][0]:INF;
    }
    auto withdraw=[&](int u,int w){
        int was=retired;
        for(int k=0;k<m;)if((v[k].u==u&&v[k].w==w)||(v[k].u==w&&v[k].w==u)){
            retired+=U;v[k]=v[--m];
        }else k++;
        for(int i:{u,w}){
            int j=u+w-i;
            if(occupied[i][j]){occupied[i][j]=false;a[i].f-=U;retired+=U;}
        }
        assert(retired==was+3*U);
    };
    bool changed=false;
    while(t<15){
        int k=0;for(int j=1;j<m;j++)if(v[j].eta<v[k].eta)k=j;
        double when=v[k].eta;int due=-1;
        for(int i=0;i<sites;i++)if(a[i].f>=U){
            double next=t+(1-a[i].x)/a[i].rate();
            if(next<when){when=next;due=i;}
        }
        int work=-1;
        for(int i=0;i<L;i++)if(dip[i]<when){when=dip[i];work=i;}
        bool intervene=!changed&&when>=7.5;
        if(intervene)when=7.5;
        if(when>15)break;
        for(auto& s:a)s.move(when-t);
        t=when;
        if(intervene){
            changed=true;
            if(change){
                withdraw(0,1);withdraw(0,5);
                if(change!=1)withdraw(6,7);
                // Common first two triples for levels 1,2,3,5,6.
                int per=change==4?2:3;
                link(splice,1,6,t,per);link(splice,5,7,t,per);
                retired-=2*per*U;
                if(change==2||change==4){
                    link(splice,6,7,t,per);retired-=per*U;
                }
                if(change==3||change==6){
                    bool side=splice.u()<.5;
                    if(change==3){
                        link(splice,1,6,t,1+side);link(splice,5,7,t,2-side);
                    }else{
                        // Add one to each end and one to an existing central edge.
                        link(splice,1,6,t,1);link(splice,5,7,t,1);
                        link(splice,2+side,3+side,t,1);
                    }
                    retired-=3*U;
                }
                assert(retired==((change==4||change==5)?3:0)*U);
            }
        }else if(work>=0){
            int i=work;
            if(held[i]){
                a[i].f+=held[i];held[i]=0;
                dip[i]=++index[i]<repeats?plan[i][index[i]]:INF;
            }else{
                int before=a[i].f;
                assert(before%U>=amount+32);
                held[i]=amount;a[i].f-=amount;
                dip[i]=t+.05;h.dips++;drop(i,before,false);
            }
        }else{
            if(due<0){
                int i=v[k].w,j=v[k].u;v[k]=v[--m];
                a[i].f+=U;
                if(occupied[i][j]){
                    int before=a[i].f;
                    send(i,j);
                    drop(i,before,false);
                }else{
                    occupied[i][j]=true;
                    if(a[i].x>=1-eps)due=i;
                }
            }
            if(due>=0){
                auto& s=a[due];
                int before=s.f;
                assert(s.f%U>=32);s.f-=32;s.x=0;s.n++;n++;
                h.pay[due].push_back(t);
                if(due<L)h.renewals++;
                drop(due,before,true);
            }
        }
        int bal=m*U+retired+n*32;
        for(int i=0;i<sites;i++){
            int active=0;
            for(int j=0;j<sites;j++)active+=occupied[i][j];
            assert(active==a[i].f/U&&active<=2);bal+=a[i].f+held[i];
        }
        assert(bal==initial);
    }
    assert(h.dips==repeats*L);
    for(int i=0;i<sites;i++)assert(!held[i]);
    return h;
}
int chain(const Track& a,int t){
    int ok=0;
    for(int i=1;i<=4;i++)ok+=close(a.pay[i],a.pay[i+1],t);
    return ok==4;
}
int ring(const Track& a){
    return chain(a,9)&&close(a.pay[5],a.pay[0],9)&&close(a.pay[0],a.pay[1],9);
}
void compare(int seed,int N,double d){
    int eligible=0,again[7]{},win[7]{},loss[7]{};
    for(int j=0;j<N;j++){
        auto ref=experiment(seed+j,0,d);
        if(!chain(ref,1))continue;
        eligible++;
        int y[7]={chain(ref,9)};
        for(int c=1;c<7;c++){
            auto h=experiment(seed+j,c,d);
            assert(chain(h,1));
            y[c]=chain(h,9);
        }
        for(int c=0;c<7;c++){
            int base=(c==4||c==5)?4:2;
            again[c]+=y[c];win[c]+=y[c]&&!y[base];loss[c]+=!y[c]&&y[base];
        }
    }
    for(int c=0;c<7;c++)printf("%d %d %.2f %d %d %d %d %d\n",
        seed,N,d,c,eligible,again[c],win[c],loss[c]);
}
void noiseTest(int seed,int n,int amount,int times){
    int count[5]{},gain[5]{},lost[5]{},dips=0,wrong[5]{},units[5]{},renew[5]{};
    for(int j=0;j<n;j++){
        auto ref=experiment(seed+j,0,.3,amount,0,times);
        dips+=ref.dips;
        for(int k=0;k<5;k++){
            auto h=k?experiment(seed+j,0,.3,amount,k,times):ref;
            if(k==4||(amount!=32&&k>=2)||!amount)
                for(int i=0;i<L;i++)assert(ref.pay[i]==h.pay[i]);
            int ok=ring(h);
            count[k]+=ok;gain[k]+=ok&&!ring(ref);lost[k]+=!ok&&ring(ref);
            wrong[k]+=h.falseDrops;units[k]+=h.falseUnits;renew[k]+=h.renewals;
        }
    }
    for(int k=0;k<5;k++)printf("%d %d %d %d %d %d %d %d %d %d %d %d\n",
        seed,n,amount,times,k,dips,wrong[k],units[k],renew[k],count[k],gain[k],lost[k]);
}
int main(){
    puts("seed starts d change eligible retained gains losses");
    for(int seed:{732810,882914})compare(seed,3000,.30);
    compare(7282116,2000,.40);
    puts("seed starts size repeats gate dips false_detections false_units renewals ring gains losses");
    for(int seed:{732810,882914}){
        noiseTest(seed,3000,0,0);
        noiseTest(seed,3000,32,1);
        for(int size:{8,32,64})noiseTest(seed,3000,size,4);
    }
}
