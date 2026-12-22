"""Three input histories with the same shares but different response times."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from gate import evolve,periodic
from matplotlib.ticker import PercentFormatter

ink='#152f46'
muted='#496176'
plt.rcParams.update({'svg.hashsalt':'local-beat','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':muted,'ytick.color':muted,
                     'font.size':11,'figure.facecolor':'white'})
fig=plt.figure(figsize=(10,6))
fig.text(.06,.918,'A larger pool pulls the gate faster',fontsize=20,weight='bold')
fig.text(.06,.844,'All three alternate between 25% and 75% free. Only the number of contacts changes.',fontsize=12)
ax=fig.add_axes([.10,.34,.83,.445])
for edge in ax.spines.values():
    edge.set_visible(False)
ax.tick_params(length=0,pad=6)
ax.grid(axis='y',color='#e1e7ed')
ax.set_axisbelow(True)
ax.step(range(5),[.25,.75,.25,.75,.75],where='post',lw=1.7,color='#8696a7',ls='--')
for j,(name,color,seq) in enumerate([
 ('More contacts at 75%','#0a7666',[(1,3),(6,2)]),
 ('Equal contact totals','#23559b',[(1,3),(3,1)]),
 ('More contacts at 25%','#b6451d',[(2,6),(3,1)])]):
    u=0.
    for F,H in seq*100:
        u,_=evolve(u,F,H)
    x=[0.]
    y=[u]
    for t,(F,H) in enumerate(seq*2):
        for i in range(1,101):
            x.append(t+i/100)
            y.append(evolve(u,F,H,dt=i/100)[0])
        u=y[-1]
    ax.plot(x,y,color=color,lw=2.8)
    left=.063+.312*j
    fig.text(left,.203,name,color=color,weight='bold')
    fig.text(left,.125,f'{periodic(seq)[1]:.1%} average',fontsize=15,color=color,weight='bold')
ax.set(xlim=(0,4),ylim=(.19,.81),xticks=range(5),yticks=[.25,.375,.5,.625,.75])
ax.yaxis.set_major_formatter(PercentFormatter(1,1))
ax.set_ylabel('Gate opening')
fig.text(.06,.034,'Dashed line = available fraction. Each numbered interval lasts one model time unit.',color=muted)
fig.savefig('response.svg',metadata={'Date':None})
fig.savefig('response.png',dpi=100)
