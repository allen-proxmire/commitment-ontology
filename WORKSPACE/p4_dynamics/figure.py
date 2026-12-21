"""Compare the axial direction test with propagation in the radial model."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from slab import run as slab
from radial import run as radial
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'p4-check',
 'font.family':'DejaVu Sans','font.size':10.5,'text.color':'#173345',
 'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,axes=plt.subplots(1,2,figsize=(12.8,5.8))
fig.subplots_adjust(left=.08,right=.966,top=.71,bottom=.258,wspace=.32)
navy,teal,rust='#355b88','#007367','#b74419'
fig.text(.045,.919,'When does the flow follow the field?',fontsize=19,weight='bold')
fig.text(.045,.84,'Two weak-field tests with prescribed sources. A positive current in the left panel moves away from the centre.',fontsize=10.7)
for ax in axes:
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='y',color='#d9e3eb')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=5)
ax=axes[0]
s,_=slab(steps=80)
ax.set_title('A    One link beside the centre of a slab',loc='left',fontsize=12,pad=13,weight='bold')
ax.axhline(0,lw=.8,color='#47617c')
ax.bar(s[:6,0]-.18,s[:6,1],width=.35,color=navy,label='Field contribution')
ax.bar(s[:6,0]+.18,s[:6,2],width=.35,color=rust,label='Net flow')
ax.set_ylim(-1.2,.46)
ax.legend(frameon=False,ncol=2,loc='upper center',fontsize=10)
ax.set_xticks(range(6))
ax.set_xlabel('Tick',labelpad=9)
ax.set_ylabel('Current in units of the steady draw')
ax=axes[1]
ax.set_title('B    A disturbance moving across shells',loc='left',fontsize=12,pad=13,weight='bold')
h=radial()[1]
for i,col in zip((10,20,30),(teal,navy,rust)):
    ax.plot(np.arange(52),1e7*i*h[:52,i-1],label=f'Radius {i}',c=col,lw=2.1)
ax.set_xlim(0,51)
ax.set_ylim(-4.6,6.3)
ax.set_xlabel('Tick',labelpad=9)
ax.set_ylabel('Radius × field change × 10⁷')
ax.legend(frameon=False,loc='upper center',ncol=3,fontsize=9.5)
fig.text(.052,.065,'The two signs disagree at ticks 2 and 4.',fontsize=10.5,weight='bold')
fig.text(.55,.065,'The same field profile arrives 10 ticks later.',fontsize=10.5,weight='bold')
fig.savefig('flow.svg',metadata={'Date':None})
