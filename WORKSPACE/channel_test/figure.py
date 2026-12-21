"""Expected joint contrast conditional on the reported level. No data."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from counter import data
from scipy.special import expit
import numpy as np
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'local_channel',
    'font.family':'DejaVu Sans','text.color':'#132e41','font.size':11,
    'axes.labelcolor':'#234259','xtick.color':'#284759','ytick.color':'#284759'})
f,axes=plt.subplots(1,2,figsize=(11,5.5),sharey=True)
f.subplots_adjust(left=.079,bottom=.218,top=.728,right=.97,wspace=.1)
f.text(.03,.917,'What the two collectors would reveal',fontsize=19,weight='bold')
f.text(.03,.852,'Simulated predictions with missed photons, recoil, skipped levels, dark decays and imperfect energy readout',fontsize=10)
for ax,d in zip(axes,(6,18)):
    j=np.arange(44,57)
    p,c=data(d)
    _,s=data(d,lam=1.)
    def avg(x):
        return x[j].sum(axis=1)/p[j].sum(axis=1)
    ax.set_title('Separation %d'%d,loc='left',weight='bold',fontsize=12,pad=8)
    ax.set_xticks(j[::2])
    ax.set_yticks(np.arange(0,1.01,.25),['0','25','50','75','100'])
    ax.set_ylim(-.045,1.02)
    ax.set_axisbelow(True)
    ax.spines[['top','left','right']].set_visible(False)
    ax.tick_params(length=0,pad=5)
    ax.grid(axis='y',color='#d9e2eb')
    ax.plot(j,avg(c),'-o',lw=2,color='#006d77',label='Reversible baseline')
    ax.plot(j,avg(s),'--^',color='#8061a4',lw=2,label='Gradual loss from directional information')
    ax.plot(j,avg(c[:,:50]),'-',color='#c4461c',lw=3,label='Site selection at 50')
    ax.plot(j,avg(c*expit((49.5-np.arange(61))/.1)),ls='none',marker='o',fillstyle='none',
            color='#6f280a',label='Steep continuous loss')
    ax.set_xlabel('Reported level',labelpad=6)
axes[0].set_ylabel('Corrected contrast (%)',labelpad=7)
f.legend(*axes[0].get_legend_handles_labels(),ncol=4,loc='lower left',bbox_to_anchor=(.018,.058),
         fontsize=9.4,frameon=False,handlelength=1.7,columnspacing=1.3)
f.text(.03,.028,'Open circles nearly coincide with the orange curve. A sharp drop alone cannot establish an exact threshold.',fontsize=10)
f.savefig('contrast.svg',metadata={'Date':None})
