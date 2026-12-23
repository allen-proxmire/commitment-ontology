#define main previous_main
#include "clocks.cpp"
#undef main
// Exchange waits across independent starts. Keep the duration distribution exact.
int main(int argc,char** argv){
    assert(argc==4&&sizeof(int)==4);
    int seed=atoi(argv[1]),n=atoi(argv[2]),style=atoi(argv[3]);
    assert(n%2==0);
    for(int j=0;j<n;j+=2){
        double wait[2];
        for(int k=0;k<2;k++){
            int id=seed+j+k;
            Path a(id,.5,0),b(id,.5,255);
            for(auto z:{&a,&b}){layout(*z,id,style);z->simulate();}
            assert(a.depart>=0&&b.depart>a.depart);
            wait[k]=b.depart-a.depart;
        }
        for(int k=0;k<2;k++){
            int id=seed+j+k;
            Path z(id,.5,255);layout(z,id,style);
            z.delay=wait[1-k];z.simulate();
            if(z.atSecond<0)continue;
            Replay r;
            int row[]={z.atSecond,z.secondX,r.read(z,U+392,0,1)};
            assert(fwrite(row,sizeof(row),1,stdout)==1);
        }
    }
}
