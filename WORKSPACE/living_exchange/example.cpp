#include "relay.hpp"
int main(){
    Config c;c.initial=768;c.cost=256;c.jitter=0;
    Random r(1);Pair p(r,c);
    p.a[0].s=p.a[1].s=1;p.a[0].x=.85;p.a[1].x=.3;
    p.target=0;p.due=c.trip;
    puts("time receiver progress_at_contact renewal free_A free_B held moving record total");
    for(int j=0;j<22;j++){
        int i=p.target;p.advance(p.due);
        double x=p.a[i].x;bool used=p.land(c,0);
        printf("%.1f %c %.6f %d %.2f %.2f 2 %d %.2f %.2f\n",p.time,"AB"[i],x,used,p.a[0].f/double(U),p.a[1].f/double(U),p.live,p.paid*.25,p.initial/double(U));
    }
    assert(!p.a[0].f && !p.a[1].f && p.live);
}
