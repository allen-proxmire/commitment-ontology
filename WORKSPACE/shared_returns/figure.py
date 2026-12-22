"""Queue examples from the two event replays."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from stagger import visit
from lottery import branches

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'CO-queue','font.family':'DejaVu Sans'})
navy='#122D45'
teal='#00756E'
muted='#415D71'
orange='#9E471D'
fig=plt.figure(figsize=(11,6.2),facecolor='#F5F8FA')
ax=fig.add_axes([0,0,1,1])
ax.set(xlim=(0,11),ylim=(0,6.2))
ax.axis('off')
def say(x,y,msg,size=11,color=navy,w='normal',ha='left'):
    ax.text(x,y,msg,fontsize=size,color=color,weight=w,va='center',ha=ha)
def block(x,y,w,h,c):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.01,rounding_size=0.08',
                                facecolor=c,edgecolor='none'))
say(.38,5.82,'The same supply can give a newcomer different chances',18,navy,'bold')
say(.4,5.39,'Each shipment lets two clocks renew. P is the new clock. A–D are the four original clocks.',11,muted)
for j,(title,caption,time,n) in enumerate([
        ('First come, first served','Shipment 5  /  time 8.550',8.,5),
        ('Two chosen at random','Shipment 2  /  time 3.495',3.4,2)]):
    y=3.00-j*2.26
    block(.3,y,10.4,2.07,'white')
    say(.53,y+1.69,title,13,navy,'bold')
    say(10.45,y+1.69,caption,10,muted,ha='right')
    for i in range(2):
        x=(.125+i*.25,.875,.625,.125) if not j else (.875,.375,.625+i*.25,.875)
        queues=[]
        a=visit(x,(.03,.27,.52,.88),probe=time,queue=queues,n=n)
        q=queues[-1]
        z=y+1.07-i*.62
        say(.55,z,f'{"A" if j==0 else "C"} starts at {x[2*j]*100:.1f}%',11,muted)
        for r,k in enumerate(q):
            left=3.03+.65*r
            block(left,z-.235,.51,.47,teal if k==4 else '#E2ECF2')
            say(left+.255,z,'ABCDP'[k],11,'white' if k==4 else navy,'bold','center')
        if j==0:
            label='P is second' if i==0 else 'P is third'
            p=int(4 in a[-1][-1])
        else:
            label=f'{len(q)} ready'
            p=branches(x,n,time)[0]
        say(5.45,z,label,11,muted)
        out={1:'P renews',0:'P waits'}.get(p,'P has a 2 in 3 chance')
        say(10.42,z,out,12,teal if p==1 else orange,'bold','right')
say(.4,.34,'Both runs in each pair have the same supply history through the shipment shown. Model times are arbitrary.',10,muted)
fig.savefig('queue.svg',metadata={'Date':None})
fig.savefig('/tmp/queue-test.png',dpi=92)
