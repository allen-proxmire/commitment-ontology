#include "travel.hpp"
#include <vector>
struct Rule{
    int pass[3]{},direct[3]{},now[3]{};
    void flip(int k){
        int i=k/8,bit=1<<(k%8);
        int &p=pass[i%3],&d=direct[i%3],&n=now[i%3];
        if(i<3){p^=bit;n&=~bit;}
        else if(i<6)d^=bit;
        else{n^=bit;p&=~bit;}
    }
    void print()const{for(int j=0;j<3;j++)printf(" %d,%d,%d",pass[j],direct[j],now[j]);puts("");}
};
using Result=array<double,6>;
Path setup(int id,int style,int reserve=320){
    Path a(id,.5,255);a.arm=4+(a.arm-4)/3;layout(a,id,style);a.reserve=reserve;a.mode=1;
    a.sampleTime=a.arm;a.simulate();a.sampleTime=-1;return a;
}
Result play(Path z,const Rule& r){
    z.menu=true;
    for(int i=0;i<25;i++){
        int k=i<12?0:(i<14?1:2);
        z.pass[i]=r.pass[k];z.direct[i]=r.direct[k];z.now[i]=r.now[k];
    }
    z.simulate();
    return {{double(z.pays[0]),double(z.pays[1]),double(z.pays[2]),double(z.hits),double(z.bills),double(z.limited)}};
}
struct Training{
    vector<Path> data[4];Result base[4]{};
    int n;
    Training(int seed,int count):n(count){
        for(int l=0;l<4;l++){
            int style=l==0?0:l+1;
            for(int j=0;j<count;j++){
                data[l].push_back(setup(seed+j,style));
                auto v=play(data[l].back(),Rule{});
                for(int i=0;i<6;i++)base[l][i]+=v[i];
            }
        }
    }
    double score(const Rule& r)const{
        double penalty=0;
        for(int l=0;l<4;l++){
            Result tot{};
            for(auto& a:data[l]){
                auto v=play(a,r);
                for(int i=0;i<6;i++)tot[i]+=v[i];
            }
            for(int i=0;i<4;i++)penalty+=exp(-70*(tot[i]-base[l][i])/n);
            penalty+=100*tot[5];
        }
        return -penalty;
    }
};
#ifndef SUPPORT
int main(){
    Training screen(160610000,1000),choose(162510000,4000);
    Rule top{};double selected=choose.score(top);
    puts("round train validation low middle high (pass,direct,now)");
    for(int start=0;start<2;start++){
        Rule r{};
        if(start){r.pass[0]=7;for(int& k:r.direct)k=128;}
        double old=screen.score(r);
        for(int it=0;it<=9;it++){
            double y=choose.score(r);
            printf("%d %.5f %.5f",it,old,y);r.print();
            if(y>selected){selected=y;top=r;}
            if(it==9)break;
            Rule next=r;double best=old;
            for(int k=0;k<72;k++){
                Rule v=r;v.flip(k);
                double s=screen.score(v);
                if(s>best){next=v;best=s;}
            }
            if(best<=old)break;
            r=next;old=best;
        }
    }
    printf("selected");top.print();
    puts("layout reserve seed N baseA baseB baseC hits dA SE dB SE dC SE dhits SE dbills SE dstopped SE dtotal SE");
    for(int style:{0,1,2,3,4,5})for(int reserve:{288,320,352}){
        if(reserve!=320&&style!=0&&style!=2)continue;
        for(int seed:{164910000,166110000}){
            int n=15000;double diff[7]{},sq[7]{},base[6]{};
            for(int id=seed;id<seed+n;id++){
                auto z=setup(id,style,reserve);
                auto a=play(z,Rule{}),b=play(z,top);double sum=0;
                for(int k=0;k<6;k++){
                    double d=b[k]-a[k];diff[k]+=d;sq[k]+=d*d;base[k]+=a[k];
                    if(k<3)sum+=d;
                }
                diff[6]+=sum;sq[6]+=sum*sum;
            }
            printf("%d %d %d %d",style,reserve,seed,n);
            for(int k=0;k<4;k++)printf(" %.6f",base[k]/n);
            for(int k=0;k<7;k++)printf(" %.6f %.6f",diff[k]/n,sqrt(max(0.,sq[k]/n-pow(diff[k]/n,2))/(n-1)));
            puts("");
        }
    }
}
#endif
