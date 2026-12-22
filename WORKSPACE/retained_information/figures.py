"""Generate the two readouts used in the note."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from bit import run,write,WRITES
from reach import relay
import numpy as np

ink='#192b42'
blue='#165996'
red='#b54523'
teal='#00746d'
muted='#506073'
plt.rcParams.update({'svg.hashsalt':'retained','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':muted,
                     'ytick.color':muted,'font.size':11,'figure.facecolor':'white'})


def base(title,note):
    fig=plt.figure(figsize=(10,5.5))
    fig.text(.055,.91,title,fontsize=19,weight='bold')
    fig.text(.055,.84,note,color=muted,fontsize=12)
    ax=fig.add_axes([.11,.175,.84,.44])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.grid(axis='y',color='#dfe6ed',lw=.8)
    ax.set_axisbelow(True)
    return fig,ax


def save(fig,name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    fig.savefig(name+'.png',dpi=100)
    plt.close(fig)


fig,ax=base('How long can two marks tell the histories apart?',
            'Both writes use the same four exchanges. Only their order changes.')
for i,(edges,text) in enumerate(zip(WRITES,['Odd separation','Even separation'])):
    x=.06+.47*i
    fig.text(x,.737,text,weight='bold')
    for j,r in enumerate(write(edges)):
        fig.text(x+.186+.032*j,.745,str(r) if r<=2 else ' ',va='center',ha='center',
                 color='white',weight='bold',bbox={'boxstyle':'circle,pad=0.32',
                 'facecolor':ink if r<=2 else '#e5eaf1','edgecolor':'none'})
for r,color in [(1,teal),(.999,blue),(.99,red)]:
    ax.plot(range(65),[run(r,t)[0] for t in range(65)],lw=2.8,color=color)
    ax.text(65,run(r,64)[0],f'{r*100:g}% copy',color=color,va='center',weight='bold')
ax.set(xlim=(0,78),ylim=(.48,1.02),xticks=range(0,65,8),yticks=(.5,.625,.75,.875,1))
ax.yaxis.set_major_formatter(PercentFormatter(1,1))
ax.set_xlabel('Local turns since writing',labelpad=8)
fig.text(.06,.027,'Chance of identifying the write from odd or even separation alone. A blind guess scores 50%.',color=muted)
save(fig,'marks')

fig,ax=base('A small transfer can switch which branch lasts',
            'Nine units total. The first branch arrives at 0.18 and the second at 0.60.')
a=np.arange(11500,12301)
counts=np.array([relay(60,18,(int(v),24000,36000-int(v)))[0] for v in a])
for j,col,label in [(1,blue,'Earlier branch'),(0,red,'Later branch')]:
    ax.step(a/10000,counts[:,j],where='post',lw=3,color=col,label=label)
ax.set(xlim=(1.15,1.23),ylim=(0,14),yticks=(0,2,4,7,10,13))
ax.set_xlabel('Initial free units at the shared place A',labelpad=8)
ax.set_ylabel('New handoffs',labelpad=10)
ax.legend(loc='lower left',bbox_to_anchor=(-.02,1.18),ncol=2,frameon=False)
for v in (1.1688,1.2140):
    ax.text(v,14.7,f'{v:.4f}',ha='center',weight='bold')
fig.text(.055,.025,'Transfers to A come from the earlier side. The later side always starts with 2.40 free units.',color=muted)
save(fig,'switch')
