"""Plot the topology test and a reversible false positive."""
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from fork import contrast
from controls import kick
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'co_fork',
   'font.family':'DejaVu Sans','font.size':11,'text.color':'#153242',
   'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,axs=plt.subplots(1,2,figsize=(11.6,5.55),sharey=True)
fig.subplots_adjust(left=.079,bottom=.27,top=.73,right=.97,wspace=.1)
fig.text(.03,.915,'Can the way a cascade starts change the interference?',fontsize=19,weight='bold')
fig.text(.03,.844,'Two simulated effects that look similar at 54 transitions, but differ below the proposed threshold',fontsize=11)
k=np.arange(46,61)
z=np.array([contrast(i) for i in k])
for ax,title in zip(axs,('A   Site selection at 50 photons','B   Ordinary recoil alone')):
    ax.set_title(title,loc='left',weight='bold',fontsize=12,pad=11)
    ax.set_yticks([0,.25,.5,.75,1],['0','25','50','75','100'])
    ax.set_ylim(-.045,1.05)
    ax.set_xticks(k[::2])
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#d5e3eb')
    ax.spines[['left','top','right']].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.axvline(54,c='#aebdcc',ls=':')
    ax.set_xlabel('Available photon transitions',labelpad=6)
axs[0].set_ylabel('Interference contrast (%)',labelpad=7)
for ax,u,v,a,b in [(axs[0],z[:,3],z[:,2],'Two independent starts','One shared start'),
                    (axs[1],[kick(i,np.pi,4.) for i in k],[kick(i,0.,4.) for i in k],
                    'Kicks half a period apart','Simultaneous kicks')]:
    ax.plot(k,u,'o-',lw=2.2,ms=5,label=a,c='#007578')
    ax.plot(k,v,'s--',lw=2.1,ms=5,label=b,c='#bc4619')
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.229),ncol=2,fontsize=9.7,frameon=False,
              columnspacing=1.1,handlelength=1.8)
fig.text(.035,.025,'A uses the earlier detector error model. B isolates the recoil factor on one shared support. No measured data.',fontsize=10)
fig.savefig('fork.svg',metadata={'Date':None})
