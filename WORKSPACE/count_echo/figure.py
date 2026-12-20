"""Reproduce the contrast and count-mismeasurement figure."""
import numpy as np
from echo import count,model,overlap
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from scipy.stats import binom

plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'count_echo','font.size':11,
                     'font.family':'DejaVu Sans','text.color':'#172b3c',
                     'xtick.color':'#32485c','ytick.color':'#32485c','axes.labelcolor':'#32485c'})
p=count(60,150)
g=model(60)[0]
a=overlap(g,6)
fig,ax=plt.subplots(1,2,figsize=(11.8,4.9))
fig.subplots_adjust(top=.75,bottom=.22,left=.075,right=.97,wspace=.25)
fig.text(.032,.915,'What would change at photon 50?',fontsize=20,weight='bold')
fig.text(.032,.842,'Illustrative 60-stage model   /   separation 6   /   50 is an assumed threshold',fontsize=11)
blue,orange,slate='#006b84','#b34217','#526178'
j=np.arange(45,56)
for i,u in enumerate(ax):
    u.set_ylim(-.045,1.065)
    u.set_yticks([0,.25,.5,.75,1],['0','25','50','75','100'])
    u.set_xticks(j[::2])
    u.set_xlim(44.6,55.4)
    u.grid(axis='y',color='#dce4e9')
    u.spines[['top','right','left']].set_visible(False)
    u.spines['bottom'].set_color('#a1b1bd')
    u.tick_params(length=0,pad=6)
    u.axvline(49.5,color='#acb9c3',ls='--')
    u.set_xlabel('Emitted photons' if i==0 else 'Recorded count',labelpad=7)
ax[0].set_ylabel('Interference contrast (%)')
ax[0].set_title('A   Complete phase correction',loc='left',weight='bold',pad=12,fontsize=12)
ax[0].plot(j,j*0+1,'o-',color=blue,lw=2.7,label='Reversible evolution')
ax[0].plot(j,(j<50).astype(float),'s--',color=orange,lw=2,markerfacecolor='white',label='Selection of an arm at 50')
ax[1].set_title('B   Arm selection, 95% photon efficiency',loc='left',weight='bold',pad=12,fontsize=12)
coeff=np.array([1.])
num=np.zeros(61)
for m in range(50):
    num[:m+1]+=p[m]*coeff
    coeff=np.convolve(coeff,[.05*a[m],.95])
den=p@binom.pmf(j[None,:],np.arange(len(p))[:,None],.95)
levels=np.cumprod(.95+.05*a)[j-1]*(j<50)
assert abs(num[49]/den[4]-.06048)<.0001
ax[1].plot(j,levels,'s--',color=orange,lw=2,markerfacecolor='white',label='Count from emitter level')
ax[1].plot(j,num[j]/den,'o-',color=slate,lw=2.1,label='Count detected photons')
for u in ax:
    u.legend(frameon=False,loc='upper right',bbox_to_anchor=(1,.88),fontsize=9.3)
fig.text(.035,.026,'Model predictions only. Panel B assumes perfect identification of the remaining energy level and no false counts.',fontsize=9.6,color=slate)
fig.savefig('contrast.svg',metadata={'Date':None})
