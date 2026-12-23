#include "network.hpp"
Start create(mt19937& g){
    return {int(g()%114),int(g()%114),int(g()%108),int(g()%2),int(g()%3),int(g()%5),int(g()%2),int(1+2*(g()%2)),int(1+2*(g()%2)),unsigned(g())};
}
struct Effect{
    double n=0,when=0,first=0,by8=0,by32=0,by80=0,counts=0,members=0;
    void add(const Link& a,const Link& b){
        n++;bool w=false,t=false;int ca=0,cb=0;
        for(int i=0;i<80;i++){
            w|=a.draws.at(i).who!=b.draws.at(i).who;
            t|=a.draws.at(i).t!=b.draws.at(i).t;
            if(!i)first+=w;
            ca+=a.draws[i].who;cb+=b.draws[i].who;
            if(i==7){
                by8+=w;when+=t;counts+=ca!=cb;members+=(ca==0)!=(cb==0) || (ca==8)!=(cb==8);
            }
            if(i==31)by32+=w;
        }
        by80+=w;
    }
    void show(){for(double v:{when,first,by8,by32,by80,counts,members})printf(" %.6f",v/n);}
};
int main(){
    puts("order gate wear n different_tanks different_parity | natural time8 first winner8 winner32 winner80 count8 members8 | tank_only same | both_drained same");
    for(int order:{0,1,2,3})for(int gate:{0,1})for(int wear:{0,1}){
        mt19937 g(715302);
        Effect total,tank,cleared;
        int odd=0,diff=0;
        for(int i=0;i<1024;i++){
            Start old=create(g),fresh=create(g);
            old.da=old.dc=3;old.h=0;Receiver start{old.b,old.p,old.ptr,0};
            Options k;
            Link lo(old,start,k);
            old.h=1;(i%2?old.da:old.dc)=1;
            Link hi(old,start,k);
            k.fastOrder=order;k.gate=gate;
            int speed=5+2*fresh.h,gap=(113-max(fresh.a,fresh.c))/speed;
            fresh.a+=gap*speed;fresh.c+=gap*speed;
            Receiver u=lo.z,v=hi.z;
            for(auto a:{&u,&v})for(int t=0;t<gap;t++){
                a->pos=(a->pos+1)%3;
                if(a->b<108)a->b+=3;
                if(wear && a->tank)a->tank--;
            }
            diff+=u.tank!=v.tank;odd+=u.tank%2!=v.tank%2;
            Receiver hybrid=i%2?u:v;
            hybrid.tank=i%2?v.tank:u.tank;
            Link a(fresh,u,k),b(fresh,v,k),c(fresh,hybrid,k);
            total.add(a,b);tank.add(i%2?a:b,c);
            u.tank=v.tank=0;
            Link d(fresh,u,k),e(fresh,v,k);
            cleared.add(d,e);
        }
        printf("%d %d %d 1024 %.6f %.6f",order,gate,wear,diff/1024.,odd/1024.);
        total.show();tank.show();cleared.show();puts("");
    }
}
