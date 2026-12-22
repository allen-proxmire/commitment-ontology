"""Stock-only statistical distinguishability at each time, no history available."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from refill import run

ink='#173346'
red='#a53920'
green='#007467'
plt.rcParams.update({'svg.hashsalt':'access','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'font.size':11,
                     'figure.facecolor':'white'})
fig=plt.figure(figsize=(10.4,5.8))
fig.text(.055,.91,'When the stock balances stop telling the two histories apart',weight='bold',fontsize=18)
fig.text(.055,.837,'The link keeps a running balance toward its next whole transfer. What happens if we clear it at T?',fontsize=12)
ax=fig.add_axes([.104,.235,.827,.474])
for edge in ax.spines.values():
    edge.set_visible(False)
ax.grid(axis='y',color='#dce4ea')
ax.set_axisbelow(True)
ax.tick_params(length=0,pad=6)
for forget,col in [(False,red),(True,green)]:
    trace=[]
    run(T=64,forget=forget,trace=trace)
    x,y=np.array(trace).T
    keep=(x<=2.5)&((x>=1) if forget else (x>=.5))
    ax.plot(x[keep],y[keep],lw=2.8,color=col)
ax.set(xlim=(.55,2.5),ylim=(-.014,.355),xticks=np.arange(.5,2.51,.5),yticks=np.arange(8)/20,
       xlabel='Time since the supply link opened, in units of T',ylabel='Statistical difference')
ax.yaxis.set_major_formatter(PercentFormatter(1,0))
ax.axvline(1,color=ink,ls='--',linewidth=1)
ax.scatter([1,2],[0,.200327153],s=44,c=[ink,red],zorder=4)
ax.text(1.026,.316,'Same stock distributions at T',color=ink,weight='bold')
ax.text(1.81,.285,'Running balance retained',color=red,weight='bold')
ax.text(1.655,.023,'Running balance cleared',color=green,weight='bold')
fig.text(.055,.052,'Total variation between the two stock distributions at each instant. T is a calibrated time in the model.',fontsize=11)
fig.savefig('stock.svg',metadata={'Date':None})
fig.savefig('stock.png',dpi=100)
