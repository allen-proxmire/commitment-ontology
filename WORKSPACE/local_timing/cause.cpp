#define TABLE_ONLY
#include "read.cpp"
int main(){
    puts("seed N policy first_open paired_open changed_bin changed_time second_before_possible second_before_actual before_changed closed_changes");
    for(int seed:{1280020,1346012})for(int policy:{0,255,252}){
        int open=0,eligible=0,changed=0,moved=0,before=0,direct=0,violate=0,closed=0;
        for(int i=0;i<10000;i++){
            Path a(seed+i,.5,policy),b=a;b.reflectFirst=true;
            a.simulate();b.simulate();
            assert(a.use[1]==b.use[1]&&a.firstArrival==b.firstArrival);
            open+=a.use[1];
            if(a.choices<2||b.choices<2)continue;
            bool dt=abs(a.secondTime-b.secondTime)>1.e-9;
            bool dx=a.cell[2]!=b.cell[2];
            if(!a.use[1]){closed+=dx||dt;continue;}
            eligible++;
            moved+=dt;changed+=dx;
            direct+=a.secondTime<a.firstOut-eps;
            if(a.secondTime<a.firstArrival+.5*.8*.8-eps){
                before++;violate+=dt||dx;
            }
        }
        assert(!violate&&!closed);
        printf("%d 10000 %d %d %d %d %d %d %d %d %d\n",seed,policy,open,eligible,changed,moved,before,direct,violate,closed);
    }
    puts("seed policy reflection question negative positive specificity sensitivity balanced_accuracy");
    for(int policy:{0,255,252})for(int bounce:{0,1})for(int seed:{1280020,1346012}){
        Table a[2][3];
        for(int h=0;h<2;h++)for(int i=0;i<10000;i++){
            Path z((h?seed:1130481)+i,.5,policy);z.reflectFirst=bounce;
            z.simulate();
            if(z.choices<2||!z.ok[1])continue;
            a[h][0].add(z.cell[2],z.use[1]);
            if(z.secondTime<z.firstArrival+.32-eps)a[h][1].add(z.cell[2],z.use[1]);
            else a[h][2].add(z.cell[2],z.use[1]);
        }
        for(int q=0;q<3;q++){
            printf("%d %d %d %d",seed,policy,bounce,q);a[0][q].test(a[1][q]);
        }
    }
}
