"""Time-dependent signatures of the two inputs at the same junction."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from junction import amplitudes
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'emission-junction',
   'font.family':'DejaVu Sans','font.size':11,'text.color':'#153242',
   'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,ax=plt.subplots(1,2,figsize=(11.8,5.65))
fig.subplots_adjust(left=.081,bottom=.25,top=.72,right=.97,wspace=.23)
fig.text(.036,.925,'Same final energy, different light',fontsize=19,weight='bold')
fig.text(.036,.85,'Model at the boundary between monotone and oscillating transfer. Both preparations emit with probability one.',fontsize=10.6)
t=np.linspace(0,20,640)
u=amplitudes(t,.25)[:,1,:]
for k,axes in enumerate(ax):
    axes.set_title(['A    First photon after preparation','B    Phase carried by the outgoing field'][k],loc='left',weight='bold',fontsize=12,pad=12)
    axes.set_xlim(0,20)
    axes.set_xlabel('Time in units of the exit lifetime',labelpad=7)
    axes.set_xticks(np.arange(0,21,4))
    axes.set_axisbelow(True)
    axes.grid(axis='y',color='#d9e3eb')
    axes.spines[['top','left','right']].set_visible(False)
    axes.tick_params(length=0,pad=5)
    for m,style,color in [(0,'-','#006976'),(1,'--','#bd4818')]:
        y=abs(u[:,m])**2 if k==0 else (1j*u[:,0] if m==0 else u[:,1]).real
        axes.plot(t,y,style,c=color,lw=2.7,label=['Energy starts on A','Energy starts on A and B'][m])
ax[0].set_ylabel('Probability per unit time',labelpad=9)
ax[0].set_ylim(-.018,1.045)
ax[1].set_ylabel('Signed amplitude',labelpad=9)
ax[1].axhline(0,color='#384b5e',lw=.7,zorder=1)
ax[1].annotate('Sign changes at 4',xy=(4,0),xytext=(8,.15),arrowprops={'arrowstyle':'->','color':'#344960'},fontsize=10)
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower left',bbox_to_anchor=(.027,.062),frameon=False,ncol=2)
fig.text(.035,.031,'Panel B uses a constant phase convention for each input. The sign change makes the two full output modes orthogonal.',fontsize=9.8)
fig.savefig('timing.svg',metadata={'Date':None})
