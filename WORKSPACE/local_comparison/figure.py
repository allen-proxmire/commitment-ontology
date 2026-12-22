"""A distant comparison and a local comparison."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from beside import pair
from clock import A,B,read,device

ink='#172f46'
blue='#255d9e'
green='#067763'
rust='#b1411c'
plt.rcParams.update({'svg.hashsalt':'local-comparison','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'font.size':11,
                     'figure.facecolor':'white'})
fig=plt.figure(figsize=(10.6,7.5))
fig.text(.062,.934,'What changes when one clock times another?',fontsize=21,weight='bold')
fig.text(.062,.876,'Clock A at full availability',color=blue,weight='bold',fontsize=13)
fig.text(.42,.876,'Clock A at 90% availability',color=rust,weight='bold',fontsize=13)
for j in range(2):
    y=.60-j*.36
    ax=fig.add_axes([.10,y,.84,.195])
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.grid(color='#e2e9ef')
    ax.set_axisbelow(True)
    for N,col,style in ((1.,blue,'-'),(.90,rust,'--')):
        unit=A if j==0 else B
        T=2*np.pi/device(unit,.01,1. if j==0 else N,1)[0]
        x=np.linspace(0,3 if j==0 else 13,751)
        E,z=pair(A,N,1)
        prob=read(x*T,E,z)
        ax.plot(x,prob/prob[0],ls=style,c=col,lw=2.5)
    ax.set(xlim=(0,x[-1]),ylim=(-.03,1.06),yticks=(0,.5,1),ylabel='Signal / peak')
    if j==0:
        ax.set(xticks=np.arange(0,3.1,.5),xlabel='Time in original A periods')
        title='Distant reference    A takes 11.18% longer to repeat.'
    else:
        ax.set(xticks=np.arange(14),xlabel='Cycles of clock B beside A')
        title='Local reference    The curves nearly coincide. The rate ratio shifts by 0.117%.'
    fig.text(.064,y+.218,title,weight='bold',fontsize=12)
fig.text(.062,.098,'The remaining shift depends on how many sites each clock spans.',fontsize=12,weight='bold')
fig.text(.062,.046,'The model holds integrated binding strength fixed. The 10% change is a stress test.')
fig.savefig('comparison.svg',metadata={'Date':None})
fig.savefig('comparison.png',dpi=105)
