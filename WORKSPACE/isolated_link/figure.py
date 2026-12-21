"""Event-resolved separation histories under the two return controls."""
import numpy as np
from math import hypot
import matplotlib.pyplot as plt
import matplotlib as mpl
from tension import step
from returning import flights
mpl.rcParams.update({'svg.hashsalt':'one-continuing-link','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':11,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.5,6.25))
fig.text(.058,.915,'What keeps the endpoints together?',size=21,weight='bold')
fig.text(.058,.849,'Two opposite pulses reflect from equal masses. Dots mark arrivals. Both panels show motion before any supply cutoff.',size=11.5)
a=fig.add_axes([.084,.265,.36,.427])
b=fig.add_axes([.579,.265,.364,.427])
teal,orange,blue='#006e68','#ad4821','#4767a1'
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
    ax.set_xlim(0,10)
    ax.set_xlabel('Elapsed time (model units)')
    ax.set_ylabel('Separation')
def draw(ax,T,p,c):
    L=1.; e=1.; t=0.; M=10.
    while t<10:
        L1,e1,p1,dt,*_=step(M,L,e,p,T)
        ts=np.linspace(0,dt,60)
        d=L+2*(hypot(M,p)-np.hypot(M,p-T*ts))/T
        ax.plot(t+ts,d,lw=2.3,color=c)
        ax.scatter([t+dt],[L1],s=20,color=c,zorder=4)
        t+=dt; L,e,p=L1,e1,p1
z=list(flights(count=6))
a.plot([float(r['t']) for r in z],[float(r['L']) for r in z],'-o',lw=2.5,ms=5,color=orange)
draw(a,2.,0.,teal)
a.set(ylim=(0,8),yticks=[0,2,4,6,8])
a.set_title('Start with both endpoints at rest',pad=16,loc='left',weight='bold',fontsize=13)
a.text(2.7,5.6,'Free recoil',color=orange,weight='bold')
a.text(4.4,1.8,'With inward pull',color=teal,weight='bold')
b.set_title('Start with an outward impulse',pad=16,loc='left',weight='bold',fontsize=13)
for T,c in ((1.8,blue),(2.2,orange),(2.,teal)): draw(b,T,1.,c)
b.set(ylim=(.86,1.2),yticks=[.90,1.,1.10,1.20])
fig.text(.085,.113,'Without a restoring force, each return pushes the',fontsize=10.5)
fig.text(.085,.058,'endpoints farther apart. The pulse loses energy.',fontsize=10.5)
for x,c,lab in ((.574,blue,'10% weaker'),(.714,teal,'Repeating'),(.843,orange,'10% stronger')):
    fig.text(x,.117,lab,weight='bold',color=c,fontsize=10.5)
fig.text(.574,.058,'The repeating case uses tension 2. The vertical scale is finer here.',fontsize=10)
fig.savefig('returns.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
