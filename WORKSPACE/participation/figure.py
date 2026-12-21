"""Two coherent scattering models fed by the same broad opening."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from reflection import response,average
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'participation',
    'font.family':'DejaVu Sans','font.size':11,'text.color':'#153242',
    'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
x=np.geomspace(.05,10,120)
phase=np.array([response(k) for k in x])
p=np.array([average(lambda w: 1/(1+(2*w/k)**2)) for k in x])
returned=np.array([average(lambda w:4*(2*w/k)**2/(1+(2*w/k)**2)**2) for k in x])
fig,ax=plt.subplots(1,2,figsize=(11.7,5.7))
fig.subplots_adjust(left=.083,bottom=.23,top=.70,right=.97,wspace=.2)
fig.text(.044,.91,'What survives a second visit?',fontsize=20,weight='bold')
fig.text(.044,.84,'Both recipients receive light from the same model source. Each curve includes the spread of photon frequencies.',fontsize=10.6)
for i,series in enumerate(([phase[:,0],phase[:,2],phase[:,1]],[p,1-(1-p)**2,returned])):
    a=ax[i]
    a.set_title(['A    Phase flip','B    Two-channel exchange'][i],loc='left',weight='bold',fontsize=13,pad=13)
    a.spines[['top','right','left']].set_visible(False)
    a.tick_params(length=0,pad=5)
    a.set_axisbelow(True)
    a.grid(axis='y',color='#d9e3eb')
    a.set_xscale('log')
    a.set_xlim(.05,10)
    a.set_ylim(-.02,1.03)
    a.set_xticks([.05,.1,.25,.5,1,2,5,10],['.05','.1','.25','.5','1','2','5','10'])
    a.set_xticks([],minor=True)
    a.set_xlabel('Receiver linewidth / source linewidth',labelpad=9)
    for y,c,style,label in zip(series,['#31547c','#007663','#ba451c'],['-','--',':'],
                              ['One visit','Second photon in the original input mode','Original output routed back']):
        a.plot(x,y,color=c,ls=style,lw=2.9,label=label)
ax[0].set_ylabel('Probability of finding a mark',labelpad=8)
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower center',bbox_to_anchor=(.5,.028),
           ncol=3,frameon=False,fontsize=11,handlelength=3)
fig.savefig('visits.svg',metadata={'Date':None})
