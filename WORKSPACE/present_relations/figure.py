"""Equal energy and an ideal count-sensitive delay, with two controls."""
import matplotlib as mpl
mpl.use('Agg')
import numpy as np
from matplotlib import pyplot as plt
from scipy.stats import gamma
from light import sectors
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'present-relations',
    'font.family':'DejaVu Sans','font.size':11,'text.color':'#153242',
    'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,ax=plt.subplots(1,2,figsize=(11.7,5.65))
fig.subplots_adjust(left=.083,bottom=.245,top=.71,right=.97,wspace=.27)
fig.text(.04,.91,'What can a light detector count?',fontsize=20,weight='bold')
fig.text(.04,.84,'Two model tests. The dashed line separates counts below 50 from those of 50 or more.',fontsize=11)
colors=['#006870','#b54817']
a,b=ax
for i,panel in enumerate(ax):
    panel.set_title(['A    Same energy in every trial','B    Random time inside the detector'][i],loc='left',weight='bold',fontsize=12,pad=15)
    panel.spines[['top','right','left']].set_visible(False)
    panel.tick_params(length=0,pad=6)
    panel.set_axisbelow(True)
    panel.grid(axis='y',color='#d9e3eb')
    panel.set_ylabel(['Probability','Probability density'][i],labelpad=8)
a.axvline(49.5,ls='--',color='#405568',lw=1.5)
a.text(49.61,.735,'50 or more',fontsize=10)
a.set_ylim(0,.8)
a.set_xlabel('Photons in the packet',labelpad=8)
a.set_xticks(range(47,53))
b.set_xlabel('Integrated draw in units of one mean photon draw',labelpad=8,fontsize=10)
x=np.linspace(24,80,300)
for i in range(2):
    data=sectors()[i::2]
    a.bar([m for m,_,_ in data],[float(w) for _,_,w in data],width=.64,color=colors[i],label=['Packet A','Packet B'][i])
    y=gamma.pdf(x,49+i)
    b.plot(x,y,ls=['-','--'][i],color=colors[i],lw=2.6,label=f'{49+i} photons')
b.set_ylim(0,.074)
b.set_xlim(24,80)
for panel in ax:
    panel.legend(loc='upper left',frameon=False,fontsize=10)
fig.text(.082,.071,'Chance of 50 or more',fontsize=10)
fig.text(.082,.027,'31.25% for A and 68.75% for B',fontsize=11,weight='bold')
fig.text(.58,.071,'Best guess from one total draw, equal prior chances',fontsize=10)
fig.text(.58,.027,'52.84% correct',fontsize=11,weight='bold')
fig.savefig('light.svg',metadata={'Date':None})
