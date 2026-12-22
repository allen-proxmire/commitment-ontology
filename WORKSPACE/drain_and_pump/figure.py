"""Illustrate the equal-mean cycle and the two shifted pulses."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pump import pulse
from cycle import run,h,m,l,source
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'CO-pump','font.family':'DejaVu Sans'})
ink='#16384D'
muted='#415D6F'
teal='#007369'
red='#AA481D'
def put(x,y,t,sz=11,c=ink,b=False):
    fig.text(x,y,t,va='center',fontsize=sz,color=c,weight='bold' if b else 'normal')
def style(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#DDE7EC',linewidth=.7)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7,labelsize=10,colors=muted)
def save(name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    plt.close(fig)
fig=plt.figure(figsize=(10,5.65))
put(.045,.93,'Equal average supply, one unit delivered every four beats',16,ink,True)
put(.045,.851,'The local pool loses half a unit at each renewal. One arrival replaces both losses.',11,muted)
ax=fig.add_axes([.104,.246,.843,.51])
style(ax)
assert abs(run(.1,.5)[0][2]-source)<1e-10
x=[0,.1,1,3,4.1,5,7,8.1,8.75]
y=[l,h,m,l,h,m,l,h,h]
ax.set(xlim=(-.07,8.8),ylim=(.37,1.92),xticks=range(9),
       yticks=[l,m,h],yticklabels=[f'{q:.3f}' for q in [l,m,h]])
ax.axhline(source,color=red,ls='--',lw=2)
ax.step(x,y,where='post',color=teal,lw=3)
for t in (1,3,5,7):
    ax.scatter(t,m if t in (1,5) else l,c=teal,s=46,zorder=4)
    ax.text(t+.08,1.31,'Renews',ha='left',color=teal,fontsize=9,weight='bold',va='center',
            bbox=dict(fc='white',ec='none',pad=1.5))
for t in (.1,4.1,8.1):
    ax.scatter(t,h,marker='^',s=65,c=ink,zorder=4)
    ax.text(t,1.73,'Arrival',ha='center' if t>.2 else 'left',color=ink,fontsize=10,weight='bold')
put(.055,.166,'Time in nominal beats',10,muted)
put(.055,.103,'Local free supply',10,teal,True)
put(.306,.103,'Dashed line = maintained supply at the other end (1.037)',10,red,True)
put(.055,.046,'The reference end receives a replacement unit each time it sends one. The timing follows the transfer rule.',9.8,muted)
save('cycle')
fig=plt.figure(figsize=(10,5.2))
put(.045,.93,'The same pulse arrives at two different times',16,ink,True)
put(.045,.84,'A nearby clock can renew during the coloured interval. Each comparison uses a fresh clock.',11,muted)
ax=fig.add_axes([.224,.284,.713,.43])
style(ax)
ax.grid(False)
for i,(a,c) in enumerate([(.25,teal),(.75,red)]):
    x,y=pulse(a)
    ax.barh(1-i,y-x,left=x,height=.48,color=c)
    ax.text((x+y)/2,1-i,f'{x:.3f} to {y:.3f}',color='white',weight='bold',va='center',ha='center')
ax.set(yticks=[0,1],yticklabels=['Later drain (0.75)','Earlier drain (0.25)'],
       xlim=(1.19,2.21),ylim=(-.5,1.65),xticks=np.arange(1.2,2.21,.2))
for t in (1.5,1.85):
    ax.axvline(t,ls=':',color=ink,zorder=0.5)
    ax.text(t,1.58,f'Check at {t}',fontsize=10,color=ink,va='bottom',ha='center',weight='bold')
put(.052,.154,'At 1.50 only the later drain allows a renewal.',11,red,True)
put(.052,.081,'At 1.85 only the earlier drain allows a renewal.',11,teal,True)
save('pulses')
