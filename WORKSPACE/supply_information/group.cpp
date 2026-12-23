// Keep the previous six-site comparison, add a pre-existing working pair.
#define COHORT
#include "../learning_returns/neighbours.cpp"
constexpr int sites=8;
struct Track{
    vector<double> pay[sites];
    int loose=0,small=0,big=0,joint=0,fromSmall=0;
};
Track experiment(int seed,int change,int trigger,double d){
    RNG r(seed),pairR(seed+1812544),splice(seed+4112734),response(seed+6281243);
    Site a[sites];Flight v[21];int m=0,retired=0,initial=0,n=0;
    bool occupied[sites][sites]{};
    auto start=[&](RNG& draw,int i){
        a[i].x=draw.u();a[i].s=1+.03*draw.sym();initial+=a[i].f;
    };
    auto link=[&](RNG& draw,int i,int j,double t){
        for(int k=0;k<3;k++){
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
    // Respond once per external change. A released unit never triggers a cascade.
    auto drop=[&](int i,int before,int after){
        int fall=before-after;
        if(fall<=0)return;
        bool small=fall<U;
        if(small)h.small++;else h.big++;
        if(trigger==1&&!small)return;
        if(trigger==3&&small)return;
        if(trigger==4&&fall>=U)return;
        if(trigger==5&&(before%U<=after%U))return;
        int count=0;
        for(int j=0;j<sites;j++)if(occupied[i][j]){
            if(trigger==4 && response.u()>=.8)continue;
            occupied[i][j]=false;send(i,j);count++;
        }
        h.loose+=count;h.joint+=count==2;
        if(small)h.fromSmall+=count;
    };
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
        bool intervene=!changed&&when>=7.5;
        if(intervene)when=7.5;
        if(when>15)break;
        for(auto& s:a)s.move(when-t);
        t=when;
        if(intervene){
            changed=true;
            if(change){
                withdraw(0,1);withdraw(0,5);
                if(change==2)withdraw(6,7);
                if(change>=2){
                    retired-=6*U;
                    link(splice,1,change==4?0:6,t);
                    link(splice,5,change==4?0:7,t);
                }
            }
        }else{
            if(due<0){
                int i=v[k].w,j=v[k].u;v[k]=v[--m];
                a[i].f+=U;
                if(occupied[i][j]){
                    int before=a[i].f;
                    send(i,j);
                    if(trigger)drop(i,before,a[i].f);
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
                if(trigger)drop(due,before,s.f);
                else{
                    int count=0;
                    for(int j=0;j<sites;j++)if(occupied[due][j]){
                        occupied[due][j]=false;send(due,j);count++;
                    }
                    h.loose+=count;h.joint+=count==2;h.fromSmall+=count;
                }
            }
        }
        int bal=m*U+retired+n*32;
        for(int i=0;i<sites;i++){
            int active=0;
            for(int j=0;j<sites;j++)active+=occupied[i][j];
            assert(active==a[i].f/U&&active<=2);bal+=a[i].f;
        }
        assert(bal==initial);
    }
    return h;
}
int chain(const Track& a,int t){
    int ok=0;
    for(int i=1;i<=4;i++)ok+=close(a.pay[i],a.pay[i+1],t);
    return ok==4;
}
void compare(int seed,int N,int change,int trigger,double d){
    int pre=0,late=0,both=0,ring=0,end=0,middle=0,outside=0;
    long dropped=0,together=0,selective=0;
    for(int j=0;j<N;j++){
        auto h=experiment(seed+j,change,trigger,d);
        int x=chain(h,1),y=chain(h,9);pre+=x;late+=y;both+=x*y;
        if(change==0||change==4)ring+=y&&close(h.pay[5],h.pay[0],9)&&close(h.pay[0],h.pay[1],9);
        for(int i=1;i<8;i++)for(double t:h.pay[i])if(t>=9&&t<14){
            if(i>=6)outside++;else if(i==1||i==5)end++;else middle++;
        }
        dropped+=h.loose;together+=h.joint;selective+=h.fromSmall;
        if(trigger==1||trigger==5){
            auto ref=experiment(seed+j,change,0,d);
            for(int i=0;i<sites;i++)assert(h.pay[i]==ref.pay[i]);
        }
        if(trigger==0&&j<30&&change<2){
            auto ref=simulate(seed+j,d,2,2*change);
            for(int i=0;i<L;i++){assert(ref.pay[i].size()==h.pay[i].size());for(size_t k=0;k<h.pay[i].size();k++)assert(abs(ref.pay[i][k]-h.pay[i][k])<1e-9);}
        }
    }
    printf("%d %d %.2f %d %d %d %d %d %d %.5f %.5f %.5f %.6f %.6f\n",seed,N,d,change,trigger,pre,late,both,(change==0||change==4)?ring:-1,
        end/(2.*N),middle/(3.*N),outside/(2.*N),2.*together/dropped,double(selective)/dropped);
}
int main(){
    puts("seed N d change trigger eligible late retained ring end_pay middle_pay external_pay joint_share renewal_share");
    for(int seed:{732810,882914}){
        for(int change:{0,1,2,3,4})compare(seed,3000,change,0,.3);
        for(int trigger:{1,2,3,4,5})compare(seed,3000,0,trigger,.3);
        for(int change:{2,3})compare(seed,3000,change,2,.3);
    }
    for(int change:{0,1,2,3,4})compare(7282116,2000,change,0,.4);
}
