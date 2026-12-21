"""The five-unit ledger. Plot the uniform release run and the delayed-refund run."""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from dissolution import trace
from returns import run

mpl.rcParams.update({'svg.hashsalt':'co-renewal','svg.fonttype':'none',
                     'font.family':'DejaVu Sans','font.size':11,'text.color':'#17314a',
                     'axes.labelcolor':'#304956','xtick.color':'#304956','ytick.color':'#304956'})
rows=trace('release')
by_round={int(z[0]):z for z in rows}
assert run(300)[2:]==(0,.5,5.)
selected=[by_round[i] for i in (0,66,67,297)]
shares=np.array([[r[3]-r[5],r[5],r[6]] for r in selected]+[[0,5,0]])
assert np.allclose(shares.sum(axis=1),5)
fig,ax=plt.subplots(figsize=(10.4,5.5))
fig.subplots_adjust(left=.25,right=.95,bottom=.24,top=.79)
fig.text(.04,.905,'Where do the five units go?',fontsize=21,weight='bold')
fig.text(.04,.836,'One place in a uniform web when each link costs 0.01 per round, split equally between its ends.')
y=np.arange(5)
start=np.zeros(5)
for a,color,label in zip(shares.T,['#006c72','#8acdc4','#edd7aa'],
                         ['Feeding links','Spare possibility','Retained or awaiting return']):
    ax.barh(y,a,.69,left=start,color=color,label=label)
    for k,v in enumerate(a):
        if v>.15:
            ax.text(start[k]+v/2,k,f'{v:g}',ha='center',va='center',weight='bold',
                    color='white' if label=='Feeding links' else '#17314a')
    start+=a
ax.annotate('0.02',xy=(3.01,1),xytext=(3.38,1),ha='left',va='center',fontsize=10,
            arrowprops={'arrowstyle':'->','color':'#17314a','lw':1})
ax.set_yticks(y,['Start   /   6 links','Round 66   /   6 links','Round 67   /   5 links',
                 'Round 297   /   0 links','After full refund   /   0 links'])
ax.set_xlim(0,5)
ax.set_ylim(4.55,-.55)
ax.set_xticks([])
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=10)
ax.legend(loc='upper center',bbox_to_anchor=(.39,-.04),ncol=3,frameon=False,fontsize=10)
fig.text(.04,.065,'With a 300-round refund delay, every unit eventually returns. Reconnecting places would require another rule.',fontsize=10)
fig.savefig('ledger.svg',metadata={'Date':None})
